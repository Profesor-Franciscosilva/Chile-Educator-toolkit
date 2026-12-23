from pathlib import Path
p=Path(__file__).resolve().parents[1]
data=(p/'references/catalogo.json').read_text(encoding='utf8')
(p/'Explorador.html').write_text('''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Explorador curricular · Ciencias Naturales</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:940px;padding:4%;background:#f3f6f3;color:#163843;font:17px/1.55 system-ui}h1{font-size:clamp(26px,5vw,44px);line-height:1.1;margin:12px 0}header b,small{color:#176553}nav{display:flex;gap:14px;flex-wrap:wrap;margin:28px 0 12px}input,select,button{display:block;padding:10px;border:1px solid #718981;border-radius:6px;background:white;color:inherit;font:inherit;width:100%}label{font-weight:600;flex:1;min-width:145px}label:last-child{flex:2;min-width:min(260px,100%)}article{border-left:5px solid #137461;background:white;padding:16px 22px;margin:14px 0;border-radius:4px}h2{font-size:19px;margin:0}p{margin:9px 0}button{width:auto;background:#145648;color:white;cursor:pointer}aside{display:flex;align-items:center;justify-content:space-between;gap:14px}small{display:block} @media print{nav,button{display:none}article{break-inside:avoid}}
details{margin:20px 0;background:#dceee6;padding:16px;border-radius:10px}summary{cursor:pointer;color:#104d41;font-weight:bold}.filters{display:grid;grid-template-columns:1fr 2fr;gap:10px;margin-bottom:14px}.filters label{min-width:0}.filters label:last-child{grid-column:1/-1;min-width:0}#cards{max-height:48vh;overflow:auto;overflow-wrap:anywhere}#cards>div{background:white;padding:12px;margin:10px 0}#cards p{font-weight:600}@media(max-width:580px){.filters{grid-template-columns:100%}}@media print{section{display:none}}</style>
<header><b>CHILE EDUCATOR TOOLKIT　/　0.6</b><h1>Ciencias Naturales</h1>Bases Curriculares de 5° a 8° básico · Consulta sin conexión</header>
<section><details><summary>Consultar las 140 fichas pedagógicas</summary>
<p>Incorporar indica respaldo externo para el principio general. Adaptar requiere revisar el contexto. Reservar deja la propuesta fuera del uso habitual.</p>
<div class="filters"><label>Decisión<select id="dec"><option value="">Todas</option><option>Incorporar</option><option>Adaptar</option><option>Reservar</option></select></label><label>Módulo<select id="mod"><option value="">Todos</option></select></label><label>Buscar una estrategia<input id="idea" type="search" placeholder="Ej. gráfico, evidencia"></label></div>
<strong id="total" aria-live="polite"></strong><div id="cards"></div></details></section>
<nav><label>Curso<select id="n"><option value="">Todos</option><option value="5">5° básico</option><option value="6">6° básico</option><option value="7">7° básico</option><option value="8">8° básico</option></select></label>
<label>Dimensión<select id="t"><option value="OA">Objetivos de eje</option><option value="H">Habilidades</option><option value="A">Actitudes</option><option value="">Todas</option></select></label>
<label>Buscar en el texto o por código<input id="q" type="search" placeholder="Ej. fotosíntesis, OA 9"></label></nav>
<aside><strong id="count" aria-live="polite"></strong><button onclick="print()">Imprimir currículo</button></aside>
<p><small>Transcripción normalizada de las Bases aportadas. Las actitudes de 5° y 6° llevan numeración interna. El asterisco incluye investigaciones experimentales, no experimentales o documentales, entre otras. Vigencia 2027 pendiente de comprobación.</small></p>
<main></main><script>
const data=CATALOGO;
const $=s=>document.querySelector(s),norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().trim();
function render(){
let q=norm($('#q').value),m=q.match(/^oa *0*([0-9]+)$/);
let list=data.filter(r=>(!$('#n').value||r.nivel==$('#n').value)&&(!$('#t').value||r.tipo==$('#t').value)&&(m?r.tipo=='OA'&&r.id==m[1]:norm(r.texto+' '+r.tipo+' '+r.id).includes(q)));
$('#count').textContent=list.length+(list.length===1?' resultado':' resultados');
$('main').replaceChildren();
for(let r of list){
 let a=document.createElement('article');
 for(let [tag,s] of [['h2',r.nivel+'° básico · '+({OA:'OA',H:'Habilidad',A:r.nivel<7?'Actitud interna':'Actitud'})[r.tipo]+' '+r.id],['p',r.texto],['small','Bases '+(r.nivel<7?'1° a 6° básico':'7° básico a 2° medio')+' · pág. '+r.pagina+' · PDF '+r.pdf]]){
 let el=document.createElement(tag);el.textContent=s;a.append(el)}
 $('main').append(a)}
if(!list.length)$('main').textContent='Prueba otro curso, dimensión o término de búsqueda.'}
document.querySelector('nav').oninput=render;render()
const ideas=ESTRATEGIAS;
if(document.querySelector('details')?.addEventListener){
 for(const name of [...new Set(ideas.map(x=>x.modulo))].sort())$('#mod').add(new Option(name,name))
 function show(){
 const matches=ideas.filter(r=>(!$('#dec').value||$('#dec').value===r.decision)&&(!$('#mod').value||$('#mod').value===r.modulo)&&norm(Object.values(r).join(' ')).includes(norm($('#idea').value)))
 $('#total').textContent=matches.length+' de 140 fichas'
 $('#cards').replaceChildren()
 for(const r of matches){
 const card=document.createElement('div')
 for(const [tag,s] of [['small',r.decision+' · '+r.modulo],['p',r.uso],['small',r.fundamento+' · '+r.ficha]]){
 const el=document.createElement(tag);el.textContent=s;card.append(el)}
 $('#cards').append(card)}
 }
 $('details').oninput=show;show()
}
</script></html>'''.replace('CATALOGO',data).replace('ESTRATEGIAS',(p/'references/estrategias.json').read_text(encoding='utf8')),encoding='utf8')
