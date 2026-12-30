# NEXUSENA brand identity — Fraud Risk Intelligence

## Approved source

The NEXUSENA assets are taken from the owner's private Google Drive **Logo / NEXUSENA_Identity_2_0** identity pack, updated **30 December 2026**. The approved identity is the third Figma concept, with the cyan → blue → lavender → violet signature X. The brand source is private; only approved logo artwork is published in this repository.

No new/reinterpreted logo was generated for Fraud Risk Intelligence. The repository contains copies of all three official **SVG** exports:

| Identity source file | Repository asset | Verified SHA-256 |
|---|---|---|
| `NEXUSENA_Official_Midnight_Logo.svg` | `docs/assets/nexusena-official-midnight.svg` | `a9484455fdb854977bd62c84a583573f61e5a9875ebc864c95aafe3f662d0317` |
| `NEXUSENA_Official_Transparent_Logo.svg` | `docs/assets/nexusena-official-transparent.svg` | `8dc9b07958e30bae37672d9e3de22f82b018182e69b0823628e6e6f3fd26c8d8` |
| `NEXUSENA_Official_X_Transparent.svg` | `docs/assets/nexusena-official-mark.svg` | `dee79f9dc80fc41333eba8066dab07dfae54cc97c289e3b48bda812647b6ce77` |

`webapp/static/seo/favicon.svg` is **byte-identical** to the approved X icon and is the canonical web-serving asset. The SVG contains vector artwork; it is not an external Drive hotlink and does not require a network connection at runtime.

## Actual product usage

- `README.md`: official Midnight wordmark on the project's public GitHub landing page.
- `webapp/static/index.html`: approved X in the left navigation rail instead of the original `NX` text placeholder.
- `webapp/static/decision-studio.html`: the same approved X instead of the original single-letter `N` placeholder.
- `/research`: the approved X and the same NEXUSENA color family.
- `/`, `/studio` and `/research`: the same X-based favicon served from `/static/seo/favicon.svg`.
- Navigation mark remains decorative (`alt=""`, `aria-hidden="true"`) because adjacent text names the NEXUSENA application. Explicit width/height avoids layout shift. Color, contrast and focus styling remain in each page's existing stylesheets.

Colors taken from the official source: `#0B0F19`, `#061524`, `#00E0FF`, `#4EA8FF`, `#8F9BFF`, `#6E55C6`, `#B9C5CE`.

## Update procedure

If the owner publishes a new approved NEXUSENA identity pack, replace the canonical assets as an explicitly reviewed brand update. Recompute source checksums, update the tests and document provenance. Do not replace the vector logo with a mock `N`/`NX`, an AI approximation, an unofficial social banner, or a private Google Drive hotlink. Run Python CI, Docker smoke, native Chromium desktop/mobile checks and public release controls independently. Firefox/WebKit and broader interaction acceptance remain tracked in issue #29; the Playwright workflow stays disabled.

This is **brand integration only**. It does not refresh IEEE-CIS data, recalibrate predictions or verify live BigQuery/production release.
