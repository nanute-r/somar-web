import * as T from '../vendor/three.module.min.js';
import {buildFloor} from './model.js';

const clamp=(x,min,max)=>Math.max(min,Math.min(max,x));
const reduced=matchMedia('(prefers-reduced-motion:reduce)');

export function mount(dialog,data,gl){
 const find=q=>dialog.querySelector(q);
 const canvas=gl.canvas,space=canvas.parentElement,range=find('input'),menu=find('select');
 const levels=[...dialog.querySelectorAll('[data-floor]')];
 const renderer=new T.WebGLRenderer({canvas,context:gl,alpha:true,antialias:true});
 const camera=new T.OrthographicCamera(-1,1,1,-1,.1,240),scene=new T.Scene();
 const floors=data.map(buildFloor);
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
 const renders={'1-living-1':'006','2-main-1':'008'};
 if(dialog.dataset.villa==='8')renders['1-porch-2']='000';
 else renders['1-terrace-1']='000';
 if(dialog.dataset.villa==='4')renders['2-bath-2']='010';
 const tip=find('.studio-tip');
 tip.hidden=true;
 const names=find(':scope > template').content,lang=document.documentElement.lang;
 const label=key=>names.querySelector('[data-room="'+key+'"] [lang="'+lang+'"]').textContent;
 const units=new Intl.NumberFormat(lang,{minimumFractionDigits:2,maximumFractionDigits:2});
 let selected,rooms=[],floor=1,frame=0,zoom,yaw,tilt,spread=0,transition;
 let width=space.clientWidth,height=space.clientHeight;
 const fingers=new Map();
 let moved=false,offsetX=0,offsetY=0,quality,settle;
 function highlight(room){
  tip.hidden=true;
  if(selected===room)return;
  if(selected)selected.visible=false;
  selected=room;
  if(room)room.visible=true;
  menu.selectedIndex=rooms.indexOf(room)+1;
  requestDraw();
 }
 function choose(room){
  highlight(room);
  const key=room?.userData.key||'';
  dialog.dataset.room=key;
  action.hidden=!room;
  action.querySelector('[role=status]').textContent=room?menu.selectedOptions[0].textContent:'';
  const render=renders[key];
  image.hidden=!render;
  image.dataset.image=render?'r'+dialog.dataset.villa+'-'+render:'';
 }
 function populate(){
  choose(null);
  rooms=floors.flatMap((entry,i)=>floor<0||i===floor?entry.rooms:[]);
  menu.replaceChildren(new Option(label('choose')));
  for(const room of rooms){
   const {name,index}=room.userData;
   const area=name==='pool'?Number(dialog.dataset.pool.replace(',','.')):room.userData.area;
   const prefix=floor<0?levels[index+1].querySelector('[lang="'+lang+'"]').textContent+' · ':'';
   const measure=area==null?'':' · '+units.format(area)+' m²';
   menu.add(new Option(prefix+label(name)+measure));
  }
  menu.selectedIndex=0;
 }
 function pick(clientX,clientY,commit=false){
  const rect=canvas.getBoundingClientRect();
  pointer.set(2*(clientX-rect.left)/width-1,1-2*(clientY-rect.top)/height);
  ray.setFromCamera(pointer,camera);
  const hit=ray.intersectObjects(rooms,false)[0];
  if(commit){choose(hit?.object);return}
  highlight(hit?.object);
  if(!hit)return;
  tip.textContent=menu.selectedOptions[0].textContent;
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
  canvas.classList.toggle('moving',moving);
  const scale=Math.min(devicePixelRatio,moving?1:1.65,Math.sqrt((moving?310000:1850000)/(width*height)));
  if(quality!==scale){
   renderer.setSize(Math.round(width*scale),Math.round(height*scale),false);
   quality=scale;
  }
  camera.position.setFromSphericalCoords(80,Math.PI/2-tilt,yaw);
  camera.lookAt(0,0,0);
  camera.updateMatrixWorld();
  const box=new T.Box3(),vertex=new T.Vector3();
  for(const [i,{corners,group}] of floors.entries()){
   group.visible=floor<0||i===floor;
   if(!group.visible)continue;
   group.position.y=(i-1)*spread;
   group.position.x=(i-1)*spread*.32;
   for(const corner of corners)box.expandByPoint(vertex.copy(corner).add(group.position).applyMatrix4(camera.matrixWorldInverse));
  }
  const size=box.getSize(new T.Vector3());
  box.getCenter(center);
  const unit=Math.max(size.x/width,size.y/height)*1.045/zoom;
  camera.left=center.x-(width/2+offsetX)*unit;
  camera.right=camera.left+width*unit;
  camera.bottom=center.y-(height/2-offsetY)*unit;
  camera.top=camera.bottom+height*unit;
  camera.updateProjectionMatrix();
  renderer.render(scene,camera);
 }
 function requestDraw(){
  if(!frame)frame=requestAnimationFrame(draw);
 }
 function interact(){
  tip.hidden=true;
  clearTimeout(settle);
  settle=setTimeout(()=>{settle=null;requestDraw()},125);
  requestDraw();
 }
 function pose(){
  zoom=1;offsetX=offsetY=0;
  yaw=width<height&&floor===1?1.29:floor<0?.61:.37;
  tilt=floor<0?.38:width>height?.79:.98;
 }
 function show(index,animate=true){
  const previous=floor,oldTilt=tilt;
  floor=index;
  dialog.dataset.level=String(floor);
  levels.forEach(button=>button.setAttribute('aria-pressed',+button.dataset.floor===floor));
  if(index!==previous||!animate)pose();
  range.value=index<0?76:0;
  const distance=index<0?2.2+range.valueAsNumber*.085:0;
  transition=null;
  if(index<0&&animate&&!reduced.matches){
   transition={from:spread,to:distance,start:performance.now(),tilt:oldTilt,endTilt:tilt};
  }else spread=distance;
  populate();
  requestDraw();
 }
 for(const button of levels)on(button,'click',()=>show(+button.dataset.floor));
 on(range,'input',()=>{
  const value=range.valueAsNumber;
  if(floor>=0)show(-1,false);
  range.value=value;
  transition=null;
  spread=2.2+value*.085;
  interact();
 });
 on(menu,'change',()=>highlight(rooms[menu.selectedIndex-1]));
 function magnify(factor){
  if(factor===0)pose();
  else zoom=clamp(zoom*factor,.65,3.5);
  interact();
 }
 for(const button of dialog.querySelectorAll('[data-zoom]')){
  on(button,'click',()=>magnify({in:1.2,out:1/1.2,reset:0}[button.dataset.zoom]));
 }
 function rotate(dx,dy){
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
  const action={
   ArrowLeft:()=>rotate(-12,0),ArrowRight:()=>rotate(12,0),
   ArrowUp:()=>rotate(0,14),ArrowDown:()=>rotate(0,-14),
   '+':()=>magnify(1.2),'=':()=>magnify(1.2),'-':()=>magnify(1/1.2),Home:()=>magnify(0)
  }[e.key];
  if(action){e.preventDefault();transition=null;action()}
 });
 on(canvas,'wheel',e=>{e.preventDefault();magnify(Math.exp(-clamp(e.deltaY,-100,100)*.002))});
 on(canvas,'pointerdown',e=>{
  if(e.button!==0)return;
  canvas.setPointerCapture(e.pointerId);
  moved=fingers.size>0;
  fingers.set(e.pointerId,e);
  transition=null;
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
  if(other||e.shiftKey){
   if(other){
    const distance=p=>Math.max(1,Math.hypot(p.clientX-other.clientX,p.clientY-other.clientY));
    magnify(distance(e)/distance(old));
   }
   offsetX=clamp(offsetX+dx/(other?2:1),-width*.65,width*.65);
   offsetY=clamp(offsetY+dy/(other?2:1),-height*.65,height*.65);
   requestDraw();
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
  menu.replaceChildren();
 };
}
