from pathlib import Path
import json,os,sys
from playwright.sync_api import sync_playwright
b=Path(__file__).resolve().parents[1]
s=b/'.agents/skills'
r=s/'science-didactics/references'
data=json.loads((r/'fichas.json').read_text())
sources=json.loads((r/'fuentes.json').read_text())
cat=json.loads((s/'chile-curriculum/references/catalogo.json').read_text())
assert len(data)==len(list(r.glob('CN*-OA*.md')))==len({o['id'] for o in data})==62
for o in data:
 assert all(o.values()) and all(sources[k][1].startswith('https://') for k in o['refs'])
 assert o['oa']==next(a['texto'] for a in cat if a['tipo']=='OA' and a['nivel']==o['g'] and int(a['id'])==o['n'])
 f=(r/(o['id'].replace(' OA ','-OA')+'.md')).read_text()
 if len(sys.argv)>1:assert f.split('### Enlaces')[0] in Path(sys.argv[1]).read_text()
assert len({o['support'] for o in data})==len({o['transfer'] for o in data})==62
assert len({k for o in data for k in o['codes']})==10
guide=(r/'fundamentos.md').read_text()
for o in data:
 for k in o['codes']:
  assert '### '+k+' ·' in guide and sources[k+'10'][1] in guide
assert guide in Path(sys.argv[1]).read_text() if len(sys.argv)>1 else True
print('62 fichas y 10 fundamentos verificados')
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 p=browser.new_page(offline=True)
 err=[]
 p.on('pageerror',lambda e:err.append(str(e)))
 p.goto((b/'Cuaderno-Ciencias-0.12.0.html').as_uri())
 assert p.evaluate('data')==data
 for grade,n in zip('5678',[14,18,15,15]):
  p.select_option('#grade',grade)
  assert p.locator('nav button').count()==n
 p.select_option('#grade','')
 for w in [1280,360]:
  p.set_viewport_size(dict(width=w,height=800))
  for i,o in enumerate(data):
   p.evaluate('i=>document.querySelectorAll("nav button")[i].click()',i)
   assert p.inner_text('h2')==o['title'] and o['id'] in p.input_value('#prompt')
   assert o['transfer'] in p.inner_text('article') and o['support'] in p.inner_text('article')
   p.evaluate("document.querySelectorAll('details').forEach(x=>x.open=true)")
   assert o['authors'] in p.inner_text('article')
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 for q,n in [('CN07 OA 14',1),('OA 05',4),('OA 99',0),('osmosis',1)]:
  p.fill('#query',q)
  assert p.locator('nav button').count()==n,(q,p.locator('nav button').count())
 for idx in range(8):
  p.select_option('#task',index=idx)
  assert 'CN08 OA 03' in p.input_value('#prompt')
 p.click('#copy')
 p.wait_for_function("document.querySelector('#status').textContent.length>0")
 print(p.inner_text('#status'))
 assert not err,err
 browser.close()
 print('OK Chromium sin red, 2 anchos, filtros y 8 solicitudes')
