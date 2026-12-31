"""Generate both language editions. Run with Python 3.10+ from any folder."""
from html import escape
from pathlib import Path
from collections import defaultdict
import json,re
from figure import EMBLEM, MODEL

HERE=Path(__file__).resolve().parent
DIST=HERE.parent/'dist'
HOST=''
EDITION=['zh','en']
SLOGAN=['在科学与神学的交汇处思考','Reflections at the Intersection of Science and Theology.']
DRAWING_ALT=['青绿轨道环绕金色十字，莫比乌斯环象征科学与神学密不可分。',
             'A teal orbit encircles a gold cross. The continuous Möbius strip symbolizes the inseparability of science and theology.']
# Each title can specify natural line breaks between phrases.
NOTES={
    '/notes/effective-altruism/':{
        'title':(
            ('有效利他主义是','本世纪最重大的思想'),
            ('Effective altruism is this century’s biggest idea',),
        ),
        'body':(
            '<p><strong><a href="https://www.effectivealtruism.org/">有效利他主义</a>既是一种哲学理念，也是一场社会运动。它鼓励人们把同情与关怀、证据与理性结合起来，寻找帮助他人最有效的方式。</strong></p>',
            '<p><strong><a href="https://www.effectivealtruism.org/">Effective altruism</a> is a philosophy and movement that encourages people to combine compassion and care with evidence and reason to find the most effective ways to help others</strong></p>',
        ),
    },
}
LECTURES=json.loads((HERE/'lectures.json').read_text(encoding='utf8'))
CURRENT=next(row for row in LECTURES if row['route']=='/methodology/')
assert len({s['route'] for s in LECTURES})==len(LECTURES)
arrow='<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.65" aria-hidden="true"><path d="M3 12h17m-7-7 7 7-7 7"/></svg>'
navlinks={'/':('首页','Home'),'/experiment/':('互动实验','Experiment'),'/lectures/':('系列讲座','Lectures'),'/notes/':('读书笔记','Reading notes'),'/about/':('关于','About')}
def zh_en(c,e):
    return f'<span class="zh">{escape(c)}</span><span class="en">{escape(e)}</span>'
def text(c,e):
    return (c,e)[en]
def local(route):
    return ('/en' if en else '')+route
def link(route):
    return f'href="{local(route)}" data-st-route="{route}"'
def inline(route,label):
    return f'<a class="extra-link" {link(route)}>{zh_en(*label)}{arrow}</a>'
def header(route):
    active='/lectures/' if route==CURRENT['route'] else route
    if route in NOTES: active='/notes/'
    nav=''
    for address,names in navlinks.items():
        cur=' aria-current="page"' if address==active else ''
        nav+=f'<a {link(address)}{cur}>{zh_en(*names)}</a>'
    lang=''
    for i,(code,name) in enumerate([('zh-CN','中文'),('en','EN')]):
        current=' aria-current="true"' if en==i else ''
        href=('/en' if i else '')+route
        if i: lang+='<i aria-hidden="true">/</i>'
        lang+=f'<a lang="{code}" hreflang="{code}" href="{href}" aria-label="{"English" if i else "中文"}"{current}>{name}</a>'
    return f'''<header class="band"><div class="wrap">
<a class="identity" {link('/')}><img src="/assets/mark.svg" width="36" height="34" alt="">Seeing Theology</a>
<div class="main-nav"><nav class="menu" aria-label="主导航 / Main">{nav}</nav>
<div class="st-lang" role="group" aria-label="语言 / Language">{lang}</div></div></div></header>'''
def footer():
    return f'''<footer class="wrap folio"><a {link('/')} class="signature">Seeing Theology</a>
    <nav aria-label="页尾 / Footer"><a {link('/experiment/')}>{zh_en('预知与自由意志','Foreknowledge and Free Will')}</a>
    <a {link('/lectures/')}>{zh_en(*navlinks['/lectures/'])}</a><a {link('/about/')}>{zh_en(*navlinks['/about/'])}</a></nav></footer>'''
