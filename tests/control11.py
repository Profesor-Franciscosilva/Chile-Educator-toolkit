"""Control estructural de planificación. Python 3.10 o superior."""
from pathlib import Path
from copy import deepcopy
import json,re,sys
base=Path(__file__).resolve().parents[1]
s=base/'.agents/skills'
def read(p):return json.loads(p.read_text(encoding='utf8'))
codes={f['id'] for f in read(s/'science-didactics/references/fichas.json')}
keys='oa alcance previo habilidad nuevo individual recupera siguiente ajuste aporte'.split()
def check(units):
 errors=[]
 if not isinstance(units,list) or not units:return ['Falta lista de unidades']
 for n,u in enumerate(units,1):
  rows=u.get('clases',[])
  if not rows or not u.get('meta'):errors.append(f'U{n} meta o clases ausentes')
  for j,c in enumerate(rows):
   def flag(k):errors.append(f'U{n}.{j+1} {k}')
   def val(k):return str(c.get(k) or '').strip().lower()
   for i,k in enumerate(keys,1):
    if val(k) in ('','pendiente','por definir','repaso','n/a','-'):flag(f'C{i} {k}')
   if c.get('oa') not in codes:flag('C1 catálogo')
   reason=u.get('razon','').strip().lower()
   if not reason or re.search('una clase por (cada )?oa|un oa por clase',reason):flag('R1')
   if val('cobertura') not in ['parcial','integración'] or val('cobertura')=='integración' and not val('respaldo'):flag('R2')
   if any(val('nuevo')==x.get('nuevo','').lower().strip() or (val('decision')==x.get('decision','').lower().strip() and val('dato')==x.get('dato','').lower().strip()) for x in rows[:j]):flag('R3')
   if 'bloom' in reason and not u.get('dependencia'):flag('R4')
   if not c.get('tareas') or any(not t.get('aporta') or not t.get('accion') for t in c['tareas']):flag('R5')
   tr=c.get('tramos',{});m=c.get('minutos',0)
   if not m or not all(type(x)==int and x>0 for x in tr.values()) or sum(tr.values())!=m or not {'revision','individual','transicion'}<=tr.keys() or m<=45 and c.get('producciones')!=1 and not val('justificacionTiempo'):flag('R6')
   if not val('habilidad') or not val('objetivo').startswith(val('habilidad')+' ') or (re.search(r'\b(?:y|e|o)\s+\w+(?:ar|er|ir)\b|,\s*\w+(?:ar|er|ir)\b',val('objetivo')) and not (val('justificacion') and val('dobleEvidencia'))):flag('R7')
   if not val('uso') or not val('producto') or j and (c.get('recupera')!=rows[j-1].get('producto') or c.get('recupera')!=rows[j-1].get('siguiente')):flag('R8')
   if any(not val(k) for k in ['decision','dato','revision']) or val('decision') in ('copiar','escuchar','leer'):flag('Participación')
 return errors
if __name__=='__main__':
 if len(sys.argv)>1:
  err=check(read(Path(sys.argv[1])))
  print('\n'.join(err) or 'Sin alertas estructurales. Revisar el contenido.')
  sys.exit(int(bool(err)))
 a=read(base/'tests/secuencias11.json')
 assert not check(a),check(a)
 assert len(codes)==62 and len(list(s.glob('*/SKILL.md')))==15
 assert len([p for p in s.glob('*/SKILL.md') if 'continuidad.md' in p.read_text()])==9
 for i,k in enumerate(keys,1):
  b=deepcopy(a);del b[0]['clases'][1][k]
  assert any(f'C{i} ' in e for e in check(b)),k
 for key,v,expected in [('razon','Una clase por OA','R1'),('cobertura','total','R2'),('nuevo',a[0]['clases'][0]['nuevo'],'R3'),('razon','Escalera de Bloom','R4'),('tareas',[dict(accion='Decorar')],'R5'),('tramos',dict(inicio=15,desafio=19,transicion=3,individual=10,revision=8),'R6'),('producciones',3,'R6'),('objetivo','Describir y comparar los cambios','R7'),('recupera','Otro afiche','R8'),('decision','copiar','Participación'),('dato','','Participación'),('revision','','Participación')]:
  b=deepcopy(a);(b[0] if key=='razon' else b[0]['clases'][1])[key]=v
  assert any(expected in e for e in check(b)),expected
 print('15 módulos, 9 integrados, 62 OA. 8 sesiones de 4 niveles aceptadas. 10 omisiones y 12 defectos detectados.')
 modules={p.parent.name:p.read_text(encoding='utf8') for p in s.glob('*/SKILL.md')}
 for name,words in {'chile-curriculum':['OA'],'science-didactics':['dificultad','dato'],'learning-science':['Bloom'],'marist-cornell':['Cornell'],'dua-pie':['barrera'],'assessment-design':['evidencia'],'epa-planning':['servicio'],'chile-educator':['metodología','experimento','proyecto','clase']}.items():
  for w in words:assert w.lower() in modules[name].lower(),(name,w)
 guide=(s/'epa-planning/references/continuidad.md').read_text(encoding='utf8')
 assert len(re.findall(r'^\d+\. ¿',guide,re.M))==10
 assert re.findall(r'^- (R\d)\.',guide,re.M)==['R'+str(i) for i in range(1,9)]
 demo=(base/'references/Clase-6.md').read_text(encoding='utf8')
 for section,c in zip(re.split(r'^## \d · ',demo,flags=re.M)[1:],a[0]['clases'],strict=True):
  assert sum(map(int,re.findall(r'^- (\d+) min',section,re.M)))==c['minutos']
  assert '**'+c['habilidad']+'**' in section
 print('Arquitectura documental, 10 preguntas, 8 alertas y tiempos del ejemplo comprobados.')
