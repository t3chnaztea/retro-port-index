"""Generate the Retro Port Index. Requires Python 3.10+."""
import json
import re
from collections import Counter
from html import escape as h
from pathlib import Path
from urllib.parse import quote_plus, urlsplit, parse_qs

ROOT = Path(__file__).resolve().parent
BASE = 'https://t3chnaztea.github.io/retro-port-index/'
REPO = 'https://github.com/t3chnaztea/retro-port-index'
THREAD = 'https://www.reddit.com/r/PSP/comments/1x1qrgu/megathread_the_ultimate_collection_of_psp_ports/'
TIERS = {1:'Install the port', 2:'Add game files', 3:'Convert or patch files', 4:'Build from source', 5:'Archived releases'}
BADGES = {'Setup':'Setup notes','Console':'Console report','Emulator':'Emulator report'}
MODELS = {'yes':'Yes','no':'No','unknown':'Unknown','experimental':'Experimental'}
SHOTS = {
    ('GameCube','Mario Kart Arcade GP 2'): ('gp2','GameCube · DOL-001','mario-kart-gp2-gamecube/releases/tag/v1.0.0'),
    ('Saturn','Night Trap'): ('trap','Beetle Saturn','night-trap-saturn/blob/main/docs/media/gameplay.mp4'),
    ('Saturn','Snatcher'): ('snatcher','Beetle Saturn','snatcher-saturn/blob/main/media/gameplay.mp4')
}
systems, ports, survey = [json.loads((ROOT/f'{k}.json').read_text()) for k in ('systems','ports','survey')]
variants = Counter((p["target"],p["game"]) for p in ports)
counts = Counter(p['target'] for p in ports)
total = len(ports)
paths = []
groups = ['Consoles','Handhelds','Computers']


def link(url, text):
    return f'<a href="{h(url)}">{h(text)}</a>'


def slug(t):
    return systems[t]['slug']


def author(p):
    u = urlsplit(p['source'])
    if p.get('author'):
        return p['author']
    if u.netloc == 'github.com':
        return u.path.split('/')[1]
    if u.netloc == 'portmaster.games':
        return 'PortMaster'
    return u.netloc.removeprefix('www.').removesuffix('.itch.io')


def anchor(p):
    name = p['game'] + ('-'+author(p) if variants[p['target'],p['game']]>1 else '')
    return re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'-'+slug(p['target'])


assert counts.keys() == systems.keys()
assert len(set(map(slug, systems))) == len(systems)
assert len(set(map(anchor, ports))) == total
for p in ports:
    assert all(p[k] for k in ('origin','game','requirements','notes','next_test'))
    assert p['tier'] in TIERS and p['evidence'] in BADGES
    for key in ('source','patcher','discussion'):
        if key in p:
            u = urlsplit(p[key])
            assert u.scheme == 'https' and u.hostname and not u.username, p


def page(file, title, desc, body, photo='gp2.png'):
    path = '' if file == 'index.html' else file
    paths.append(path)
    url = BASE + path
    (ROOT/file).write_text(f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title><meta name="description" content="{h(desc)}">
<link rel="canonical" href="{url}"><meta property="og:type" content="website">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}images/{photo}">
<link rel="stylesheet" href="style.css?v=4">
</head><body>
<header><nav>{link('index.html','Retro Port Index')}{link('all.html','Port table')}{link('coverage.html','Coverage')}{link(REPO,'GitHub ↗')}</nav>
{body}
<div class="end">{link('index.html','Systems')} {link('evidence.html','Test reports')} {link('credits.html','Image credits')} {link(REPO+'/issues/new','Suggest a port ↗')} {link('ports.json','JSON')}<br>Updated December 17, 2026</div>
</main></body></html>
""")


def shot(t, name):
    img, device, _ = SHOTS[t,name]
    return f'<a class="shot" href="images/{img}.png"><img loading="lazy" src="images/{img}.png" alt="{h(name)} gameplay"><span>{h(name)} · {device}</span></a>'


def tile(t):
    s = systems[t]
    n = counts[t]
    return f"""<a class="tile" href="{slug(t)}.html"><img loading="lazy" alt="" src="images/{s['image']}">
