import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
const canvas=document.querySelector('canvas'), scene=new T.Scene(), cam=new T.PerspectiveCamera(33,1,.1,100)
const renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true})
renderer.setPixelRatio(Math.min(devicePixelRatio,2))
const controls=new OrbitControls(cam,canvas)
controls.enablePan=false;controls.minDistance=7;controls.maxDistance=18
controls.target.set(0,2.9,0)
function reset(){cam.position.set(5,5.8,11);controls.update()}
reset()
scene.add(new T.HemisphereLight(0xffffff,0x94dbef,2))
const sun=new T.DirectionalLight(0xfff6e2,3);sun.position.set(4,7,5);scene.add(sun)
function draw(){renderer.render(scene,cam)}
controls.addEventListener('change',draw)
new ResizeObserver(()=>{const {clientWidth:w,clientHeight:h}=canvas;if(!w||!h)return;cam.aspect=w/h;cam.updateProjectionMatrix();renderer.setSize(w,h,false);draw()}).observe(canvas)
new GLTFLoader().parse(Uint8Array.from(atob('MODELO64'),c=>c.charCodeAt(0)).buffer,'',g=>{
 scene.add(g.scene)
 const obj=n=>g.scene.getObjectByName(n)
 const moving=['Embolo','Varilla','Mango'].map(n=>[obj(n),obj(n).position.y])
 window.update3d=v=>{for(const [o,y] of moving)o.position.y=y+v/20-3
 obj('Gas').position.y=v/40;obj('Gas').scale.y=v/60;draw();canvas.dataset.vol=v}
 window.reset3d=reset
 document.querySelector("#view").hidden=false
 document.querySelector("#turn").onclick=()=>{cam.position.sub(controls.target).applyAxisAngle(new T.Vector3(0,1,0),Math.PI/6).add(controls.target);controls.update()}
 document.querySelector("#zoom").onclick=()=>{cam.position.lerp(controls.target,.1);controls.update()}
 document.querySelector("#home").onclick=reset
 window.update3d(+document.querySelector('input').value)
 canvas.hidden=false;document.querySelector('#flat').hidden=true
},console.error)
