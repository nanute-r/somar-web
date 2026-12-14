import * as T from '../vendor/three.module.min.js';
import {buildFloor} from './model.js?v=11';
import {lighting} from './finishes.js';

const clamp=(x,min,max)=>Math.max(min,Math.min(max,x));
const reduced=matchMedia('(prefers-reduced-motion:reduce)');

export function mount(dialog,data,gl){
 const find=q=>dialog.querySelector(q);
 const canvas=gl.canvas,space=canvas.parentElement,overhead=find('.overhead');
 const levels=[...dialog.querySelectorAll('[data-floor]')];
 const renderer=new T.WebGLRenderer({canvas,context:gl,alpha:true,antialias:true});
 const camera=new T.OrthographicCamera(-1,1,1,-1,.1,240),scene=new T.Scene();
 const villa=dialog.dataset.villa;
 const floors=data.map((plan,i)=>buildFloor(plan,i,villa));
 const sun=new T.DirectionalLight(0xfff6e1,1.6);
 sun.position.set(-5,7,-3);
 scene.add(sun,new T.HemisphereLight(0xffffff,0x86765b,1.75));
 for(const floor of floors)scene.add(floor.group);
 const events=new AbortController();
 function on(el,type,fn){el.addEventListener(type,fn,{signal:events.signal})}
 const ray=new T.Raycaster(),pointer=new T.Vector2(),center=new T.Vector3();
 const action=find('.room-action'),image=action.querySelector('button');
 const startRoom=dialog.dataset.room;
 const startLevel=Number(dialog.dataset.level??1);
 // Claves independientes del idioma y de la vista individual o conjunta.
 for(const [index,entry] of floors.entries()){
  const seen=new Map();
  for(const {userData:room} of entry.rooms){
   const ordinal=(seen.get(room.name)||0)+1;
   seen.set(room.name,ordinal);
   room.key=[index,room.name,ordinal].join('-');
  }
 }
 const images=find('.studio-images');
 const previews=[...images.querySelectorAll('button')];
 const tip=find('.studio-tip');
 tip.hidden=true;
 const names=find(':scope > template').content,lang=document.documentElement.lang;
 const label=key=>names.querySelector('[data-room="'+key+'"] [lang="'+lang+'"]').textContent;
 const units=new Intl.NumberFormat(lang,{minimumFractionDigits:2,maximumFractionDigits:2});
 let selected,rooms=[],floor=1,frame=0,zoom,yaw,tilt,spread=1,transition;
 let width=space.clientWidth,height=space.clientHeight;
 const fingers=new Map();
 let moved=false,offsetX=0,offsetY=0,quality,settle;
 let previousFrame=0,slowFrames=0,compact=false;
 function highlight(room){
  tip.hidden=true;
  if(selected===room)return;
  if(selected)selected.visible=false;
  selected=room;
  if(room)room.visible=true;
  requestDraw();
 }
 function choose(room){
  highlight(room);
  const key=room?.userData.key||'';
  dialog.dataset.room=key;
  action.hidden=!room;
  action.querySelector('[role=status]').textContent=room?room.userData.description:'';
  images.hidden=!!room||floor<0;
  const render=key&&previews.find(button=>button.dataset.target===key);
  image.hidden=!render;
  image.dataset.image=render?render.dataset.image:'';
 }
 function populate(){
  choose(null);
  for(const button of previews){
   button.hidden=+button.dataset.storey!==floor;
   const thumbnail=button.querySelector('img');
   if(!button.hidden&&!thumbnail.src){
    const item=document.querySelector('[data-preview][data-full$="/'+button.dataset.image+'.webp"]');
    if(item)thumbnail.src=item.dataset.preview;
   }
  }
  rooms=floors.flatMap((entry,i)=>floor<0||i===floor?entry.rooms:[]);
  for(const room of rooms){
   const {name,index}=room.userData;
   const area=name==='pool'?Number(dialog.dataset.pool.replace(',','.')):room.userData.area;
   const prefix=floor<0?levels[index+1].innerText.trim()+' · ':'';
   const measure=area==null?'':' · '+units.format(area)+' m²';
   room.userData.description=prefix+label(name)+measure;
  }
 }
 function pick(clientX,clientY,commit=false){
  const rect=canvas.getBoundingClientRect();
  pointer.set(2*(clientX-rect.left)/width-1,1-2*(clientY-rect.top)/height);
  ray.setFromCamera(pointer,camera);
  const hit=ray.intersectObjects(rooms,false)[0];
  if(commit){choose(hit?.object);return}
  highlight(hit?.object);
  if(!hit)return;
  tip.textContent=hit.object.userData.description;
  tip.hidden=false;
  const half=tip.offsetWidth/2;
  tip.style.left=clamp(clientX-rect.left,half+1,width-half-1)+'px';
  tip.style.top=Math.max(tip.offsetHeight+6,clientY-rect.top-18)+'px';
 }
 // Calcular el encuadre proyectado, con independencia de la proporción de
 // la pantalla y de la distancia entre plantas.
 function draw(now){
  frame=0;
  if(document.hidden||!dialog.open||!width||!height)return;
  if(transition){
   const t=reduced.matches?1:clamp((now-transition.start)/520,0,1);
   const k=(1-t)**3;
   spread=transition.to+(transition.from-transition.to)*k;
   tilt=transition.endTilt+(transition.tilt-transition.endTilt)*k;
   if(t<1)requestDraw();
   else transition=null;
  }
  const moving=!!settle||!!transition;
  // Bajar el coste solo durante el gesto si no se mantiene la cadencia.
  // Al soltar se recuperan siempre la luz y la textura de máxima calidad.
  if(moving&&previousFrame){
   if(now-previousFrame>45)slowFrames++;
   else slowFrames=0;
   if(slowFrames>=2)compact=true;
  }
  previousFrame=moving?now:0;
  canvas.classList.toggle('moving',moving);
  const pixels=moving?(compact?160000:370000):1990000;
  const scale=Math.min(moving?1:clamp(devicePixelRatio,1.35,2.25),Math.sqrt(pixels/(width*height)));
  if(quality!==scale){
   renderer.setSize(Math.round(width*scale),Math.round(height*scale),false);
   quality=scale;
  }
  camera.position.setFromSphericalCoords(80,Math.PI/2-tilt,yaw);
  camera.lookAt(0,0,0);
  camera.updateMatrixWorld();
  // Los intervalos se miden en coordenadas de cámara. Así ninguna
  // planta tapa a otra al girar, incluso mirando desde arriba.
  const box=new T.Box3(),vertex=new T.Vector3();
  const wide=width>height*1.28;
  let bottom,top;
  for(const i of [1,0,2]){
   const {corners,group}=floors[i];
   group.visible=floor<0||i===floor;
   if(!group.visible)continue;
   const bounds=new T.Box3();
   for(const corner of corners)bounds.expandByPoint(vertex.copy(corner).applyMatrix4(camera.matrixWorldInverse));
   vertex.set(0,0,0);
   if(floor<0){
    if(i===1){bottom=bounds.min.y;top=bounds.max.y}
    const dx=wide?(i-1)*Math.min(10,4*width/height):0;
    const dy=i===1?0:i===0?bottom-bounds.max.y-1.15:top-bounds.min.y+1.15;
    vertex.set(dx-(bounds.max.x+bounds.min.x)*.5,dy,0).multiplyScalar(spread);
   }
   group.position.copy(vertex).applyQuaternion(camera.quaternion);
   box.union(bounds.translate(vertex));
  }
  const size=box.getSize(new T.Vector3());
  box.getCenter(center);
  const unit=Math.max(size.x/width,size.y/height)*1.045/zoom;
  camera.left=center.x-(width/2+offsetX)*unit;
  camera.right=camera.left+width*unit;
  camera.bottom=center.y-(height/2-offsetY)*unit;
  camera.top=camera.bottom+height*unit;
  camera.updateProjectionMatrix();
  for(const {mesh} of floors)mesh.material.uniforms.draft.value=moving&&compact;
  renderer.render(scene,camera);
 }
 function requestDraw(){
  if(!frame)frame=requestAnimationFrame(draw);
 }
 function interact(){
  tip.hidden=true;
  clearTimeout(settle);
  settle=setTimeout(()=>{settle=null;requestDraw()},compact?380:220);
  requestDraw();
 }
 function pose(){
  zoom=1;offsetX=offsetY=0;
  overhead.setAttribute('aria-pressed','false');
  yaw=width<height&&floor===1?1.29:floor<0?.34:.37;
  tilt=floor<0?(width>height?.43:.64):width>height?.84:1.01;
 }
 function show(index,animate=true){
  const previous=floor,oldTilt=tilt;
  floor=index;
  dialog.dataset.level=String(floor);
  levels.forEach(button=>button.setAttribute('aria-pressed',+button.dataset.floor===floor));
  if(index!==previous||!animate)pose();
  transition=null;
  spread=1;
  if(index<0&&previous>=0&&animate&&!reduced.matches){
   transition={from:0,to:1,start:performance.now(),tilt:oldTilt,endTilt:tilt};
  }
  populate();
  requestDraw();
 }
 for(const button of levels)on(button,'click',()=>show(+button.dataset.floor));
 function stopTransition(){
  if(transition){tilt=transition.endTilt;transition=null;spread=1}
 }
 on(overhead,'click',()=>{
  stopTransition();
  const enable=overhead.getAttribute('aria-pressed')!=='true';
  pose();
  if(enable){
   overhead.setAttribute('aria-pressed','true');
   tilt=Math.PI/2-.0001;
   yaw=width<height&&floor===1?Math.PI/2:0;
  }
  interact();
 });
 function magnify(factor,clientX,clientY){
  if(factor===0){stopTransition();pose()}
  else{
   const previous=zoom;
   zoom=clamp(zoom*factor,.75,4);
   // Mantener el punto bajo el puntero o el centro de la pinza.
   const rect=canvas.getBoundingClientRect();
   const x=clientX==null?0:clientX-rect.left-width/2;
   const y=clientY==null?0:clientY-rect.top-height/2;
   pan((offsetX-x)*(zoom/previous-1),(offsetY-y)*(zoom/previous-1));
  }
  interact();
 }
 for(const button of dialog.querySelectorAll('[data-zoom]')){
  on(button,'click',()=>magnify({in:1.2,out:1/1.2,reset:0}[button.dataset.zoom]));
 }
 function rotate(dx,dy){
  overhead.setAttribute('aria-pressed','false');
  yaw-=dx*.009;
  tilt=clamp(tilt+dy*.007,.11,1.55);
  interact();
 }
 on(canvas,'keydown',e=>{
  if(e.key==='PageUp'||e.key==='PageDown'){
   e.preventDefault();
   const i=rooms.findIndex(r=>r.userData.key===dialog.dataset.room);
   choose(rooms[i<0?0:(i+(e.key==='PageUp'?-1:1)+rooms.length)%rooms.length]);
   return;
  }
  if(e.shiftKey&&e.key.startsWith('Arrow')){
   e.preventDefault();
   pan(({ArrowLeft:-32,ArrowRight:32})[e.key]||0,({ArrowUp:-32,ArrowDown:32})[e.key]||0);
   return;
  }
  const action={
   ArrowLeft:()=>rotate(-12,0),ArrowRight:()=>rotate(12,0),
   ArrowUp:()=>rotate(0,14),ArrowDown:()=>rotate(0,-14),
   '+':()=>magnify(1.2),'=':()=>magnify(1.2),'-':()=>magnify(1/1.2),Home:()=>magnify(0)
  }[e.key];
  if(action){e.preventDefault();stopTransition();action()}
 });
 on(canvas,'wheel',e=>{e.preventDefault();magnify(Math.exp(-clamp(e.deltaY,-100,100)*.002),e.clientX,e.clientY)});
 function pan(dx,dy){
  const limit=Math.max(.26,(zoom-.55)*.5);
  offsetX=clamp(offsetX+dx,-width*limit,width*limit);
  offsetY=clamp(offsetY+dy,-height*limit,height*limit);
  interact();
 }
 on(canvas,'pointerdown',e=>{
  if(e.button!==0)return;
  canvas.setPointerCapture(e.pointerId);
  moved=fingers.size>0;
  fingers.set(e.pointerId,e);
  stopTransition();
 });
 on(canvas,'pointerleave',e=>{if(e.pointerType==='mouse'){tip.hidden=true;highlight(rooms.find(r=>r.userData.key===dialog.dataset.room))}});
 on(canvas,'pointermove',e=>{
  const old=fingers.get(e.pointerId);
  if(!old){
   if(e.pointerType==='mouse'&&!fingers.size)pick(e.clientX,e.clientY);
   return;
  }
  const dx=e.clientX-old.clientX,dy=e.clientY-old.clientY;
  if(!moved&&Math.hypot(dx,dy)<4)return;
  moved=true;
  const other=[...fingers.values()].find(p=>p.pointerId!==e.pointerId);
  if(other||e.shiftKey||overhead.getAttribute('aria-pressed')==='true'){
   if(other){
    const distance=p=>Math.max(1,Math.hypot(p.clientX-other.clientX,p.clientY-other.clientY));
    magnify(distance(e)/distance(old),(old.clientX+other.clientX)/2,(old.clientY+other.clientY)/2);
   }
   pan(dx/(other?2:1),dy/(other?2:1));
  }else rotate(dx,dy);
  fingers.set(e.pointerId,e);
 });
 function end(e){
  if(!fingers.delete(e.pointerId))return;
  if(e.type==='pointerup'&&!moved)pick(e.clientX,e.clientY,true);
  requestDraw();
 }
 for(const type of ['pointerup','pointercancel','lostpointercapture'])on(canvas,type,end);
 on(document,'visibilitychange',requestDraw);
 const resize=new ResizeObserver(()=>{
  width=space.clientWidth;height=space.clientHeight;quality=null;
  requestDraw();
 });
 resize.observe(space);
 show(startLevel,false);
 for(const [i,entry] of floors.entries())lighting(entry.mesh,villa,i,requestDraw);
 choose(rooms.find(r=>r.userData.key===startRoom));
 return ()=>{
  clearTimeout(settle);
  cancelAnimationFrame(frame);
  resize.disconnect();
  tip.hidden=true;
  action.hidden=true;
  events.abort();
  scene.traverse(object=>{
   object.geometry?.dispose();
   object.material?.map?.dispose();
   object.material?.dispose();
  });
  renderer.dispose();
 };
}
