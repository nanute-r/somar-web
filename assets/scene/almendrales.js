/* Modelo local por capas. El controlador de la ficha importa este módulo
   únicamente al abrir el diálogo y gestiona el respaldo sin WebGL. */
import * as T from '../vendor/three.module.min.js';
import {GLTFLoader} from '../vendor/GLTFLoader.js';
import {MeshoptDecoder} from '../vendor/MeshoptDecoder.js';

const {clamp}=T.MathUtils;
const zenith=Math.PI/2;

function release(house){
 const resources=new Set();
 house.traverse(mesh=>{
  if(!mesh.isMesh)return;
  resources.add(mesh.geometry);
  resources.add(mesh.material);
  for(const value of Object.values(mesh.material))if(value?.isTexture)resources.add(value);
 });
 for(const resource of resources){
  resource.image?.close?.();
  resource.dispose();
 }
}

export async function mount(dialog,gl,signal){
 const mobile=matchMedia('(max-width:900px), (pointer:coarse)').matches||
  navigator.userAgentData?.mobile||navigator.deviceMemory<=4;
 const file=mobile?'vivienda-web-movil.glb':'vivienda-web.glb';
 const response=await fetch(dialog.dataset.model+file,{signal});
 if(!response.ok)throw new Error('GLB '+response.status);
 const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
 const {scene:house}=await loader.parseAsync(await response.arrayBuffer(),'');
 if(signal.aborted){release(house);return}
 // El GLB no incluye nombres. En ambos tamaños el orden es parcela,
 // sótano, planta baja, planta alta y cubierta con los remates de fachada.
 if(house.children.length!==5){release(house);throw new Error('GLB')}

 const canvas=gl.canvas,space=canvas.parentElement;
 const camera=new T.OrthographicCamera();
 const scene=new T.Scene();
 const renderer=new T.WebGLRenderer({context:gl,canvas,alpha:true});
 const sun=new T.DirectionalLight(0xffecd2,2.35);
 const {shadow}=sun;
 shadow.mapSize.setScalar(mobile?1024:2048);
 shadow.bias=-.00015;
 sun.castShadow=true;
 renderer.shadowMap.enabled=true;
 renderer.shadowMap.autoUpdate=false;
 renderer.shadowMap.type=T.PCFShadowMap;
 house.traverse(mesh=>{
  if(!mesh.isMesh)return;
  mesh.castShadow=!mesh.material.transparent;
  mesh.receiveShadow=true;
 });
 scene.add(house,sun,sun.target,new T.HemisphereLight(0xfffaff,0xdac8b2,1.82));

 const overhead=dialog.querySelector('.overhead');
 const levels=[...dialog.querySelectorAll('[data-floor]')];
 const fingers=new Map(),center=new T.Vector3(),size=new T.Vector3();
 const bounds=house.children.map(layer=>new T.Box3().setFromObject(layer,true));
 const total=bounds.reduce((box,b)=>box.union(b),new T.Box3());
 let yaw,tilt,zoom,panX,panY,distance;
 let full,disposed=false,moving=false,framed=true,raf=0,settle;
 let width=0,height=0,quality=0;
 function draw(){
  raf=0;
  if(disposed||signal.aborted||!dialog.open||document.hidden)return;
  const w=space.clientWidth,h=space.clientHeight;
  if(!w||!h)return;
  if(framed&&width&&(w<h)!==(width<height))orient(tilt===zenith);
  const ratio=moving?(mobile ? .8 : 1):clamp(devicePixelRatio,1.45,mobile?1.7:2);
  if(w!==width||h!==height||quality!==ratio){
   width=w;height=h;quality=ratio;
   renderer.setDrawingBufferSize(w,h,quality);
  }
  // Proyectar la caja de la parcela o de la planta en los dos ejes del lienzo.
  const a=Math.abs(Math.cos(yaw)),b=Math.abs(Math.sin(yaw));
  const span=Math.max((size.x*a+size.z*b)*h/w,
   (size.x*b+size.z*a)*Math.sin(tilt)+size.y*Math.cos(tilt));
  const half=span*.54/zoom,side=half*w/h;
  camera.left=-side*(1+2*panX);camera.right=side*(1-2*panX);
  camera.top=half*(1+2*panY);camera.bottom=-half*(1-2*panY);
  camera.position.setFromSphericalCoords(distance,Math.max(.00001,zenith-tilt),yaw).add(center);
  camera.lookAt(center);
  camera.updateProjectionMatrix();
  renderer.render(scene,camera);
 }
 function schedule(){
  if(!disposed&&!raf)raf=requestAnimationFrame(draw);
 }
 function interact(){
  framed=false;
  moving=true;
  canvas.classList.add('moving');
  clearTimeout(settle);
  settle=setTimeout(()=>{moving=false;canvas.classList.remove('moving');schedule()},160);
  schedule();
 }
 function orient(top){
  const portrait=space.clientWidth<space.clientHeight;
  // Desde el suroeste, como en la portada. En vertical se mira más hacia el norte.
  yaw=full?(portrait ? -.17 : -1.15):(portrait?zenith:.09);
  tilt=full?(portrait ? 1.01 : .57):1.25;
  if(top){yaw=portrait===full?0:zenith;tilt=zenith}
  overhead.setAttribute('aria-pressed',top);
 }
 function reset(top=false){
  zoom=1;panX=0;panY=0;framed=true;
  orient(top);
  schedule();
 }
 function select(level){
  full=level==='-1';
  const index=Number(level)+1;
  house.children.forEach((g,i)=>{g.visible=full||i===index});
  const box=full?total:bounds[index];
  box.getCenter(center);box.getSize(size);
  distance=size.length();
  camera.near=.1;camera.far=2*distance;
  sun.target.position.copy(center);
  sun.position.set(-.57,1,.7).setLength(distance).add(center);
  const edge=distance*.53;
  Object.assign(shadow.camera,{left:-edge,right:edge,top:edge,bottom:-edge,near:1,far:2*distance});
  shadow.camera.updateProjectionMatrix();
  shadow.normalBias=full ? .075 : .018;
  renderer.shadowMap.needsUpdate=true;
  dialog.dataset.level=level;
  for(const btn of levels)btn.setAttribute('aria-pressed',btn.dataset.floor===level);
  reset();
 }
 function pan(dx,dy){
  const limit=Math.max(.25,(zoom-.48)*.5);
  panX=clamp(panX+dx/width,-limit,limit);
  panY=clamp(panY+dy/height,-limit,limit);
  interact();
 }
 function scale(k,x,y){
  const before=zoom;
  zoom=clamp(zoom*k,.65,full?10:6);
  const rect=canvas.getBoundingClientRect();
  const fx=x===undefined?0:(x-rect.left)/rect.width-.5;
  const fy=y===undefined?0:(y-rect.top)/rect.height-.5;
  pan((panX-fx)*(zoom/before-1)*width,(panY-fy)*(zoom/before-1)*height);
 }
 function rotate(dx,dy){
  yaw-=dx*.009;
  tilt=clamp(tilt+dy*.007,.1,1.56);
  overhead.setAttribute('aria-pressed','false');
  interact();
 }
 const on=(obj,type,fn)=>obj.addEventListener(type,fn,{signal});
 for(const button of levels)on(button,'click',()=>select(button.dataset.floor));
 for(const button of dialog.querySelectorAll('[data-zoom]')){
  on(button,'click',()=>{
   const action=button.dataset.zoom;
   if(action==='reset')reset();
   else scale(action==='in'?1.25:.8);
  });
 }
 on(overhead,'click',()=>reset(tilt!==zenith));
 on(canvas,'wheel',e=>{
  e.preventDefault();
  scale(Math.exp(-clamp(e.deltaY,-100,100)*.002),e.clientX,e.clientY);
 });
 on(canvas,'keydown',e=>{
  const move={ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];
  if(move){
   const [x,y]=move;
   if(e.shiftKey)pan(x*32,y*32);else rotate(x*12,-y*14);
  }else if(e.key==='Home')reset();
  else if(['+','=','-'].includes(e.key))scale(e.key==='-' ? .8 : 1.25);
  else return;
  e.preventDefault();
 });
 on(canvas,'pointerdown',e=>{
  if(e.button!==0)return;
  canvas.setPointerCapture(e.pointerId);
  fingers.set(e.pointerId,e);
 });
 on(canvas,'pointermove',e=>{
  const old=fingers.get(e.pointerId);
  if(!old)return;
  const dx=e.clientX-old.clientX,dy=e.clientY-old.clientY;
  const other=[...fingers.values()].find(p=>p.pointerId!==e.pointerId);
  if(other){
   const dist=p=>Math.max(1,Math.hypot(p.clientX-other.clientX,p.clientY-other.clientY));
   scale(dist(e)/dist(old),(old.clientX+other.clientX)/2,(old.clientY+other.clientY)/2);
   pan(dx/2,dy/2);
  }else if(e.shiftKey||tilt===zenith)pan(dx,dy);
  else rotate(dx,dy);
  fingers.set(e.pointerId,e);
 });
 for(const event of ['pointerup','pointercancel','lostpointercapture'])on(canvas,event,e=>fingers.delete(e.pointerId));
 on(document,'visibilitychange',schedule);
 const resize=new ResizeObserver(()=>{
  if(width!==space.clientWidth||height!==space.clientHeight)schedule();
 });
 resize.observe(space);
 function dispose(){
  if(disposed)return;
  disposed=true;
  resize.disconnect();
  cancelAnimationFrame(raf);
  clearTimeout(settle);
  canvas.classList.remove('moving');
  release(house);
  shadow.dispose();
  renderer.dispose();
 }
 try{
  select(dialog.dataset.level||'-1');
  cancelAnimationFrame(raf);
  draw();
 }catch(error){dispose();throw error}
 return dispose;
}
