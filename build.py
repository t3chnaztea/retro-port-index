"""Build the static Retro Port Index from ports.json with Python 3.10+."""
import json
import re
from collections import Counter
from html import escape as h
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
BASE = 'https://t3chnaztea.github.io/retro-port-index/'
REPO = 'https://github.com/t3chnaztea/retro-port-index'
CHECKED = '17 December 2026'
SYSTEMS = {
    'Saturn': ('saturn', 'Sega Saturn', 'Check disc editions, SAROO reports and CD-R tests for Sonic CD, Snatcher and Night Trap.'),
    'GameCube': ('gamecube', 'Nintendo GameCube', 'Find the Swiss settings for Mario Kart Arcade GP 2 or set up Cannon Fodder and Quake on a GameCube.'),
    'PSP': ('psp', 'PSP', 'Check the Dreamcast revision for Jet Grind Radio, the US ROM for Mario Kart 64 and the PSP models that can run Quake III.'),
    'PS Vita': ('vita', 'PS Vita', 'Check Android package versions, plugin requirements and file locations for GTA, Max Payne, Final Fantasy and more.'),
    'Nintendo 3DS': ('3ds', 'Nintendo 3DS', 'Find the right 3DS homebrew archive for Tyrian, Rick Dangerous, SuperTux and more.'),
    'Wii U': ('wii-u', 'Wii U', 'Sonic CD and Sonic Mania both use Data.rsdk. They look in different folders. Check the paths here.'),
    'Switch': ('switch', 'Nintendo Switch', 'Find the right game files for Perfect Dark, Duke Nukem 3D, Quake, Blood and Unreal on Switch.'),
    'Desktop': ('desktop', 'PC and Mac', 'Compare desktop ports of classic console and computer games. Check the project page for supported operating systems.'),
    'PortMaster (Linux handhelds)': ('portmaster', 'PortMaster', 'See which Linux handheld ports include playable data and which ones need files from your own copy.')
}
BADGES = {'Setup':'Setup notes only','Console':'Console report','Emulator':'Emulator report only'}
ports = json.loads((ROOT/'ports.json').read_text())
counts = Counter(r['target'] for r in ports)
total = len(ports)
games = len({r['game'] for r in ports})
assert set(counts) == set(SYSTEMS)
assert len({(r['game'], r['target'], r['source']) for r in ports}) == total
for r in ports:
    for url in (r['source'], r.get('patcher', BASE)):
        assert urlsplit(url).scheme == 'https' and urlsplit(url).netloc in (
            'github.com','portmaster.games','t3chnaztea.github.io')
    assert all(r[k] for k in ('game','origin','requirements','notes','next_test'))


def link(url, text):
    return f'<a href="{h(url)}">{h(text)}</a>'


def anchor(r):
    return re.sub('[^a-z0-9]+','-',r['game'].lower()).strip('-')+'-'+SYSTEMS[r['target']][0]


def card(r, system_page=False):
    name, target, source = r['game'], r['target'], r['source']
    slug, title, _ = SYSTEMS[target]
    evidence = r['evidence']
    key = anchor(r)
    url = '#'+key if system_page else f'{slug}.html#{key}'
    pm = urlsplit(source).netloc == 'portmaster.games'
    credit = 'PortMaster' if pm else urlsplit(source).path.split('/')[1]
    links = [link(source,credit+' ↗')]
    if pm:
        package = parse_qs(urlsplit(source).query)['name'][0]
        links.append(link('https://github.com/PortsMaster/PortMaster-New/tree/main/ports/'+package,'Package ↗'))
    if 'patcher' in r:
        links.append(link(r['patcher'],'Patcher ↗'))
    alias = {'Saturn':'sega saturn', 'GameCube':'nintendo gamecube gcn', 'PSP':'playstation portable',
             'PS Vita':'playstation vita', 'Desktop':'pc', 'Switch':'nintendo switch'}.get(target,'')
    return f"""<article id="{key}" data-kind="{evidence}" data-system="{h(target)}" data-ready="{'yes' if r.get('ready') else 'no'}" data-search="{h(alias+' '+source)}">
<small>{h(r['origin'])} → {h(target)}</small>
<h2>{link(url,name)}</h2><b>{BADGES[evidence]}</b>
<h3>What you need</h3><p>{h(r['requirements'])}</p>
<h3>What we know</h3><p>{h(r['notes'])}</p>
<details><summary>Next test</summary><p>{h(r['next_test'])}</p></details>
<footer>{' '.join(links)}</footer></article>"""


