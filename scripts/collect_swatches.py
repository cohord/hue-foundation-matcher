"""One-off public brand swatch extraction. Fail closed: no fabricated colours."""
import json, re, time, urllib.robotparser, urllib.parse, urllib.request, datetime, io, statistics, csv
from bs4 import BeautifulSoup
from PIL import Image
from collections import Counter
UA='HuePOC/1.0 (foundation swatch research)'
sources=[
 ('Haus Labs','Triclone Skin Tech Foundation','https://www.hauslabs.com/products/triclone-skin-tech-medium-coverage-foundation'),
 ('Makeup by Mario','SurrealSkin Foundation','https://www.makeupbymario.com/en-nz/products/surrealskin-foundation'),
 ('Makeup by Mario','SurrealSkin Natural Finish Foundation','https://www.makeupbymario.com/en-nz/products/surrealskin-natural-finish-foundation'),
 ('Kosas','Revealer Skin-Improving Foundation SPF 25','https://kosas.com/products/revealer-skin-improving-foundation-spf-25'),
]
sources.extend([
 ('Rare Beauty','Liquid Touch Weightless Foundation','https://www.rarebeauty.com/products/liquid-touch-weightless-foundation-1'),
 ('Huda Beauty','Easy Blur Natural Airbrush Foundation','https://hudabeauty.com/en-au/products/easy-blur-natural-airbrush-foundation-with-niacinamide-hb01166m'),
])
robots={}
def get(url,limit=8_000_000):
    u=urllib.parse.urlsplit(url)
    if u.scheme!='https': raise ValueError('HTTPS only')
    origin=f'{u.scheme}://{u.netloc}'
    if origin not in robots:
        rp=urllib.robotparser.RobotFileParser(origin+'/robots.txt')
        try:
            with urllib.request.urlopen(urllib.request.Request(origin+'/robots.txt',headers={'User-Agent':UA}),timeout=10) as r:
                rp.parse(r.read(500000).decode('utf-8','replace').splitlines())
        except Exception as e:
            if getattr(e,'code',0)==404: rp.parse([])
            else: raise ValueError('robots unavailable')
        robots[origin]=rp
    rp=robots[origin]
    if not rp.can_fetch(UA,url): raise ValueError('robots disallowed')
    time.sleep(max(.7,rp.crawl_delay(UA) or 0))
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=15) as r:
        data=r.read(limit+1)
        if len(data)>limit: raise ValueError('response too large')
        return data
hexre=re.compile(r'#[0-9a-fA-F]{6}(?![0-9a-fA-F])')
def cleanhex(s):
    m=hexre.fullmatch(str(s).strip())
    if not m:return None
    h=m.group().upper(); r,g,b=[int(h[i:i+2],16) for i in (1,3,5)]
    return h if r>=g-12 and r>=b-12 and max(r,g,b)-min(r,g,b)>=5 and min(r,g,b)<247 else None
def tone(s):
    s=s.lower()
    return next((a for a,p in [('olive','olive'),('neutral','neutral'),('cool','cool|rosy|pink'),('warm','warm|golden|yellow')] if re.search(r'\b(?:'+p+r')\b',s)),'')
def norm(s):return re.sub(r'[^a-z0-9]','',s.lower())
def scan_image(url):
    # Only explicit swatch image links; reject heterogeneous / white-background imagery.
    im=Image.open(io.BytesIO(get(url,3_000_000))).convert('RGBA')
    im.thumbnail((128,128))
    w,h=im.size; a=[]
    for y in range(int(h*.3),max(int(h*.7),int(h*.3)+1)):
      for x in range(int(w*.3),max(int(w*.7),int(w*.3)+1)):
        r,g,b,alpha=im.getpixel((x,y))
        if alpha>240 and cleanhex('#%02X%02X%02X'%(r,g,b)):a.append((r,g,b))
    if len(a)<.7*max(1,int(w*.4)*int(h*.4)):return None
    rgb=tuple(round(statistics.median([v[i] for v in a])) for i in range(3))
    if max(statistics.median([abs(v[i]-rgb[i]) for v in a]) for i in range(3))>12:return None
    return cleanhex('#%02X%02X%02X'%rgb)
