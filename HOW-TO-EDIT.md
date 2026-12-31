# How to edit the KELANTH website

## Everyday edits (no coding)
1. Go to the site address followed by `/admin` (for example `https://your-site/admin`).
2. Log in with the email invitation you were sent.
3. Open **Website text and photos**. Each section (Home, Services, About, Contact...) opens like a form.
4. Change the text, or click an image box to upload a new photo (JPG, about 2000 px wide, under 500 KB is ideal).
5. Click **Publish**. The site updates by itself in about a minute.

Tips
- Put `*stars*` around one word in a heading to show it in the highlighted italic style.
- Services and Industries are lists: add, remove or drag to reorder.
- Only use photos you have the licence for. Do not add client names, logos, testimonials or partners unless management has approved them.
- Keep the "not a licensed engineering firm" wording in the footer and on the Terms page.
- Management approval is needed before any change goes live.

## One-time setup (done by the account owner)
1. The site lives in the private GitHub repository `kelanthenergyconsulting/kelanth-website` and is published by Netlify (account admin@kelanthenergyconsulting.com). Every change saved to the `main` branch rebuilds the site.
2. Editor login uses GitHub. Each editor needs a free GitHub account and must be added under the repository: Settings > Collaborators (write access).
3. To switch on the `/admin` login: create a GitHub OAuth App (GitHub > Settings > Developer settings > OAuth Apps) with callback URL `https://kelanth-website.netlify.app/api/callback`. Then in Netlify > Project configuration > Environment variables add `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET` (mark the secret as secret). The helper code is in `netlify/functions`. The owner does this step; keep the secret private.
4. Domain: add only A / CNAME records at the registrar. Do not change nameservers, MX, SPF or other mail records.
5. Remove the `noindex` tag (in `build.py`) only when management approves the launch.

## If the editor ever stops working
Text lives in `content/site.json`; photos in `img/`. Edit the file, run `python build.py`, and upload. Nothing else is needed.