def page(file,title,description,body):
    url = BASE + ('' if file == 'index.html' else file)
    (ROOT/file).write_text(f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)}</title><meta name="description" content="{h(description)}">
<link rel="canonical" href="{url}"><meta property="og:type" content="website">
<meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(description)}">
<meta property="og:url" content="{url}"><link rel="stylesheet" href="style.css">
</head><body>
<header><nav><span>{link('index.html','Tech Nasty / Retro Port Index')}</span>{link('evidence.html','How I rate evidence')}{link(REPO,'GitHub ↗')}</nav>
{body}
<div class="end">Sources checked {CHECKED}. Reports apply to the builds and hardware named. {link(REPO+'/issues/new','Add a port or report a test')} · {link('ports.json','Download JSON')}</div>
</main></body></html>
""")


def systems():
    return '<div class="links">' + ''.join(link(slug+'.html',('PortMaster' if name.startswith('PortMaster') else name)+' · '+str(counts[name])) for name,(slug,_,_) in SYSTEMS.items()) + '</div>'


def cards(rows,system_page):
    return '\n'.join(card(r,system_page) for r in rows)


assert len(set(map(anchor,ports))) == total
options = ''.join(f'<option value="{h(k)}">{h(k)} ({v})</option>' for k,v in sorted(counts.items()))
description = f'Browse {total} retro game ports for {len(counts)} targets. Find the original files you need, setup instructions and real hardware reports for console and handheld ports.'
ready = sum(r.get('ready',False) for r in ports)
page('index.html','Retro Port Index | Retro game ports for consoles, handhelds and PC',description,f"""
<h1>Retro Port Index<span>.</span></h1>
<p><strong>{games} games · {total} ports</strong> &nbsp; Pick a system. Check your copy. See how far someone got on real hardware.</p>
{systems()}</header><main>
<form hidden>
<div class="filters">
<label>Game, file or loader<input type="search" name="q" placeholder="Try Sonic CD, SAROO or Swiss"></label>
<label>Play on<select name="on"><option value="">All {len(counts)} targets</option>{options}</select></label>
<label>Evidence<select name="proof"><option value="">All records</option><option value="Console">Console report</option><option value="Emulator">Emulator report only</option><option value="Setup">Setup notes only</option></select></label>
<label>Order<select name="sort"><option value="">Game A to Z</option><option value="system">System A to Z</option><option value="kind">Reports first</option></select></label>
</div>
<div class="tools row"><label><input type="checkbox" name="ready" value="1">Ready to run on PortMaster ({ready}, including demos)</label>
<button type="button" id="clear">Clear filters</button></div></form>
<aside class="row"><span id="count" aria-live="polite">{total} of {total} ports</span>{link(REPO+'/issues/new','Suggest a port ↗')}</aside>
<p id="empty" hidden>No matching port. Clear filters to see all ports.</p>
<section data-sort="">{cards(ports,False)}</section>
<script src="filter.js"></script>""")
for system,(slug,title,description) in SYSTEMS.items():
    rows = [r for r in ports if r['target']==system]
    page(slug+'.html',f'{title} game ports | Retro Port Index',description,f"""
<h1>{h(title)} ports<span>.</span></h1><p>{h(description)}</p>
<div class="links">{link('index.html','← All ports')}{link('evidence.html','Reading the reports')}</div>
</header><main><section>{cards(rows,True)}</section>{systems()}""")
page('evidence.html','Hardware tests and evidence scores | Retro Port Index',
     'How to tell a setup guide from a hardware test. Compare evidence for specific builds, consoles and emulators.',
     (ROOT/'evidence.inc').read_text())
paths = ['','evidence.html']+[v[0]+'.html' for v in SYSTEMS.values()]
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
    ''.join(f'<url><loc>{BASE}{p}</loc></url>\n' for p in paths)+'</urlset>\n')