<strong>{h(s['title'])}</strong><small>{n} port{'s' if n!=1 else ''}</small></a>"""


def card(p):
    t, name, source = p['target'], p['game'], p['source']
    links = [link(source,author(p)+' ↗')]
    if 'patcher' in p:
        links.append(link(p['patcher'],'Patcher ↗'))
    if 'discussion' in p:
        links.append(link(p['discussion'],'Reddit discussion ↗'))
    if urlsplit(source).hostname=='portmaster.games':
        pkg = parse_qs(urlsplit(source).query)['name'][0]
        links.append(link('https://github.com/PortsMaster/PortMaster-New/tree/main/ports/'+pkg,'Package ↗'))
    key = anchor(p)
    url = '#'+key
    model = ' · PSP-1000 '+MODELS[p['model']] if t=='PSP' else ''
    img = shot(t,name) if (t,name) in SHOTS else ''
    return f"""<article id="{key}" data-kind="{p['evidence']}" data-system="{h(t)}" data-ready="{int(bool(p.get('ready')))}">
<small>{h(p['origin'])} → {h(t)}</small><h2>{link(url,name)}</h2>
<b>{TIERS[p['tier']]}{model}</b>{img}
<h3>What you need</h3><p>{h(p['requirements'])}</p>
<h3>{BADGES[p['evidence']]}</h3><p>{h(p['notes'])}</p>
<details><summary>Next test</summary><p>{h(p['next_test'])}</p></details>
<footer>{' '.join(links)} {link("#tier-"+str(p["tier"]),"↑ List") if counts[t]>10 else ""}</footer></article>"""


def port_table():
    headers = ['Game','System','Setup','Project','Evidence']
    head = ''.join(f'<th scope="col">{name}</th>' for name in headers)
    rows = []
    for p in ports:
        t = p['target']
        key = anchor(p)
        device = slug(t)+'.html'
        cells = [link(device+'#'+key,p['game']), link(device,systems[t]['title']),
                 TIERS[p['tier']], link(p['source'],author(p)), BADGES[p['evidence']]]
        search = h(' '.join([p['requirements'],p['notes'],p['source']]))
        rows.append(f'<tr id="{key}" data-kind="{p["evidence"]}" data-system="{h(t)}" '
                    f'data-ready="{int(bool(p.get("ready")))}" data-search="{search}">'
                    + ''.join(f'<td>{c}</td>' for c in cells)+'</tr>')
    return (f'<div class="scroll" tabindex="0" role="region" aria-label="All ports">'
            f'<table class="catalog"><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


def listing(t, rows):
    psp = t == 'PSP'
    out = ''
    if psp:
        out = f'<p>PSP-1000 support is based on {link(THREAD,"the r/PSP megathread")} and project notes. These are reported compatibility claims. Experimental builds still need hardware tests.</p>'
    if len(rows)>10:
        out += '<div class="links">'+''.join(link('#tier-'+str(n),label) for n,label in TIERS.items() if any(p['tier']==n for p in rows))+'</div>'
    for tier, label in TIERS.items():
        subset = [p for p in rows if p['tier']==tier]
        if not subset:
            continue
        heads = ['Game','Project','PSP-1000' if psp else 'Evidence']
        out += f'<h2 id="tier-{tier}">{label} <small>{len(subset)}</small></h2><table><thead><tr>'+''.join(f'<th>{k}</th>' for k in heads)+'</tr></thead><tbody>'
        for p in subset:
            status = MODELS[p['model']] if psp else BADGES[p['evidence']]
            out += f"""<tr><td>{link('#'+anchor(p),p['game'])}</td><td>{link(p['source'],author(p))}</td><td>{status}</td></tr>"""
        out += '</tbody></table>'
    return out + '<script defer src="filter.js?v=4"></script>'


jumps = ''.join(link('#'+g.lower(),g) for g in groups)
tiles = ''
for g in groups:
    names = sorted((t for t in systems if systems[t]['group']==g),key=lambda t:systems[t]['title'].lower())
    tiles += f'<h2 id="{g.lower()}">{g} <small>{len(names)}</small></h2><div class="tiles">'+''.join(map(tile,names))+'</div>'
gallery = ''.join(shot(*k) for k in SHOTS)
desc = f'Browse {total} fan ports, source ports and homebrew projects by system. Find game files, installation notes and hardware reports.'
page('index.html','Retro Port Index | Console, handheld and PC game ports',desc,f"""
<h1>Browse by system</h1><div class="links">{jumps}{link('#screenshots','Screenshots')}{link('all.html',f'Table view · {total} ports')}</div>
</header><main>{tiles}<h2 id="screenshots">Gameplay screenshots</h2><div class="cards">{gallery}</div>
<script src="filter.js?v=4"></script>""")
page('all.html','All retro game ports | Retro Port Index',desc,f"""
<h1>All {total} ports</h1><div class="links">{link('index.html','← Browse by system')}</div></header>
<main><p hidden id="result"></p>
{port_table()}<script src="filter.js?v=4"></script>""")
for t,s in systems.items():
    rows = [p for p in ports if p['target']==t]
    title = s['title']
    summary = f'Installation notes and project links for {title} games including '+', '.join(p['game'] for p in rows[:3])+'.'
    page(slug(t)+'.html',title+' game ports | Retro Port Index',summary,f"""
