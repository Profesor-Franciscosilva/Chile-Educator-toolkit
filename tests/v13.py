from pathlib import Path
import json,sys,csv,copy
b=Path(__file__).resolve().parents[1]
s=b/'.agents/skills'
r=s/'educational-quality-review/references'
sys.path.insert(0,str(r.parent/'scripts'))
import auditar as a
assert len(a.bank)==62 and len({x['puente'] for x in a.bank.values()})==62
assert sorted(a.bank)==sorted(json.loads((s/'science-didactics/references/rutas12.json').read_text()))
assert all(v['rotulos'].count(' / ')==1 and v['criterio'] for v in a.bank.values())
mods=list(s.glob('*/SKILL.md'))
assert len(mods)==15 and sum('## Prioridad 0.13.0' in p.read_text() for p in mods)==8
if len(sys.argv)>1:
 txt=Path(sys.argv[1]).read_text()
 for p in [r/'puentes.json',r/'revision13.md',r/'contrastes13.md',*mods]:assert p.read_text() in txt
rows=list(csv.DictReader((b/'references/auditoria-158.csv').read_text(encoding='utf-8-sig').splitlines(),delimiter=';'))
assert len(rows)==158 and sum('ENLACE' in x['Señales'] for x in rows)==58 and sum('MISMA_EXPLICACION' in x['Señales'] for x in rows)==61
assert len({(x['Nivel'],x['Unidad']) for x in rows})==16
for grade,oa in [(5,10),(6,5),(7,13),(8,10)]:
 code=f'CN0{grade} OA {oa:02}'
 assert code in (r/'contrastes13.md').read_text()
 l=dict(oa=code,mins=45,act='Investiga',obj='Comparar datos',ev='Justifica',guide='Explicación inicial',help='Revisa el control',dua='Rótulos',out='Modelo',prev='Revisa el caso',materials='Lápiz')
 def audit(last):
  data={'courses':[{'students':['PRIVADO'],'level':grade,'units':[{'lessons':[l,{**l,**last,'actual':'PRIVADO'}]}]}]}
  out=list(a.audit(data))[-1]
  assert 'PRIVADO' not in str(out)
  return out[6]
 bad=audit(dict(prev='Consulta el registro anterior',obj='Describir y comparar',ev=''))
 assert all(flag in bad for flag in ('VERBOS','FALTA_ev','ENLACE','MISMA_EXPLICACION'))
 improved=audit(dict(prev=a.bank[code]['puente'],guide=a.bank[code]['criterio']))
 assert not any(flag in improved for flag in ('VERBOS','FALTA_ev','ENLACE','MISMA_EXPLICACION'))
print('OK 62 puentes, 16 unidades, 158 filas, 8 módulos, 4 controles negativos y 4 contrapartes, exclusión de datos personales de prueba')
