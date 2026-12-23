import json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
mod=root/'.agents/skills/chile-curriculum'
rows=json.loads((mod/'references/catalogo.json').read_text(encoding='utf8'))
keys={(r['nivel'],r['tipo'],r['id']) for r in rows}
assert len(keys)==len(rows)==131
for n,oa,h in [(5,14,8),(6,18,7),(7,15,13),(8,15,13)]:
 for t,ids in [('OA',map(str,range(1,oa+1))),('H','abcdefghijklm'[:h]),('A','123456' if n<7 else 'ABCDEFGH')]:
  assert {i for a,b,i in keys if a==n and b==t}==set(ids)
for r in rows:
 assert len(r['texto'])>30 and r['pdf']==r['pagina']+2
 assert not re.search(r'Bases Curriculares|\d{3}$|\. Comunicar$|úvariación|C uer',r['texto'])
paths=list(root.glob('.agents/skills/*/SKILL.md'))
assert len(paths)==15
for p in paths:
 s=p.read_text(encoding='utf8').split('---')[1]
 assert 'name: '+p.parent.name+'\n' in s and 'description: ' in s
print('131 registros y 15 cabeceras correctos')
if '--web' in sys.argv:
 from playwright.sync_api import sync_playwright
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
  page=b.new_page(offline=True)
  page.goto((mod/'Explorador.html').as_uri())
  assert page.evaluate('data')==rows
  assert page.locator('article').count()==62
  for n,q,k in [(5,'circuito eléctrico simple',9),(6,'fotosintesis',1),(7,'gases ideales',13),(8,'OA 02',2)]:
   page.select_option('#n',str(n));page.fill('#q',q)
   assert page.locator('h2').all_text_contents()==[f'{n}° básico · OA {k}']
  page.fill('#q','OA 99');assert not page.locator('article').count()
  page.fill('#q','');page.select_option('#n','')
  for t,k in [('A',28),('H',41),('',131)]:
   page.select_option('#t',t);assert page.locator('article').count()==k
  page.set_viewport_size(dict(width=360,height=750))
  assert page.evaluate('document.documentElement.scrollWidth<=360')
  b.close()
 print('Chromium sin red OK')