<div class="intro"><img src="images/{s['image']}" alt=""><div>{link('index.html#'+s['group'].lower(),'← '+s['group'])}
<h1>{h(title)} ports</h1></div></div></header><main>{listing(t,rows)}
<h2>Game details</h2><div class="cards">{''.join(card(p) for p in rows)}</div>""",s['image'])
page('evidence.html','Hardware tests and evidence scores | Retro Port Index',
     'How to read hardware reports for specific builds, consoles and emulators.', (ROOT/'evidence.inc').read_text())
coverage = f"""<h1>System coverage</h1></header><main class="guide"><p>I searched for ports on {len(survey)} systems from the lists of
{link('https://en.wikipedia.org/wiki/List_of_home_video_game_consoles','home consoles')} and
{link('https://en.wikipedia.org/wiki/List_of_handheld_game_consoles','handhelds')} on December 17, 2026.
The index also covers systems outside those lists. A missing entry means I still need a project link. Xbox UWP support varies by model.</p>"""
for group in ('Home','Handheld'):
    coverage += f'<h2>{group} systems</h2><table><tr><th>System</th><th>Ports</th></tr>'
    for name,(kind,k) in sorted(survey.items()):
        if kind.startswith('Handheld') != (group=='Handheld'):
            continue
        action = link(k+'.html','View ports') if k else link(REPO+'/issues/new?title='+quote_plus(name+' port'),'Suggest a port ↗')
        coverage += f'<tr><td>{h(name)}</td><td>{action}</td></tr>'
    coverage += '</table>'
page('coverage.html','Console and handheld coverage | Retro Port Index','Systems surveyed and missing ports.',coverage)
credits = '<h1>Image credits</h1></header><main class="guide"><h2>Gameplay</h2><p>Frames from my gameplay recordings. Game artwork belongs to its respective owners.</p>'
for (t,name),(img,device,url) in SHOTS.items():
    credits += '<p>'+link('https://github.com/t3chnaztea/'+url,name+' · '+device)+'</p>'
credits += '<h2>Hardware</h2><p>Images from Wikimedia Commons. Metadata removed. Each image retains its listed license. The PortMaster photo shows an example handheld.</p>'
for t,s in systems.items():
    lic = link(s['license_url'],s['license']) if s['license_url'] else h(s['license'])
    credits += f"""<p>{link(s['credit'],s['title'])} · {h(s['artist'])} · {lic}</p>"""
page('credits.html','Image credits | Retro Port Index','Sources and licenses for system photos and gameplay frames.',credits)
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
    ''.join(f'<url><loc>{BASE}{p}</loc></url>\n' for p in paths)+'</urlset>\n')
