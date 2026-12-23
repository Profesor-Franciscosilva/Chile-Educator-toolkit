from pathlib import Path
import csv,re,zipfile,sys
root=Path(__file__).resolve().parents[1]
z=zipfile.ZipFile(next((root/'upstream').glob('*.zip')))
assert z.testzip() is None
files=z.namelist()
routers=[p for p in files if p.endswith('/SKILL.md')]
def read(p):return z.read(p).decode()
rows=[]
for p in sorted(routers):
 s=read(p)
 base=p[:-8]
 refs=[x for x in files if x.startswith(base+'references/') and x.endswith('.md')]
 for x in sorted(refs):
  t=read(x)
  rows.append([base.split('/')[-2],Path(x).stem,'anexo' if x.count('/')>p.count('/')+1 else 'ficha',int(x[len(base):] in s),int('## Prompt' in t),int('## Evidence Foundation' in t),int('## Known Limitations' in t),len(t.split())])
assert len(routers)==8 and len(rows)==160
w=csv.writer(sys.stdout)
w.writerow(['modulo','nombre','tipo','ruta_en_indice','prompt','fundamentos','limites','palabras'])
w.writerows(rows)
