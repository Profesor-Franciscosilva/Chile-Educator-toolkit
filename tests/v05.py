from pathlib import Path
import os,json,csv,re,yaml,zipfile
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
mod=base/'.agents/skills/chile-curriculum'
def rows(p):return list(csv.DictReader((base/'references'/p).read_text(encoding='utf-8-sig').splitlines()))
audit=rows('auditoria-140.csv')
old=set(re.findall(r'^\| ([a-z-]+) \|',(base/'references/revision-origen.md').read_text(),re.M))
names={r['ficha'] for r in audit}
assert len(names)==len(audit)==140 and len(old)==12 and not old&names
assert old|names=={r['nombre'] for r in rows('origen.csv') if r['tipo']=='ficha'}
z=zipfile.ZipFile(next((base/'upstream').glob('*.zip')))
for r in audit:
 assert r['origen'] in z.namelist()
 p=base/'.agents/skills'/r['modulo']
 assert (p/'SKILL.md').exists()
 if r['decision']!='Reservar': assert r['ficha'] in (p/'references/decisiones.md').read_text()
for p in base.glob('.agents/skills/*/SKILL.md'):
 assert yaml.safe_load(p.read_text().split('---')[1])['name']==p.parent.name
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 page=b.new_page(offline=True)
 page.goto((mod/'Explorador.html').as_uri())
 assert page.evaluate('ideas')==[{k:r[k] for k in list(r)[:5]} for r in audit]
 page.click('summary')
 for d,k in [('Adaptar',108),('Reservar',21),('Incorporar',11)]:
  page.select_option('#dec',d);assert page.locator('#cards>div').count()==k
 page.select_option('#mod','learning-science');page.fill('#idea','sesion')
 assert page.locator('#cards>div').count()==1
 for w in [360,1100]:
  page.set_viewport_size(dict(width=w,height=800))
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  if os.getenv('CAPTURE'):page.screenshot(path='/tmp/check%d.png'%w)
 page.fill('#idea','xyzzy');assert page.locator('#cards>div').count()==0
 b.close()
print('Auditoría, YAML y filtros v0.5 OK')
