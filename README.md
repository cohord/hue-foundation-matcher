# Hue — Foundation Finder

Mobile-first foundation matching prototype (v1.1 PWA). All selfie sampling and matching happen in the browser. No account or backend.

## Open the app

https://cohord.github.io/hue-foundation-matcher/ (after Pages is enabled).

## Publish

In repository Settings → Pages, select **Deploy from a branch**, **main**, **/ (root)**, then Save. Subsequent commits to main deploy automatically. On iPhone: open the URL in Safari, tap Share → Add to Home Screen → Add (enable Open as Web App if shown).

## Development

Static HTML, CSS and JavaScript; no build step. Use a local static HTTP server for development. See [development notes](docs/development.md).

## Limitations

Digital shade estimates only; confirm against physical swatches. Historical product data is incomplete. HEIC fallback requires a network connection to download the pinned heic2any decoder; photos are not sent to a server by the app. Physical iPhone testing is outstanding.
