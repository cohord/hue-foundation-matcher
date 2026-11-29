# Development notes

## Baseline
The original Hue v1.1 HTML is retained in index.html, with PWA metadata and service worker registration added. Relative paths support GitHub project Pages. The app provides photo upload and camera picker, manual multi-point sampling, lighting correction, colour matching and CSV catalogue import. The service worker caches only the static app shell, not selfies. It prefers the network for updates. Increment CACHE in sw.js when changing the shell.

## Test checklist
- Safari on iPhone: choose HEIC from Photos, take a selfie, choose JPEG, upload a portrait and landscape image, verify orientation and sample positions.
- Check large photo decoding and graceful failure; HEIC fallback fetches heic2any@0.0.4 from jsDelivr only when needed. Retry with JPEG if unsupported.
- Verify demo, sampling, undertone filter, reference correction, CSV import and match export.
- Install via Safari Share → Add to Home Screen, confirm icon and standalone layout, then reopen offline with JPEG or demo.
- Compare recommended matches against real foundation swatches across skin depths and lighting conditions. Current catalogue is partial and not commercially validated.

## Roadmap
Expand and validate current shade data with licensed or original measured swatches; improve calibration and automatic sample selection; test across iPhone models. Never upload selfies or add analytics without explicit user consent.
