from pathlib import Path
import re,sys,json
b=Path(__file__).resolve().parents[1]
s=b/'.agents/skills'
r=s/'science-didactics/references'
g=(r/'fundamentos.md').read_text()
a,b1,c,d=re.split(r'### Caso [ABCD] · ',g)[1:]
def check(x,duration):
 spans=[tuple(map(int,z)) for z in re.findall(r'(\d+)–(\d+) min',x)]
 assert spans and spans[0][0]==0 and spans[-1][-1]==duration and all(i<j for i,j in spans)
 assert all(i[1]==j[0] for i,j in zip(spans,spans[1:]))
check(a,45); check(b1,45)
u,v=c.split('Bloque siguiente, ')
check(u,90);check(v,45)
assert 'dos reglas' in c and 'reserva un tercero' in c and 'Sin dispositivos' in b1
assert 120*40==80*60 and 25*240==100*60==150*40==200*30
assert '80 kPa' in b1 and '240 kPa' in c and '0,20 A' in d
assert len(re.findall(r'^\| [^|]+ \|',g.split('### Selección metodológica')[1].split('El aprendizaje basado')[0],re.M))==12
for first,last in [('### Creatividad','### Control'),('### Control','Si una propuesta')]:
 assert len(re.findall(r'^\| [^|]+ \|',g.split(first)[1].split(last)[0],re.M))==9
assert len([p for p in s.glob('*/SKILL.md') if '## Criterio de diseño 0.10.0' in p.read_text()])==10
if len(sys.argv)>1:
 t=Path(sys.argv[1]).read_text()
 for p in s.glob('*/SKILL.md'):
  if '## Criterio de diseño 0.10.0' in p.read_text():
   assert p.read_text().split('## Criterio de diseño 0.10.0')[1].split('Guía desde la raíz')[0].strip() in t
print('OK 4 casos · 45 / 45 / 90+45 / 2 contrastes · 11 métodos · 8 recursos · 8 preguntas')
