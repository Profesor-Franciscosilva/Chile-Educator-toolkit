"""Revisión local de secuencias del Cuaderno 13/14. No exporta nombres ni texto del usuario."""
from pathlib import Path
from collections import Counter
import csv,json,re,sys
root=Path(__file__).resolve().parents[2]
bank=json.loads((root/'educational-quality-review/references/puentes.json').read_text(encoding='utf8'))
codes=set(bank)
def norm(x): return ' '.join(str(x or '').lower().split())
def audit(data):
 courses=data if isinstance(data,list) else data['courses']
 for idx,c in enumerate(courses,1):
  lessons=[l for u in c['units'] for l in u['lessons']]
  count={k:Counter(norm(l.get(k)) for l in lessons) for k in ['dua','materials','prev','act','obj']}
  for j,u in enumerate(c['units'],1):
   ls=u['lessons']
   for i,l in enumerate(ls):
    a=ls[i-1] if i else {}
    flags=[]
    ids=re.findall(r'CN0[5-8] OA \d\d',str(l.get('oa','')))
    if not ids or any(k not in codes or int(k[3])!=int(c['level']) for k in ids):flags.append('OA')
    if len(ids)>1:flags.append('INTEGRACION')
    for k in ['obj','act','ev','help','dua','out','prev','guide','materials']:
     if not norm(l.get(k)):flags.append('FALTA_'+k)
    for k in count:
     if count[k][norm(l.get(k))]>=3 and norm(l.get(k)):flags.append('REUSO_'+k)
    if i and norm(l.get('guide')) and norm(a.get('guide'))==norm(l.get('guide')):flags.append('MISMA_EXPLICACION')
    if i and ('registro anterior' in norm(l.get('prev')) or not norm(a.get('out'))):flags.append('ENLACE')
    if re.search(r'\b\w+(?:ar|er|ir)\s+(?:y|e)\s+\w+(?:ar|er|ir)\b',norm(l.get('obj'))):flags.append('VERBOS')
    if l.get('mins',0)<=45 and len(str(l.get('act','')).split())>55:flags.append('TIEMPO')
    if len(ids)==1 and bank.get(ids[0],{}).get('practica'):flags.append('PRACTICA')
    k=ids[0] if len(ids)==1 and ids[0] in codes else None
    b=bank.get(k,{})
    bridge=b.get('puente','') if k and a.get('oa')==l.get('oa') else ''
    yield [idx,c['level'],j,i+1,','.join(s for s in ids if s in codes),l['mins'] if type(l.get('mins'))==int else '',','.join(flags) or 'SIN_SEÑAL',bridge,b.get('rotulos',''),b.get('criterio',''),'Revisión docente pendiente']
def export(data,target):
 rows=list(audit(data))
 with open(target,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['Grupo','Nivel','Unidad','Clase','OA','Minutos','Señales','Puente candidato si existe el producto','Apoyo visual sugerido','Criterio de contraste','Estado']);w.writerows(rows)
 print(len(rows),'clases',dict(Counter(k for row in rows for k in row[6].split(','))))
if __name__=='__main__':
 if len(sys.argv)!=3:sys.exit('Uso: python auditar.py respaldo.json informe.csv')
 src,dst=map(Path,sys.argv[1:])
 if dst.exists() or dst.suffix.lower()!='.csv':sys.exit('Selecciona un nombre CSV nuevo.')
 export(json.loads(src.read_text(encoding='utf-8-sig')),dst)
