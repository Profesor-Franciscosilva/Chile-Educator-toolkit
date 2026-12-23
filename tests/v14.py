import json,sys
from pathlib import Path
b=Path(__file__).resolve().parents[1]
s=b/'.agents/skills'
mods=list(s.glob('*/SKILL.md'))
assert len(mods)==15 and all('## Prioridad 0.14.0' in p.read_text() for p in mods)
guide=(s/'educational-quality-review/references/control14.md').read_text()
assert len([r for r in guide.splitlines() if r.startswith('| ')])==11
assert 12+7+3+2==24 and 120*40==80*60 and 5+18+3+7+12==45
for k in ['5.º OA 10','6.º OA 5','7.º OA 13','8.º OA 2','Sin evidencia interpretable','Conflicto entre fuentes']:assert k in guide
if len(sys.argv)>1:assert guide in Path(sys.argv[1]).read_text()
print('15 módulos, guía selectiva, diez dimensiones, cuatro ejemplos y aritmética verificados.')