def intro():
    hint=text('拖动或按方向键旋转，点击暂停或继续','Drag or use arrow keys to rotate. Click to pause or resume.')
    label=text('暂停莫比乌斯带自动旋转','Pause automatic rotation of the Möbius strip')
    return f'''<header class="brand-block"><div><h1>{zh_en('看见那看不见的','Seeing the Unseen')}</h1><p>{zh_en(*SLOGAN)}</p></div>
    <button class="drawing" type="button" disabled title="{hint}" aria-label="{label}" aria-describedby="drawing-desc">
      <img loading="lazy" src="/assets/intersection.svg?v=strip" width="500" height="356" alt="{DRAWING_ALT[en]}">
      <canvas aria-hidden="true"></canvas>
      <svg aria-hidden="true" viewBox="0 0 500 356" fill="none">{EMBLEM}</svg>
    </button>
    <span id="drawing-desc" hidden>{DRAWING_ALT[en]} {hint}</span></header>
    <script>{MODEL.read_text(encoding="utf8")}</script>'''
def home():
    verse=text('爱子是那不能看见之神的像，是首生的，在一切被造的以先。','He is the image of the invisible God, the firstborn of all creation.')
    reference=text('——歌罗西书 1:15（和合本）','— Colossians 1:15')
    theology=text('神学寻求认识上帝。','Theology seeks to know God.')
    christ=text('耶稣基督将祂显明。','Jesus Christ makes Him known.')
    return f'''{intro()}
    <div class="preface">
      <figure>
        <blockquote><p>{verse}</p></blockquote>
        <figcaption>{reference}</figcaption>
      </figure>
      <div class="prose">
        <p>{theology}</p>
        <p>{christ}</p>
      </div>
    </div>'''
def card(row,expanded=False):
    name=row['title']
    number=row['number']
    cn=f'第{["零","一","二","三","四","五","六","七","八","九","十"][number] if number<=10 else number}讲'
    tag=zh_en(cn,f'Lecture {number}')
    sub=zh_en(*row['excerpt' if expanded else 'series'])
    detail=f'<p class="preview-copy">{zh_en(*row["description"])}</p>' if expanded else ''
    if not expanded: detail+=f'<p class="excerpt">{zh_en(*row["excerpt"])}</p>'
    return f'''<a class="lecture-card" {link(row['route'])}>
    <span class="thumb"><img src="{row['poster']}" width="1440" height="810" alt=""><span class="duration">{row['length']}</span></span>
    <div><div class="meta">{tag}<i aria-hidden="true"></i>{sub}</div><h3>{zh_en(*name)}</h3>
    <p class="preview-copy">{zh_en(*row["lead"])}</p>{detail}</div>{arrow}</a>'''
def latest():
    return f'''<section><header class="headline"><h2>{zh_en('系列讲座','Lectures')}</h2>
    <a class="direction" {link('/lectures/')}>{zh_en('讲座目录','All lectures')}{arrow}</a></header>
    {card(LECTURES[-1])}</section>'''
def collection():
    groups=defaultdict(list)
    for row in LECTURES:groups[tuple(row['series'])].append(row)
    sections=''
    for group,rows in groups.items():
        entries=''.join('<li>'+card(r,True)+'</li>' for r in sorted(rows,key=lambda r:r['number']))
        sections+=f'<section class="shelf"><h2>{escape(group[en])}</h2><ol class="catalog" aria-label="{escape(group[en])}">{entries}</ol></section>'
    return f'''<header class="hero-title"><h1>{text("系列讲座","Lectures")}</h1><p style="font-size:0.9375rem;color:#6b7075">{text("讲座采用英语，主要是因为 Codex 说中文时口音太重。","Lectures are in English primarily because Codex speaks Chinese with a rather strong accent.")}</p></header>{sections}'''
def note_title(parts):
    return '<wbr>'.join(escape(part) for part in parts)
def reading():
    title=navlinks['/notes/'][en]
    entries=''.join(
        f'<li><a class="note-link" {link(route)}><h2>{note_title(entry["title"][en])}</h2>{arrow}</a></li>'
        for route,entry in NOTES.items())
    return f'''<header class="hero-title"><h1>{title}</h1></header>
    <ul class="catalog" aria-label="{title}">{entries}</ul>'''
def note(route,entry):
    parts=entry['title'][en]
    content=f'''<article class="reading"><header class="hero-title"><h1>{note_title(parts)}</h1></header>
    <div class="prose">{entry['body'][en]}</div></article>'''
    return page(route,content,''.join(parts))
