# Generates admin/config.yml (run: python admin/make_config.py). Needs PyYAML.
import yaml, os
def F(name,label,w='string',**k): return dict(label=label,name=name,widget=w,**k)
S=lambda n,l:F(n,l); T=lambda n,l:F(n,l,'text'); I=lambda n,l:F(n,l,'image',required=False)
def O(n,l,fields): return dict(label=l,name=n,widget='object',collapsed=True,fields=fields)
def L(n,l,fields,summary='{{fields.title}}'): return dict(label=l,name=n,widget='list',summary=summary,fields=fields)
pg=lambda extra=():[S('title','Browser tab title'),T('description','Short description (search/preview)'),I('hero_image','Top photo'),S('heading','Main heading (put *stars* around a word to highlight it)'),S('intro','Line under the heading'),*extra]
note=[T('note','Note near the bottom'),I('cta_image','Bottom banner photo')]
fields=[
 O('company','Company, footer and buttons',[S('legal_name','Legal name'),S('email','Public email'),S('footer_cta','Footer headline'),S('footer_cta_link','Footer link text'),S('button_text','Main button text'),S('cta_heading','Banner heading (*stars* highlight a word)'),T('disclaimer','Footer legal line (keep the not-an-engineering-firm wording)')]),
 O('home','Home page',[S('title','Browser tab title'),T('description','Short description'),I('hero_image','Top photo'),S('kicker','Small line above heading'),S('heading','Main heading'),T('lead','Intro paragraph'),S('who_heading','Who we are: heading'),T('who_p1','Who we are: paragraph 1'),T('who_p2','Who we are: paragraph 2'),T('not_text','What we are not'),S('services_heading','Services heading'),S('industries_heading','Industries heading')]),
 L('services','Services (home and services page)',[S('title','Name'),T('text','Description'),I('image','Photo'),S('tag','Small note, e.g. subject to readiness (leave empty if none)')]),
 O('services_page','Services page',pg(note)),
 L('industries','Industries',[S('title','Name'),T('text','Description'),I('image','Photo')]),
 O('industries_page','Industries page',pg(note)),
 L('process','How we work: steps',[S('title','Step name'),T('text','Description')]),
 O('process_page','How we work page',pg(note)),
 O('about','About page',[S('title','Browser tab title'),T('description','Short description'),I('hero_image','Top photo'),S('heading','Main heading'),S('intro','Line under the heading'),I('purpose_image','Purpose photo'),S('purpose_heading','Purpose heading'),T('purpose_p1','Purpose paragraph 1'),T('purpose_p2','Purpose paragraph 2'),S('values_heading','Values heading'),L('values','Values',[S('title','Name'),T('text','Text')]),S('expect_heading','What you can expect: heading'),L('expect','What you can expect: items',[S('title','Bold lead-in'),T('text','Text')]),I('expect_image','Photo beside it'),I('cta_image','Bottom banner photo')]),
 O('contact','Contact page',pg([T('form_hint','Hint under the message box'),S('privacy_line','Privacy line')])),
 O('privacy','Privacy page',[S('title','Browser tab title'),S('heading','Heading'),S('intro','Line under the heading'),T('body','Page text (## for headings, **bold**)')]),
 O('terms','Terms page',[S('title','Browser tab title'),S('heading','Heading'),S('intro','Line under the heading'),T('body','Page text (## for headings, **bold**)')]),
]
cfg=dict(backend=dict(name='github',repo='kelanthenergyconsulting/kelanth-website',branch='main',base_url='https://api.netlify.com',auth_endpoint='auth'),media_folder='img',public_folder='img',site_url='/',
 collections=[dict(label='Website',name='site',files=[dict(label='Website text and photos',name='site',file='content/site.json',format='json',fields=fields)])])
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'config.yml'),'w',encoding='utf8').write(yaml.safe_dump(cfg,sort_keys=False,allow_unicode=True,width=200))
print('config.yml written')
