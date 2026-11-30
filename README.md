# AltTech Consortium – site mockup

A design mockup of a rebuilt alttechconsortium.in, written in the direct A2W voice and design language. It is **not** the live site and does not touch it. Every page carries a "Design mockup" banner and asks search engines not to index it.

## Pages
- `index.html`: Home
- `solutions.html`: Solutions overview
  - `water.html` (A2W), `cooling.html`, `solar.html`, `waste.html`, `monitoring.html`
- `sectors.html`: Who we work with
- `how-it-works.html`: How it works (the old Approach and How to Engage pages, merged)
- `about.html`: About and team
- `give-back.html`: We give back
- `resources.html`: Essays (links to the live blog posts)
- `contact.html`: Contact

## Editing
The pages are generated. Edit `_build/build.py`, then run:

    python3 _build/build.py

Styles are in `assets/style.css`. The parallax, reveal-on-scroll and mobile-menu scripts are in `assets/site.js`. Motion switches off for visitors who have "reduce motion" turned on.

To preview locally: `node _build/serve.js`, then open http://localhost:3200

## Before this becomes real
See `FIGURES-TO-VERIFY.md`.
