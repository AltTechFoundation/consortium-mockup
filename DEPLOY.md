# AltTech Consortium – launch copy

This folder is the new site, ready for **www.alttechconsortium.in**. It differs from the review mockup in these ways:
- it has no "Design mockup" labels
- search engines and AI assistants are allowed in
- the old site's addresses redirect to the new pages
- the three essays now live on the site itself

Nothing here has been uploaded. The live site has not been touched.

## What's in it
- The 12 site pages, 3 essay pages and a "page not found" page (`404.html`)
- `assets/`: styles, scripts, logos and the hero film
- `sitemap.xml`, `robots.txt`, `llms.txt`, `llms-full.txt`
- Redirect pages for every old address, such as `approach.html`, `solution/solution4.html` and `blogs/blogOne.html`. The full list is in `_redirects/map.csv`.
- `deploy-s3.sh`: the upload script for the existing AWS setup
- `CNAME.example`: needed only for the GitHub Pages option

## Before you launch
- Settle the open items in FIGURES-TO-VERIFY.md (in the mockup repo): A2W ownership, what backs the guarantee, the 36-month payback, and the figures still to check.
- Decide on the savings-estimate form (Google Form, or keep the email link).
- Decide on contact email addresses (@alttech.foundation or @alttechconsortium.in).
- Optional: add visitor statistics and a short privacy page.

Do not edit the files in this folder by hand. Edit `_build/build.py` in the mockup repo, then run `python3 _build/build.py --launch` to rebuild it.

## Option A: upload to the existing AWS setup (recommended)
The domain's settings (Route 53) and hosting (S3 + CloudFront) are both in one AWS account.
1. Install the AWS command-line tool and sign in with an account that can write to the site's bucket.
2. Open `deploy-s3.sh` and fill in `BUCKET` and `DISTRIBUTION` (the S3 bucket name and the CloudFront distribution ID).
3. Run `./deploy-s3.sh`. It:
   - backs up the live site to a `backup-YYYYMMDD` folder
   - uploads the new site and removes the old files
   - adds a permanent (301) redirect for each old address
   - clears CloudFront's cache
4. In the bucket's static website settings, set the **error document** to `404.html`.
5. Check the site (see below).

**To roll back:** run `aws s3 sync backup-YYYYMMDD s3://BUCKET --delete`, then clear the cache again.

## Option B: serve it from GitHub Pages
1. Make this folder the root of a GitHub Pages site, and rename `CNAME.example` to `CNAME`.
2. In Route 53, point `www` to `<github-user>.github.io` (a CNAME record). Point the bare domain to GitHub's four Pages IP addresses (A records).
3. In the repository settings, turn on "Enforce HTTPS".

GitHub Pages can't send true 301 redirects, so the old addresses use the redirect pages in this folder instead. Google treats these much like 301s.

## After launch
- Open the home page, a solution page, an essay and an old address such as `/approach`, and check each one.
- Add the site to **Google Search Console** and **Bing Webmaster Tools**, and submit `https://www.alttechconsortium.in/sitemap.xml`.
- Create or update the **Google Business Profile** for AltTech Consortium, Bengaluru.
- Ask partners, clients and AltTech Foundation to link to the new site.
