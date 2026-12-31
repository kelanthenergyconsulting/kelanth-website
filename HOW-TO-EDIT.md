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

## One-time setup (done by the account owner, with help)
1. Put the `website` folder in a private GitHub repository owned by KELANTH.
2. Create a free Netlify account owned by KELANTH and import that repository. Build command `python build.py`, publish folder `.` (already set in `netlify.toml`).
3. In Netlify: Site settings > Identity > Enable. Registration: Invite only. Then Services > Git Gateway > Enable.
4. Invite the people who may edit, by email.
5. Domain: add only A / CNAME records at the registrar. Do not change nameservers, MX, SPF or other mail records.
6. Remove the `noindex` tag (in `build.py`) only when management approves the launch.

## If the editor ever stops working
Text lives in `content/site.json`; photos in `img/`. Edit the file, run `python build.py`, and upload. Nothing else is needed.
