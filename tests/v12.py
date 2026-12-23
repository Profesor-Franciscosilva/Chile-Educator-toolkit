from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,sys
b=Path(__file__).resolve().parents[1]
d=b/'.agents/skills/science-didactics/references'
rt=json.loads((d/'rutas12.json').read_text())
assert len(rt)==len({v['evidencia'] for v in rt.values()})==len({v['reto'] for v in rt.values()})==62
assert len(list((b/'.agents/skills').glob('*/SKILL.md')))==15
if len(sys.argv)>1:
 txt=Path(sys.argv[1]).read_text()
 for name in ('seleccion12.md','rutas12.json'):assert (d/name).read_text() in txt
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 p=browser.new_page(offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto((b/'Cuaderno-Ciencias-0.12.0.html').as_uri())
 assert p.evaluate('rutas')==rt
 assert p.locator('#otra option').count()==17
 result=p.evaluate("""()=>{
 let count=0
 for(const o of data){
 let seen=new Set()
 for(let i=0;i<4;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++){
 let a=plan(o,i,j,k),s=JSON.stringify(a),x=rutas[o.id]
 if(a.some(z=>!z[1])||s.includes('undefined')||a[0][1]!==x.evidencia||a[2][1].split(' · ')[0]===a[7][1].split('. ')[0]||!s.includes(x.papel)||!s.includes(x.cambio)||i===1&&!s.includes('45 min')||j===1&&!s.includes('Modela un primer')||k===1&&!s.includes('Pizarra y cuaderno')||x.practica&&!s.includes('no acredita'))throw Error(o.id+' '+[i,j,k])
 seen.add(s);count++
 }
 if(seen.size!==36)throw Error(o.id)
 }
 return count
 }""")
 assert result==2232
 p.evaluate("document.querySelector('#otra').closest('details').open=true")
 for i in range(17):
  p.select_option('#otra',index=i)
  assert p.inner_text('#comparar').strip()
 for code in ['CN05 OA 10','CN06 OA 05','CN07 OA 13','CN08 OA 10']:
  p.fill('#query',code)
  for ctrl,i in [('time',1),('ayuda',1),('medios',1)]:p.select_option('#'+ctrl,index=i)
  prompt=p.input_value('#prompt')
  assert all(w in prompt for w in [code,rt[code]['evidencia'],'Pizarra y cuaderno','45 minutos','Necesita un ejemplo'])
 p.select_option('#task',label='Libro digital')
 assert 'Propuesta revisable' not in p.input_value('#prompt')
 assert not errors,errors
 print(result,'variantes estructurales, 17 alternativas, 4 solicitudes y registro breve OK')
 browser.close()
