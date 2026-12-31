# Builds the site from content/site.json. Edit text/photos in content/site.json
# (or through /admin), then run: python build.py
import json, re, html, os
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content', 'site.json'), encoding='utf8'))
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def e(s):
    """Escape text; *word* becomes emphasis; straight apostrophes become curly."""
    s = html.escape(s, quote=False).replace("'", '\u2019')
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
def a(s):
    """Escape for an attribute (no emphasis marks)."""
    return html.escape(s.replace('*', ''), quote=True)
def md(s):
    out = []
    for blk in s.split('\n\n'):
        blk = blk.strip()
        if not blk: continue
        if blk.startswith('## '):
            out.append(f'<h2>{html.escape(blk[3:], quote=False)}</h2>')
        else:
            t = html.escape(blk, quote=False).replace("'", '\u2019')
            out.append('<p>' + re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t) + '</p>')
    return ''.join(out)

CO = C['company']
NAME = html.escape(CO['legal_name'], quote=False)
EM = CO['email']
BTN = e(CO['button_text'])
NAV = [('services','Services'),('industries','Industries'),('about','About'),('how-we-work','How We Work')]

def head(title, desc, cur):
    links = ''.join(f'<a href="{k}.html"{" aria-current=page" if k==cur else ""}>{t}</a>' for k,t in NAV)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{a(title)}</title><meta name="description" content="{a(desc)}"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#0c2237">
