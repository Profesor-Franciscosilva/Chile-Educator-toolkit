from pathlib import Path
import csv,zipfile,re,json,collections,sys
b=Path(__file__).resolve().parents[1]
s=b/'.agents/skills'
r=b/'references'
z=zipfile.ZipFile(next((b/'upstream').glob('*.zip')))
assert not z.testzip()
idx=list(csv.reader((r/'indice-152.csv').read_text(encoding='utf-8-sig').splitlines()))[1:]
assert len(idx)==len({x[1] for x in idx})==152
assert {x[-1] for x in idx}=={n for n in z.namelist() if '/references/' in n and n.count('/')==3}
assert sum('/references/' in n for n in z.namelist())==160
assert sum(n.endswith('/SKILL.md') for n in z.namelist())==8
assert all((s/m/'SKILL.md').exists() for x in idx for m in x[3].split(','))
print(collections.Counter(x[2] for x in idx))
cat=json.loads((s/'chile-curriculum/references/catalogo.json').read_text())
assert json.JSONDecoder().raw_decode((s/'chile-curriculum/Explorador.html').read_text().split('const data=')[1])[0]==cat
a=(r/'aula-07.md').read_text()
assert set(re.findall(r'^## (\d)° .*?OA (\d+)',a,re.M))=={('5','11'),('6','5'),('7','14'),('8','2')}
pairs=[tuple(map(int,x)) for x in re.findall(r'^### (\d+)–(\d+) min',a,re.M)]
assert pairs[0][0]==0 and pairs[-1][1]==90 and all(x[1]==y[0] for x,y in zip(pairs,pairs[1:]))
for n,line in re.findall(r'Sesión \d, (\d+) min\*\*(.*)',a):
 assert sum(map(int,re.findall(r'(\d+) min',line)))==int(n)
assert sum(map(int,re.findall(r'\((\d+)\)',a.split('**90 min**')[1].split('\n')[0])))==90
exam=a.split('## 8°')[1]
assert list(map(int,re.findall(r'\((\d+) puntos\)',exam)))==[2,4,4]
assert [x.count('(1)') for x in exam.splitlines() if re.match(r'^\| \d',x)]==[2,4,4]
assert sum('Prioridad 0.8.0' in p.read_text() for p in s.glob('*/SKILL.md'))==10
if len(sys.argv)>1:
 t=Path(sys.argv[1]).read_text()
 assert all(x['texto'] in t for x in cat)
 assert a in t and t.count('Prioridad 0.8.0')==10
print('OK inventario, explorador estático, ejemplos, tiempos y puntos')

for content in [(s/'learning-science/SKILL.md').read_text()]+([t] if len(sys.argv)>1 else []):
 assert re.findall(r'^• (\w+)\.',content,re.M)[:6]==['Conocimiento','Comprensión','Aplicación','Análisis','Síntesis','Evaluación']
 assert 'Krathwohl' not in content and 'Bloom revisada' not in content
assert 'Bloom (1956)' not in a
print('Bloom 1956 OK')

ex=(s/'epa-planning/references/servicio.md').read_text()
assert 'por validar' in ex and 'única visita' in ex and 'a distancia' in ex
assert [sum(map(int,re.findall(r'(\d+) min',x.split('\n',1)[-1]))) for x in ex.split('## ')[2:4]]==[45,90]
assert sum(map(int,re.findall(r'^- (\d+) min',ex,re.M)))==90
assert sum(map(int,re.findall(r'^- \*\*(\d+) min',ex,re.M)))==30
assert sum(map(int,re.findall(r'\((\d+) min\)',ex.split('Prototipo,')[1])))==60
assert sum(map(int,re.findall(r', (\d+) min\*\*',ex.split('## Seguimiento')[1])))==45
for k in ['chile-educator','epa-planning','assessment-design','marist-cornell','science-didactics','educational-quality-review']:
 v=(s/k/'SKILL.md').read_text().split('## Orientación didáctica 0.8.0')[1].split('## Prioridad')[0].strip()
 if len(sys.argv)>1:assert v.split('\n\n')[-1] in t,k
if len(sys.argv)>1: assert ex in t and 'Nivel de Bloom (1956)' not in t
print('A+S OK')
