from pathlib import Path
import base64,subprocess
d=Path(__file__).resolve().parent
js=subprocess.check_output(['npx','--no-install','esbuild','visor.js','--bundle','--minify','--legal-comments=inline'],cwd=d).decode().replace('MODELO64',base64.b64encode((d/'Piston.glb').read_bytes()).decode()).replace('</script','<\\/script')
(d/'Boyle.html').write_text((d/'plantilla.html').read_text().replace('/*THREE*/',js).replace('/*MIT*/',(d/'LICENSE-three.txt').read_text()))