def about():
    content=text('''<p>看见神学是一份公开的中英双语笔记，记录阅读神学著作时遇到的问题，以及科学思维能为这些问题带来的启发。</p>
    <h2>从一个可以尝试的问题开始</h2>
    <p>假如神昨天已经知道你的选择，今天你还能改选吗？在互动实验里，你可以让旅人走向山顶或海边，再改变一个条件，看看哪些结论仍然成立。</p>
    <p>在系列讲座和读书笔记中，同样的方法也可以用来读一段文字。先分清作者在问什么，再检查论证的前提，最后看看证据支持哪些判断。</p>''',
    '''<p>Seeing Theology is a public notebook in Chinese and English. It explores questions that arise when reading theology and considers how scientific thinking can illuminate them.</p><h2>Start with a question you can test</h2><p>If God knew yesterday what you would choose, could you choose otherwise today? In the interactive experiment, guide a traveler to the summit or the shore. Then change one condition and see which conclusions still follow.</p><p>The lectures and reading notes bring a similar approach to a text. Identify the author’s question, examine the premises, and ask which conclusions the evidence supports.</p>''')
    return f'''<article class="reading"><header class="hero-title"><h1>{text('关于看见神学','About Seeing Theology')}</h1><p>{SLOGAN[en]}</p></header><div class="reading-body"><div class="prose">{content}</div>
    <aside class="margin"><b>{text('从这里开始','Start here')}</b>{inline('/experiment/',('预知与自由意志','Foreknowledge and Free Will'))}{inline('/lectures/',navlinks['/lectures/'])}{inline('/notes/',navlinks['/notes/'])}</aside></div></article>'''
def page(route,content,title=None):
    if title is None: title=navlinks[route][en]
    extra_head=''
    if route=='/':
        # Keep bookmarks that pointed into the experiment before it had its own URL.
        extra_head=f'''<link rel="stylesheet" href="/assets/home.css">
<script>if (['#experiment','#viae','#readout'].includes(location.hash)) location.replace('{local("/experiment/")}' + location.search + location.hash)</script>'''
    elif route=='/notes/' or route in NOTES:
        extra_head='<link rel="stylesheet" href="/assets/notes.css">'
    return f'''<!doctype html>
<html lang="{text('zh-CN','en')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{escape(title)} · Seeing Theology</title>
<meta name="description" content="{SLOGAN[en]}">
<meta name="theme-color" content="#102f3c">
<link rel="canonical" href="{HOST}{local(route)}">
<link rel="alternate" hreflang="zh-CN" href="{HOST}{route}"><link rel="alternate" hreflang="en" href="{HOST}/en{route}">
<link rel="alternate" hreflang="x-default" href="{HOST}{route}">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48 64x64"><link rel="icon" type="image/svg+xml" href="/assets/tablet.svg" sizes="any"><link rel="stylesheet" href="/assets/site.css">{extra_head}</head>
<body>{header(route)}<main class="wrap">{content}</main>{footer()}</body></html>'''
def write(route,s):
    dest=DIST/local(route).strip('/')
    dest.mkdir(exist_ok=True,parents=True)
    assert '@@' not in s
    def embed_css(m):
        css=(DIST/'assets'/m[1]).read_text(encoding='utf8')
        return '<style>\n'+css+'\n</style>'
    s=re.sub(r'<link rel="stylesheet" href="/assets/([a-z]+\.css)">',embed_css,s)
    (dest/'index.html').write_text(s,encoding='utf-8',newline='\r\n')
for en in [0,1]:
    for route,fn in [('/',home),('/lectures/',collection),('/notes/',reading),('/about/',about)]:
        write(route,page(route,fn()))
    for route,entry in NOTES.items():
        write(route,note(route,entry))
    for name,route in [('experiment','/experiment/'),('lecture',CURRENT['route'])]:
        original=(HERE/f'{name}.{EDITION[en]}.html').read_text(encoding='utf8')
        content=original.replace('@@NAV@@',header(route)).replace('@@FOOT@@',footer())
        content=content.replace('@@LATEST@@',latest())
        content=content.replace('@@LEAD@@',zh_en(*CURRENT['lead'])).replace('@@CATLINK@@',link('/lectures/'))
        content=content.replace("const share=$('#share')", """if(location.hash==='#read'){
  document.getElementById('read').open=true
}
const share=$('#share')""")
        write(route,content)