out=[]; stats=[]
for brand,product,url in sources:
    try:
        html=get(url).decode('utf-8','replace'); soup=BeautifulSoup(html,'html.parser')
        # Ground shade names in the same product's published Shopify variant inventory.
        try:
            j=json.loads(get(url+'.js'))
            variants=j.get('variants',[])
        except Exception:
            variants=[]
            for tag in soup.find_all('script',type='application/json'):
                try:
                    j=json.loads(tag.string or tag.get_text())
                    if isinstance(j,dict) and isinstance(j.get('variants'),list): variants.extend(j['variants'])
                except Exception:pass
        names={}
        for v in variants:
            if not isinstance(v,dict):continue
            for k in ('option1','title','public_title'):
                val=str(v.get(k) or '').strip()
                if val and val.lower() not in ('default title','none') and len(val)<100:names[norm(val)]=val
        candidates={}
        for e in soup.select('[data-swatch-color],[data-color],[data-hex],[style]'):
            swatch_context=' '.join([str(e.get('class','')),str(e.get('data-swatch-color','')),str(e.get('data-hex','')),str(e.get('data-color',''))]).lower()
            if 'swatch' not in swatch_context and not any(e.has_attr(k) for k in ('data-swatch-color','data-hex')):continue
            vals=[e.get(k,'') for k in ('data-swatch-color','data-hex','data-color')]
            vals+=re.findall(r'(?:background(?:-color)?|--[\w-]*swatch[\w-]*|--[\w-]*color[\w-]*)\s*:\s*(#[0-9a-fA-F]{6})',e.get('style',''),flags=re.I)
            colors={c for v in vals if (c:=cleanhex(v))}
            if len(colors)!=1:continue
            label=None
            for el in [e,e.parent,e.parent.parent if e.parent else None]:
                if not el:continue
                for k in ('data-shade','data-shade-name','data-value','data-option-value','aria-label','title','value','data-color-name'):
                    val=str(el.get(k,'')).strip()
                    if norm(val) in names:label=names[norm(val)];break
                if label:break
            if label:candidates.setdefault(label,set()).update(colors)
        records=[]
        for name,colors in candidates.items():
            if len(colors)==1: records.append([brand,product,name,next(iter(colors)),tone(name),url,'brand-published hex',datetime.date.today().isoformat()])
        # No arbitrary variant photos: only variant images explicitly labelled as swatches.
        # Limit image extraction to a small sample per line; source URL retained.
        for v in variants:
            if not isinstance(v,dict):continue
            name=str(v.get('option1') or v.get('title') or '').strip()
            if not name or any(r[2]==name for r in records):continue
            im=v.get('featured_image') or {}
            if not isinstance(im,dict):continue
            src=str(im.get('src') or '')
            alt=str(im.get('alt') or '')
            if 'swatch' not in (src+' '+alt).lower():continue
            if not src:continue
            try:
                imgurl=urllib.parse.urljoin(url,src)
                color=scan_image(imgurl)
                if color:records.append([brand,product,name,color,tone(name),url,'brand swatch image',datetime.date.today().isoformat()])
            except Exception:pass
            if len(records)>=100:break
        out.extend(records);stats.append({'brand':brand,'product':product,'variants':len(names),'usable':len(records),'url':url})
    except Exception as e:stats.append({'brand':brand,'product':product,'error':str(e)[:180]})
# A separate publicly downloadable shade-identity inventory, not a colour measurement.
inventory=[]
try:
    url='https://matchmyfoundation.com/shade-gap-index/shade-gap-index.csv'
    text=get(url).decode('utf-8-sig')
    reader=csv.DictReader(io.StringIO(text))
    fields=reader.fieldnames
    for r in reader:
        if str(r.get('status','')).lower()=='current' and not str(r.get('is_adjuster','')).strip():
            inventory.append(r)
    print('INVENTORY_FIELDS',json.dumps(fields))
    print('INVENTORY_COUNT',len(inventory))
except Exception as e:print('INVENTORY_ERROR',str(e)[:200])
print('HUE_STATS',json.dumps(stats,ensure_ascii=True))
print('HUE_ROWS',json.dumps(out,ensure_ascii=True,separators=(',',':')))
with open('refresh-output.json','w') as f:json.dump({'swatches':out,'stats':stats,'inventory':inventory},f,indent=2)
