const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const root=__dirname+'/../.agents/skills/chile-curriculum/'
const src=fs.readFileSync(root+'Explorador.html','utf8').split('<script>')[1].split('</script>')[0]
function element(){return {value:'',children:[],append(x){this.children.push(x)},replaceChildren(){this.children=[]}}}
const fields={},document={createElement:element,querySelector:k=>fields[k]??=element()}
document.querySelector('#t').value='OA'
vm.runInNewContext(src+';globalThis.rows=data',global.ctx={document})
assert.equal(JSON.stringify(ctx.rows),JSON.stringify(JSON.parse(fs.readFileSync(root+'references/catalogo.json'))))
assert.equal(fields.main.children.length,62)
function run(n,t,q){fields['#t'].value=t;document.querySelector('#n').value=n;fields['#q'].value=q;fields.nav.oninput();return fields.main.children.map(a=>a.children[0].textContent)}
for(const [n,q,k] of [[5,'circuito eléctrico simple',9],[6,'fotosintesis',1],[7,'gases ideales',13],[8,'OA 02',2]])assert.deepEqual(run(n,'OA',q),[n+'° básico · OA '+k])
assert.equal(run(5,'OA','circuito').length,2)
assert.equal(run(8,'OA','OA 99').length,0)
for(const [t,k] of [['A',28],['H',41],['',131]])assert.equal(run('',t,'').length,k)
console.log('Filtros y datos OK · DOM simulado')
