/* El módulo y sus dependencias solo se importan desde el diálogo abierto. */
import * as T from '../vendor/three.module.min.js';
import {GLTFLoader} from '../vendor/GLTFLoader.js';
import {MeshoptDecoder} from '../vendor/MeshoptDecoder.js';

const clamp=T.MathUtils.clamp;
const top=Math.PI/2;
const views={
 // Límites locales de la maqueta. Suelos a -2,71 y +0,19, forjados a -0,16 y +2,79.
 '-1':{floor:-6,cut:6,center:[0,-.5,0],size:[28.4,8.4,24.9],yaw:1.08,tilt:.46},
 '0':{floor:-6,cut:-1.15,center:[0,-2.4,0],size:[28.4,2.4,24.9],yaw:top,tilt:1.28},
 '1':{sides:[1.01,5.55,9.7,6.44],floor:.08,cut:1.8,center:[2.25,.84,-1.6],size:[6.8,2,16.4],yaw:top,tilt:1.29}
};

function release(root){
 const resources=new Set();
 root.traverse(mesh=>{
  if(!mesh.isMesh)return;
  resources.add(mesh.geometry);
  resources.add(mesh.material);
  for(const value of Object.values(mesh.material))if(value?.isTexture)resources.add(value);
 });
 for(const resource of resources){
  if(resource.isTexture)resource.image?.close?.();
  resource.dispose();
 }
}

// Durante el gesto, agrupar vértices próximos por material y resolver la luz
// en los vértices. Una sola malla por vista, sin otra descarga ni texturas.
function sketch(house,view,step){
 const position=[],color=[],indices=[];
 const point=new T.Vector3(),normal=new T.Vector3(),tint=new T.Color();
 const sun=new T.Vector3(17,26,16).normalize();
 const clip=view.sides;
 const tintAttr=new T.Color(),leaves=new T.Color(0x606d3b);
 house.updateMatrixWorld(true);
 house.traverse(mesh=>{
  if(!mesh.isMesh||mesh.material.opacity<.4)return;
  const {attributes:a,index}=mesh.geometry;
  const lookup=new Int32Array(a.position.count);
  const ids=new Int32Array(a.position.count);
  // Mantener los perfiles finos del cerramiento y la carpintería.
  const grid=mesh.material.color.r<.09 ? .045 : step;
  for(let i=0;i<a.position.count;i++){
   point.fromBufferAttribute(a.position,i).applyMatrix4(mesh.matrixWorld);
   const {x,y,z}=point;
   ids[i]=Math.round(x/grid)*1000000+Math.round(y/grid)*1000+Math.round(z/grid);
   lookup[i]=-1;
  }
  function vertex(i){
   if(lookup[i]!==-1)return lookup[i];
   point.fromBufferAttribute(a.position,i).applyMatrix4(mesh.matrixWorld);
   const id=position.length/3;
   position.push(point.x,clamp(point.y,view.floor,view.cut),point.z);
   normal.fromBufferAttribute(a.normal,i);
   tint.copy(mesh.material.color);
   if(a.color)tint.multiply(tintAttr.fromBufferAttribute(a.color,i));
   if(mesh.material.alphaTest)tint.multiply(leaves);
   tint.multiplyScalar(.50+.18*normal.y+.68*Math.max(0,normal.dot(sun))).convertLinearToSRGB();
   color.push(tint.r,tint.g,tint.b);
   return lookup[i]=id;
  }
  const scale=mesh.matrixWorld.elements[0];
  for(let i=0;i<index.count;i+=3){
   const j=index.getX(i),k=index.getX(i+1),l=index.getX(i+2);
   if(ids[j]===ids[k]||ids[k]===ids[l]||ids[l]===ids[j])continue;
   const aY=a.position.getY(j)*scale,bY=a.position.getY(k)*scale,cY=a.position.getY(l)*scale;
   if(Math.max(aY,bY,cY)<view.floor||Math.min(aY,bY,cY)>view.cut)continue;
   if(clip){
    const x=(a.position.getX(j)+a.position.getX(k)+a.position.getX(l))*scale/3;
    const z=(a.position.getZ(j)+a.position.getZ(k)+a.position.getZ(l))*scale/3;
    if(x< -clip[0]||x>clip[1]||z< -clip[2]||z>clip[3])continue;
   }
   indices.push(vertex(j),vertex(k),vertex(l));
  }
 });
 const shape=new T.BufferGeometry();
 shape.setAttribute('position',new T.Float32BufferAttribute(position,3));
 shape.setAttribute('color',new T.Float32BufferAttribute(color,3));
 shape.setIndex(indices);
 const shader=new T.ShaderMaterial({
  vertexColors:true,
  vertexShader:'varying vec3 c; void main(){c=color;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec3 c; void main(){gl_FragColor=vec4(c,1.);}'
 });
 return new T.Mesh(shape,shader);
}


