# Hue v2.1 — foundation catalogue

6586 usable shade records, 105 brands and 312 brand/product lines. Source: The Pudding, [The Naked Truth (March 2021)](https://pudding.cool/2021/03/foundation-names/), [allShades.csv](https://github.com/the-pudding/data/blob/master/foundation-names/allShades.csv) at blob 1e3442a2ee20dcf5c9f0ad8c1ef6378e6992704c. US Sephora/Ulta January 2021 snapshots, MIT licence reproduced in data/LICENSE-PUDDING.txt. Source rows 6816; excluded 170 rows (explicit non-foundation categories, invalid or obviously achromatic/blue/green/white swatches); deduplicated 60 repeat brand/product/shade keys, retaining first. Some face tints, BB/CC creams and powder foundations remain. Shade names combine published code and name when both present. Undertones are only recorded if explicitly described in source text; not inferred from brand codes. Swatches are retailer image-derived approximations, not spectrophotometric measurements; availability and current formulations not verified. Not an exhaustive current catalogue. No artificial shades created.

Matching retains CIEDE2000 thresholds (<=8 and <=5 above closest), all-brand shortlist prioritises one match per brand before filling additional slots, and a brand filter permits up to eight within a brand. No forced match. Catalogue is a local versioned JS file cached by the service worker; no photo leaves the browser. No current NZ retailer availability lookup. The 2026 Match My Foundation dataset uses illustrative interpolated hex values and was not merged into colour-distance matching.

Validation: source schema, record counts, valid hex, unique brand/product/shade keys, major-brand coverage, JS syntax and sample ranking when available. Physical shade accuracy and iPhone face mesh integration still require testing.

## Brand counts

| Brand | Shades |
|---|---:|
| bareMinerals | 368 |
| SEPHORA COLLECTION | 229 |
| Clinique | 217 |
| Tarte | 216 |
| MAC | 185 |
| MAKE UP FOR EVER | 170 |
| Estée Lauder | 160 |
| Too Faced | 159 |
| Dior | 153 |
| L'Oréal | 152 |
| FENTY BEAUTY by Rihanna | 150 |
| Laura Mercier | 147 |
| COVER FX | 144 |
| Bobbi Brown | 137 |
| KVD Vegan Beauty | 136 |
| ULTA | 132 |
| It Cosmetics | 128 |
| Lancôme | 124 |
| NYX Professional Makeup | 119 |
| NARS | 116 |
| Maybelline | 115 |
| Armani Beauty | 115 |
| Urban Decay Cosmetics | 110 |
| HOURGLASS | 109 |
| Milani | 91 |
| PÜR | 87 |
| CoverGirl | 84 |
| Natasha Denona | 83 |
| Morphe | 80 |
| Yves Saint Laurent | 80 |
| TOM FORD | 79 |
| Makeup Revolution | 78 |
| Charlotte Tilbury | 76 |
| Smashbox | 70 |
| HUDA BEAUTY | 69 |
| MILK MAKEUP | 63 |
| jane iredale | 57 |
| Givenchy | 56 |
| Anastasia Beverly Hills | 54 |
| Dermablend | 54 |
| UOMA Beauty | 51 |
| Revlon | 50 |
| Jouer Cosmetics | 50 |
| Shiseido | 49 |
| BECCA Cosmetics | 48 |
| Rare Beauty by Selena Gomez | 48 |
| Wet n Wild | 47 |
| KEVYN AUCOIN | 46 |
| Guerlain | 44 |
| ZOEVA | 43 |
| Exa | 43 |
| BLK/OPL | 42 |
| Juvia's Place | 42 |
| The Ordinary | 42 |
| ColourPop | 42 |
| SMITH & CULT | 42 |
| Dose Of Colors | 42 |
| beautyblender | 40 |
| Gucci | 40 |
| Benefit Cosmetics | 39 |
| La Mer | 39 |
| ILIA | 36 |
| PAT McGRATH LABS | 36 |
| Catrice | 33 |
| Bite Beauty | 32 |
| Beauty Bakerie | 30 |
| Origins | 30 |
| J.Cat Beauty | 29 |
| e.l.f. Cosmetics | 26 |
| L.A. Girl | 25 |
| LORAC | 25 |
| NUDESTIX | 24 |
| Pacifica | 24 |
| Wander Beauty | 24 |
| Burt's Bees | 23 |
| Almay | 20 |
| VDL | 18 |
| LAWLESS | 17 |
| Physicians Formula | 16 |
| Ofra Cosmetics | 16 |
| Kosas | 16 |
| rms beauty | 16 |
| Au Naturale | 15 |
| florence by mills | 15 |
| Essence | 15 |
| W3LL PEOPLE | 14 |
| surratt beauty | 14 |
| Juice Beauty | 13 |
| Elcie Cosmetics | 12 |
| FLOWER Beauty | 11 |
| Koh Gen Do | 10 |
| Josie Maran | 9 |
| Perricone MD | 8 |
| Pretty Vulgar | 8 |
| Hynt Beauty | 7 |
| Antonym | 7 |
| AMOREPACIFIC | 5 |
| lilah b. | 5 |
| Winky Lux | 4 |
| Dr. Jart+ | 4 |
| boscia | 4 |
| Marc Jacobs Beauty | 3 |
| COOLA | 3 |
| KIKO Milano | 2 |
| Black Up | 1 |