<link rel="icon" href="assets/favicon.ico"><link rel="preload" href="fonts/serif-400.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap"><a class="logo" href="index.html" aria-label="KELANTH home"><img class="lw" src="assets/kelanth-horizontal-white.svg" alt="{NAME}"><img class="lc" src="assets/kelanth-horizontal-color.svg" alt="" aria-hidden="true"></a>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button>
<nav aria-label="Main">{links}<a class="pill" href="contact.html"{" aria-current=page" if cur=="contact" else ""}>Contact</a></nav></div></header><main id="main">'''

FOOT = f'''</main><footer class="f"><div class="wrap"><div class="fbig">{e(CO['footer_cta'])}<br><a href="contact.html" style="display:inline;text-decoration:underline;text-underline-offset:10px;text-decoration-thickness:1px">{e(CO['footer_cta_link'])}</a></div>
<div class="cols"><div><img src="assets/kelanth-horizontal-white.svg" alt="KELANTH"></div>
<div><h4>Company</h4><a href="about.html">About</a><a href="how-we-work.html">How We Work</a><a href="contact.html">Contact</a></div>
<div><h4>Work</h4><a href="services.html">Services</a><a href="industries.html">Industries</a></div>
<div><h4>Contact</h4><a href="mailto:{EM}">{EM}</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div></div>
<p class="lim">&copy; 2026 {NAME} {e(CO['disclaimer'])}</p></div></footer>
<script src="main.js"></script></body></html>'''

def phero(k, h, p, img):
    return f'<section class="ph2"><img src="{img}" alt=""><div class="wrap"><p class="k">{e(k)}</p><h1>{e(h)}</h1><p>{e(p)}</p></div></section>'
def cta(img):
    return f'<section class="cta"><img src="{img}" alt=""><div class="wrap rv"><h2>{e(CO["cta_heading"])}</h2><a class="btn" href="contact.html">{BTN}</a></div></section>'

SV = C['services']
def svc_block():
    rows = ''.join(f'<div class="row rv" tabindex="0"><span class="n">0{i+1}</span><div><h3>{e(s["title"])}</h3><p>{e(s["text"])}</p>{"<span class=tag>"+e(s["tag"])+"</span>" if s.get("tag") else ""}</div><span class="ar">&rarr;</span></div>' for i,s in enumerate(SV))
    pics = ''.join(f'<img src="{s["image"]}" alt="" loading="lazy">' for s in SV)
    return f'<div class="svc"><div class="rows">{rows}</div><div class="sticky" aria-hidden="true">{pics}</div></div>'
def ind_block():
    return '<div class="ind">' + ''.join(f'<a href="industries.html" class="rv"><img src="{i["image"]}" alt="" loading="lazy"><span>{e(i["title"])}<small>{e(i["text"])}</small></span></a>' for i in C['industries']) + '</div>'
def proc_block():
    return '<div class="proc"><div class="st"><p class="k d">How we work</p><h2>Five steps. <em>No surprises.</em></h2></div><div class="pl">' + ''.join(f'<div class="pi rv"><span class="num">{i+1}</span><div><h3>{e(s["title"])}</h3><p>{e(s["text"])}</p></div></div>' for i,s in enumerate(C['process'])) + '</div></div>'

pages = {}
H = C['home']
h = head(H['title'], H['description'], '')
h += f'''<section class="hero"><img src="{H['hero_image']}" alt="Energy infrastructure at sunset"><div class="wrap"><p class="k">{e(H['kicker'])}</p>
<h1>{e(H['heading'])}</h1>
<p class="lead">{e(H['lead'])}</p>
<a class="btn" href="contact.html">{BTN}</a><a class="lnk" href="services.html">See what we do</a></div><span class="scrollcue">Scroll</span></section>
<section class="s"><div class="wrap two"><div class="rv"><p class="k d">Who we are</p><p class="big">{e(H['who_heading'])}</p></div>
<div class="body rv"><p>{e(H['who_p1'])}</p>
<p>{e(H['who_p2'])}</p>
<p class="not"><b>What we are not.</b> {e(H['not_text'])}</p></div></div></section>
<section class="s dark"><div class="wrap"><p class="k d">Services</p><h2 class="rv">{e(H['services_heading'])}</h2>{svc_block()}</div></section>
<section class="s"><div class="wrap"><p class="k d">Industries</p><h2 class="rv">{e(H['industries_heading'])}</h2>{ind_block()}</div></section>
<section class="s alt"><div class="wrap">{proc_block()}</div></section>
{cta(C['services_page']['cta_image'])}''' + FOOT
pages['index'] = h

P = C['services_page']
h = head(P['title'], P['description'], 'services')
h += phero('Services', P['heading'], P['intro'], P['hero_image']) + f'<section class="s dark" style="padding-top:60px"><div class="wrap">{svc_block()}<p class="lim" style="color:#8aa2b6;font-size:14px;margin-top:40px;border:0;padding:0">{e(P["note"])}</p></div></section>{cta(P["cta_image"])}' + FOOT
pages['services'] = h

P = C['industries_page']
h = head(P['title'], P['description'], 'industries')
h += phero('Industries', P['heading'], P['intro'], P['hero_image']) + f'<section class="s"><div class="wrap">{ind_block()}<p class="not" style="margin-top:40px">{e(P["note"])}</p></div></section>{cta(P["cta_image"])}' + FOOT
pages['industries'] = h

A = C['about']
vals = ''.join(f'<div><h3>{e(v["title"])}</h3><p>{e(v["text"])}</p></div>' for v in A['values'])
exp = ''.join(f'<li><b>{e(v["title"])}</b> {e(v["text"])}</li>' for v in A['expect'])
h = head(A['title'], A['description'], 'about')
h += phero('About KELANTH', A['heading'], A['intro'], A['hero_image']) + f'''<section class="s"><div class="wrap two"><div class="photo rv"><img src="{A['purpose_image']}" alt="People in a planning meeting"></div><div class="body rv"><p class="k d">Our purpose</p><p class="big">{e(A['purpose_heading'])}</p>
<p>{e(A['purpose_p1'])}</p><p>{e(A['purpose_p2'])}</p></div></div></section>
<section class="s alt"><div class="wrap"><p class="k d">Values</p><h2>{e(A['values_heading'])}</h2><div class="vals">{vals}</div></div></section>
<section class="s"><div class="wrap two"><div class="rv"><p class="k d">Working with us</p><h2>{e(A['expect_heading'])}</h2><ul class="exp">{exp}</ul></div><div class="photo rv"><img src="{A['expect_image']}" alt="Energy site" loading="lazy"></div></div></section>{cta(A['cta_image'])}''' + FOOT
pages['about'] = h

P = C['process_page']
h = head(P['title'], P['description'], 'how-we-work')
h += phero('How we work', P['heading'], P['intro'], P['hero_image']) + f'<section class="s"><div class="wrap">{proc_block()}<p class="not" style="margin-top:50px">{e(P["note"])}</p></div></section>{cta(P["cta_image"])}' + FOOT
pages['how-we-work'] = h

K = C['contact']
areas = ''.join(f'<option>{e(s["title"])}</option>' for s in SV) + '<option>Other</option>'
h = head(K['title'], K['description'], 'contact')
h += phero('Contact', K['heading'], K['intro'], K['hero_image']) + f'''<section class="s"><div class="wrap two top"><form id="enq" name="enquiry" method="POST" action="/contact.html" data-netlify="true" netlify-honeypot="_honey" aria-label="Enquiry form"><input type="hidden" name="form-name" value="enquiry">
<div><label for="n">Name</label><input id="n" name="name" required autocomplete="name"></div>
<div><label for="o">Organization</label><input id="o" name="org" autocomplete="organization"></div>
<div><label for="e">Email</label><input id="e" name="email" type="email" required autocomplete="email"></div>
<div><label for="a">Area of interest</label><select id="a" name="area">{areas}</select></div>
<div><label for="m">How can we help?</label><textarea id="m" name="msg" required></textarea><p class="hint">{e(K['form_hint'])}</p></div>
<input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;opacity:0;height:0"><div><button class="btn" type="submit">Send enquiry</button><p class="hint fmsg" role="status" aria-live="polite"></p></div></form>
<div class="contact-d"><p class="k d">Email</p><p class="big"><a href="mailto:{EM}">{EM}</a></p><p class="body" style="color:var(--mut);max-width:420px">{e(K['privacy_line'])} <a href="privacy.html">privacy notice</a>.</p></div></div></section>''' + FOOT
pages['contact'] = h

for key, extra in (('privacy', f'<h2>Contact</h2><p><a href="mailto:{EM}">{EM}</a></p>'), ('terms', '')):
    L = C[key]
    h = head(L['title'], L['intro'], '')
    h += phero('Legal', L['heading'], L['intro'], 'img/pylon-dusk.jpg') + f'<section class="s"><div class="wrap prose">{md(L["body"])}{extra}</div></section>' + FOOT
    pages[key] = h

for k, v in pages.items():
    open(f'{k}.html', 'w', encoding='utf8').write(v)
print('built', len(pages), 'pages')