export async function mount(dialog,gl,signal){
 const mobile=matchMedia('(max-width: 900px), (pointer: coarse)').matches||
  navigator.userAgentData?.mobile||navigator.deviceMemory<=4;
 const file=mobile?'vivienda-web-movil.glb':'vivienda-web.glb';
 const response=await fetch(dialog.dataset.model+file,{signal});
 if(!response.ok)throw new Error('GLB '+response.status);
 const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
 const {scene:house}=await loader.parseAsync(await response.arrayBuffer(),'');
 if(signal.aborted){release(house);return}

 const canvas=gl.canvas,space=canvas.parentElement;
 const camera=new T.OrthographicCamera(-1,1,1,-1,.1,180);
 const scene=new T.Scene();
 const renderer=new T.WebGLRenderer({context:gl,canvas,alpha:true,antialias:false});
 const light=new T.DirectionalLight(0xffefda,2.45);
 light.position.set(17,26,16);
 light.castShadow=true;
 const shadow=light.shadow;
 shadow.mapSize.setScalar(mobile?1024:2048);
 Object.assign(shadow.camera,{left:-20,right:20,top:20,bottom:-20,near:1,far:75});
 shadow.camera.updateProjectionMatrix();
 shadow.normalBias=.032;
 shadow.bias=-.00015;
 renderer.shadowMap.enabled=true;
 renderer.shadowMap.type=T.PCFShadowMap;
 renderer.shadowMap.autoUpdate=false;
 renderer.localClippingEnabled=true;
 const bottom=new T.Plane(new T.Vector3(0,1,0)),ceiling=new T.Plane(new T.Vector3(0,-1,0));
 // Separar la cubierta inclinada de la planta alta contigua y las copas del jardín.
 const sides=[new T.Plane(new T.Vector3(1,0,0)),new T.Plane(new T.Vector3(-1,0,0)),
              new T.Plane(new T.Vector3(0,0,1)),new T.Plane(new T.Vector3(0,0,-1))];
 house.traverse(mesh=>{
  if(!mesh.isMesh)return;
  const m=mesh.material;
  mesh.castShadow=!m.transparent;
  mesh.receiveShadow=true;
  m.clippingPlanes=[bottom,ceiling,...sides];
  m.clipShadows=true;
 });
 scene.add(house,light,new T.HemisphereLight(0xfffaff,0xd8c4ab,1.84));
 const overhead=dialog.querySelector('.overhead'),levels=[...dialog.querySelectorAll('[data-floor]')];
 const sketches=new Map();
 const fingers=new Map(),center=new T.Vector3();
 let view,yaw,tilt,zoom,panX,panY,raf=0,quality=0,settle,detail=true;
 let width=0,height=0,disposed=false;
 let reduced=false,slow=0;
 function draw(){
  raf=0;
  if(disposed||signal.aborted||!dialog.open||document.hidden)return;
  const w=space.clientWidth,h=space.clientHeight;
  if(!w||!h)return;
  // Conservar los materiales durante el giro si el equipo sostiene la cadencia.
  const draft=!detail&&reduced;
  const ratio=draft ? Math.min(1,Math.sqrt(96000/(w*h))) : detail ? (mobile?1.6:1.5) : 1;
  if(w!==width||h!==height||quality!==ratio){
   width=w;height=h;quality=ratio;
   renderer.setDrawingBufferSize(w,h,ratio);
  }
  const [x,y,z]=view.size;
  const a=Math.abs(Math.cos(yaw)),b=Math.abs(Math.sin(yaw));
  const range=Math.max((x*a+z*b)*h/w,(x*b+z*a)*Math.sin(tilt)+y*Math.cos(tilt));
  const half=range*.55/zoom,side=half*w/h;
  camera.left=-side*(1+2*panX);camera.right=side*(1-2*panX);
  camera.top=half*(1+2*panY);camera.bottom=-half*(1-2*panY);
  camera.position.setFromSphericalCoords(75,Math.max(.00001,top-tilt),yaw).add(center);
  camera.lookAt(center);
  camera.updateProjectionMatrix();
  if(draft){
   renderer.render(sketches.get(view),camera);
  }else{
   const start=performance.now();
   renderer.render(scene,camera);
   if(!detail)requestAnimationFrame(()=>{
    if(disposed||detail)return;
    slow=performance.now()-start>21 ? slow+1 : 0;
    if(slow>=2)reduced=true;
   });
  }
 }
 function schedule(){
  if(!raf&&!disposed)raf=requestAnimationFrame(draw);
 }
 function interact(){
  detail=false;
  canvas.classList.add('moving');
  clearTimeout(settle);
  settle=setTimeout(()=>{detail=true;canvas.classList.remove('moving');schedule()},160);
  schedule();
 }
 function reset(){
  zoom=1;panX=panY=0;
  yaw=view.yaw;tilt=view.tilt;
  overhead.setAttribute('aria-pressed','false');
  schedule();
 }
 function select(level){
  view=views[level];
  if(!sketches.has(view))sketches.set(view,sketch(house,view,.28));
  dialog.dataset.level=level;
  for(const btn of levels)btn.setAttribute('aria-pressed',btn.dataset.floor===level);
  center.fromArray(view.center);
  sides.forEach((plane,i)=>plane.constant=view.sides?.[i]??20);
  bottom.constant=-view.floor;
  ceiling.constant=view.cut;
  renderer.shadowMap.needsUpdate=true;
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
  zoom=clamp(zoom*k,.65,6);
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
 on(overhead,'click',()=>{
  const active=tilt!==top;
  reset();
  if(active){tilt=top;yaw=top}
  overhead.setAttribute('aria-pressed',active);
 });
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
  }else if(e.shiftKey||tilt===top)pan(dx,dy);
  else rotate(dx,dy);
  fingers.set(e.pointerId,e);
 });
 for(const event of ['pointerup','pointercancel','lostpointercapture'])on(canvas,event,e=>fingers.delete(e.pointerId));
 on(document,'visibilitychange',schedule);
 const resize=new ResizeObserver(schedule);
 resize.observe(space);
 select(dialog.dataset.level||'-1');
 function dispose(){
  if(disposed)return;
  disposed=true;
  resize.disconnect();
  cancelAnimationFrame(raf);
  clearTimeout(settle);
  canvas.classList.remove('moving');
  release(house);
  for(const draft of sketches.values())release(draft);
  shadow.dispose();
  renderer.dispose();
 }
 try{draw()}catch(error){dispose();throw error}
 return dispose;
}
