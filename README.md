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

## Home hero film
`assets/hero.mp4` and `assets/hero.webm` (muted, about 4 MB each) and `assets/hero-poster.jpg` are compressed from `Consortium_AI.mp4` (ATF/Films/AI graphics/Outs). To replace the film, re-encode with:

    ffmpeg -i SOURCE.mp4 -an -c:v libx264 -preset slow -crf 30 -pix_fmt yuv420p -movflags +faststart assets/hero.mp4
    ffmpeg -i SOURCE.mp4 -an -c:v libvpx-vp9 -b:v 0 -crf 42 -row-mt 1 assets/hero.webm
    ffmpeg -ss 0.5 -i SOURCE.mp4 -frames:v 1 -q:v 4 assets/hero-poster.jpg

## Search engines and AI assistants
`_build/build.py` writes, for every page: a search title and description (the `SEO` table), a canonical link, social-share tags, and schema.org structured data (Organization, Service, FAQ, breadcrumbs). It also writes:
- `sitemap.xml` and `robots.txt`
- `llms.txt`: a short summary of the company and its pages for AI assistants
- `llms-full.txt`: the whole site as plain text in one file (about 5,400 words)

**Switch before going live.** While this is a mockup, `INDEXABLE = False` keeps search engines out, so the mockup never competes with the real site. On the real domain, set `INDEXABLE = True` (and `SITE` if the address changes), rebuild, then submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools.

## Launch copy
`python3 _build/build.py --launch` writes a ready-to-upload copy to `~/Projects/consortium-launch`. That folder is a separate local repository that pushes to the `launch` branch of this GitHub repo. The copy has no mockup labels, has indexing on, and includes redirects for the old site's addresses. See `_build/DEPLOY.md`.
