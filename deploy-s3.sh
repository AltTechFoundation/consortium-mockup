#!/bin/bash
# Upload the new site to the existing AWS setup. Read DEPLOY.md first.
# Fill in these two values (ask whoever manages the AWS account):
BUCKET="your-s3-bucket-name"
DISTRIBUTION="your-cloudfront-distribution-id"
set -euo pipefail
cd "$(dirname "$0")"
case "$BUCKET" in your-*) echo "Set BUCKET and DISTRIBUTION at the top of this file first."; exit 1;; esac

# 1. Back up the current live site
mkdir -p "backup-$(date +%Y%m%d)" && aws s3 sync "s3://$BUCKET" "backup-$(date +%Y%m%d)"

# 2. Upload the new site and remove the old site's files
aws s3 sync . "s3://$BUCKET" --delete --exclude ".git*" --exclude "_*" --exclude "backup-*" --exclude "*.md" --exclude "*.sh" --exclude "CNAME.example" --include "ai-guide.md"
# Text files for AI assistants: say they are UTF-8 so ₹ and – show correctly
for f in llms.txt llms-full.txt; do aws s3 cp "$f" "s3://$BUCKET/$f" --content-type "text/plain; charset=utf-8" > /dev/null; done
aws s3 cp ai-guide.md "s3://$BUCKET/ai-guide.md" --content-type "text/markdown; charset=utf-8" > /dev/null

# 3. Send every old address (with or without .html) to its new page
aws s3api put-object --bucket "$BUCKET" --key "about" --website-redirect-location "/about.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "contact" --website-redirect-location "/contact.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "managed" --website-redirect-location "/sectors.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "managed.html" --website-redirect-location "/sectors.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "altech" --website-redirect-location "/give-back.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "altech.html" --website-redirect-location "/give-back.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "project" --website-redirect-location "/index.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "project.html" --website-redirect-location "/index.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "team" --website-redirect-location "/about.html#team" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "team.html" --website-redirect-location "/about.html#team" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "approach" --website-redirect-location "/how-it-works.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "approach.html" --website-redirect-location "/how-it-works.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "engage" --website-redirect-location "/how-it-works.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "engage.html" --website-redirect-location "/how-it-works.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "resource" --website-redirect-location "/resources.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "resource.html" --website-redirect-location "/resources.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution" --website-redirect-location "/solutions.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution.html" --website-redirect-location "/solutions.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution1" --website-redirect-location "/cooling.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution1.html" --website-redirect-location "/cooling.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution2" --website-redirect-location "/solutions.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution2.html" --website-redirect-location "/solutions.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution3" --website-redirect-location "/solutions.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution3.html" --website-redirect-location "/solutions.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution4" --website-redirect-location "/water.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution4.html" --website-redirect-location "/water.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution5" --website-redirect-location "/solar.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution5.html" --website-redirect-location "/solar.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution6" --website-redirect-location "/monitoring.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution6.html" --website-redirect-location "/monitoring.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution7" --website-redirect-location "/cooling.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution7.html" --website-redirect-location "/cooling.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution8" --website-redirect-location "/cooling.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution8.html" --website-redirect-location "/cooling.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution9" --website-redirect-location "/monitoring.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "solution/solution9.html" --website-redirect-location "/monitoring.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "blogs/blogOne" --website-redirect-location "/essay-water-used-once.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "blogs/blogOne.html" --website-redirect-location "/essay-water-used-once.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "blogs/blogTwo" --website-redirect-location "/essay-office-water-fix.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "blogs/blogTwo.html" --website-redirect-location "/essay-office-water-fix.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "blogs/blogThree" --website-redirect-location "/essay-water-woes-india-cities.html" --content-type text/html > /dev/null
aws s3api put-object --bucket "$BUCKET" --key "blogs/blogThree.html" --website-redirect-location "/essay-water-woes-india-cities.html" --content-type text/html > /dev/null

# 4. Clear CloudFront's cache so visitors get the new site straight away
aws cloudfront create-invalidation --distribution-id "$DISTRIBUTION" --paths "/*"
echo "Done. Check https://www.alttechconsortium.in/ and https://www.alttechconsortium.in/approach (should land on How it works)."
