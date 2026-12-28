"""Rebuilds the list of prints in README.md and index.html from prints/*/print.json.

Usage: python tools/build_index.py
"""
import datetime, html, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parent.parent
REPO='https://github.com/avishayil/3d-prints'
prints=[]
for f in ROOT.glob('prints/*/print.json'):
    if f.parent.name.startswith('_'): continue
    p=json.loads(f.read_text(encoding='utf-8')); p['dir']=f'prints/{f.parent.name}'
    if not (f.parent/p['cover']).exists(): raise SystemExit(f"{p['dir']}: cover picture {p['cover']} is missing")
    p['page']=(f.parent/'index.html').exists()
    d=datetime.date.fromisoformat(p['date']); p['when']=f'{d:%B} {d.year}'
    prints.append(p)
prints.sort(key=lambda p:p['date'],reverse=True)
def fill(name,text):
    f=ROOT/name; s=f.read_text(encoding='utf-8')
    s,n=re.subn(r'(<!-- prints:start -->\n).*?(<!-- prints:end -->)',lambda m:m[1]+text+m[2],s,flags=re.S)
    if n!=1: raise SystemExit(f'{name}: the prints:start and prints:end markers are missing')
    f.write_text(s,encoding='utf-8')
md='| | Print | Date | Material | Status |\n|---|---|---|---|---|\n'
cards=''
for p in prints:
    cell=lambda k:str(p.get(k,'')).replace('|','\\|')
    md+=f'| <a href="{p["dir"]}"><img src="{p["dir"]}/{p["cover"]}" width="200" alt=""></a> | **[{cell("title")}]({p["dir"]})**<br>{cell("summary")} | {p["when"]} | {cell("material")}, {cell("weight")} | {cell("status")} |\n'
    e=lambda k:html.escape(str(p.get(k,'')))
    href=p['dir']+'/' if p['page'] else f'{REPO}/tree/main/{p["dir"]}'
    cards+=f'''<li><a href="{href}"><img src="{p["dir"]}/{e("cover")}" width="1200" height="900" alt="{e("cover_alt")}"><h2>{e("title")}</h2></a>
<p>{e("summary")}</p>
<p class="meta">{e("status")} · {p["when"]} · {e("material")} · {e("weight")}</p></li>
'''
fill('README.md',md); fill('index.html',cards)
print(len(prints),'prints listed')
