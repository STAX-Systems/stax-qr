# STAX QR

[![Namespace](https://img.shields.io/badge/namespace-STAX--Systems-1B4F72)](https://alanwoodyard.com)
[![Stack](https://img.shields.io/badge/stack-Zero--dependency_SVG_QR-1A5276)](https://alanwoodyard.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-10B981)](./LICENSE)

[Alan Woodyard](https://alanwoodyard.com)

STAX QR builds a batch of SVG and PNG QR codes in the browser. Payloads stay on the machine that opened the page. The page does not send batch data to a server.

The checkout folder is `stax-product-bulk-qr-code-generator`. The GitHub repository under STAX-Systems is `stax-qr`. Fleet entity id: `stax-qr`.

Registered tagline: standalone batch QR generator used by the SeeWhatSticks storefront.

Public page: https://seewhatsticks.tech/bulk-qr/

## Files and runtime

The page has no package install step. The runtime files are in this folder.

- `build_fastlane.py` writes `dist/BulkQRGenerator.html` and `dist/BulkQRGenerator-v1.zip`. Run it with `python build_fastlane.py`.
- `index.html`, `app.js`, and `style.css` are the row grid, validation, QR generation, and export page.
- `qrcode-generator.js` draws the codes. `qrcode-generator-utf8.js` selects UTF-8 bytes for the payload text. `qrcode-generator.LICENSE` is its MIT license.
- `jszip.min.js` and `jszip.LICENSE.markdown` are the bundled ZIP library and its MIT license. JSZip 3.10.1 is vendored. The browser does not fetch it at runtime.
- `assets/` holds generator artwork.
- `cli.js` checks a newline list of payloads. It does not draw codes. Usage: `node cli.js <lines.txt> [-o report.txt]`.

SeeWhatSticks can embed the page.

The web tool is free to run. Vector SVG export and Avery 5160 sheets are the $4.99 Pro path. The Stripe link lives in `index.html` and `app.js`. A key shaped `STAX-QR-PAYLOAD-CHECKSUM` is checked in the browser with Web Crypto. That check does not call Stripe.

## Commands

```text
python build_fastlane.py
node cli.js lines.txt
```

There is no account in the page script. An optional `/stats/script.js` tag is separate from the batch. Batch payloads are not part of that tag.

## Boundaries

Payloads and exported files stay in the browser profile, or in `dist/` after a local build. Do not add a runtime dependency that must be downloaded before a code can be encoded.

## License

The client-side generator source is Apache-2.0. Copyright 2026 Alan Woodyard. The optional Pro license key unlocks batch/commercial convenience features in the hosted app.

`qrcode-generator.LICENSE` and `jszip.LICENSE.markdown` stay with those bundled files.
