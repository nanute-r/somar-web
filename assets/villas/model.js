import * as T from '../vendor/three.module.min.js';
import {furnish} from './furniture.js';

// Las tres series están a 1:100 (72 pt/pulgada). X y Z siguen la lámina,
// Y es la altura. Cortamos la maqueta a media altura para ver las estancias.
const unit=72/2.54, cut=1.48, gold=0xb08d57, plaster=0xfffcf5;
const square=(x,z,r,b)=>[x,z,r,z,r,b,x,b];
const outline=p=>p.length===4?square(...p):p;
const exterior=new Set(['terrace','porch','patio','pool']);
const cube=new T.BoxGeometry().toNonIndexed();

// Luz del estudio fija en el edificio. Se agrupan sólidos y cristales para
// que cada planta requiera pocas llamadas de dibujo incluso al separarlas.
function batch(group,opacity=1){
 const vertices=[],colors=[];
 function add(geometry,color){
  const {position:p,normal:n}=geometry.attributes,c=new T.Color(color);
  for(let i=0;i<p.count;i++){
   const y=p.getY(i);
   const light=(.68+.32*n.getY(i)-.14*n.getX(i)-.06*n.getZ(i))*(.78+.22*Math.min(1,Math.max(0,y*1.65)));
   vertices.push(p.getX(i),y,p.getZ(i));
   colors.push(c.r*light,c.g*light,c.b*light);
  }
  geometry.dispose();
 }
 function box(x,z,w,d,base,h,color){
  add(cube.clone().scale(w,h,d).translate(x,base+h/2,z),color);
 }
 function finish(){
  if(!vertices.length)return;
  const geometry=new T.BufferGeometry();
  geometry.setAttribute('position',new T.Float32BufferAttribute(vertices,3));
  geometry.setAttribute('color',new T.Float32BufferAttribute(colors,3));
  const material=new T.MeshBasicMaterial({vertexColors:true,transparent:opacity<1,opacity,depthWrite:opacity===1});
  group.add(new T.Mesh(geometry,material));
 }
 return {box,add,finish};
}

// Sombras de contacto y juntas de roble horneadas una vez en coordenadas
// del plano. La iluminación y la textura no se recalculan al orbitar.
function flooring(bounds){
 const tile=document.createElement('canvas'),size=1024;
 tile.width=tile.height=size;
 const ctx=tile.getContext('2d');
 const start=bounds.min,span=Math.max(bounds.max.x-start.x,bounds.max.z-start.z);
 const k=size/span;
 ctx.scale(k,k);ctx.translate(-start.x,-start.z);
 for(let i=0;i*.18<span;i++){
  const x=start.x+i*.18;
  ctx.fillStyle=['#e4d1b7','#ecdac2','#e9d5b9','#e7d4bc','#edded0'][i%5];
  ctx.fillRect(x,start.z,.19,span);
  ctx.fillStyle='rgba(118,86,53,.19)';
  for(let z=start.z+(i*.73)%2.1;z<start.z+span;z+=2.1)ctx.fillRect(x,z,.18,.01);
 }
 function shade(x,z,w,d,h){
  ctx.shadowBlur=k*Math.min(.20,h*.2);
  ctx.shadowOffsetX=k*h*.13;ctx.shadowOffsetY=k*h*.19;
  ctx.shadowColor='rgba(57,40,23,.30)';
  ctx.fillStyle='rgba(76,55,38,.87)';
  ctx.fillRect(x-w/2,z-d/2,w,d);
  ctx.shadowOffsetX=ctx.shadowOffsetY=0;
  ctx.shadowBlur=k*.29;ctx.fillRect(x-w/2,z-d/2,w,d);
 }
 function finish(mesh){
  const tex=new T.CanvasTexture(tile);
  tex.colorSpace=T.SRGBColorSpace;
  const {position:p,uv}=mesh.geometry.attributes;
  for(let i=0;i<p.count;i++)uv.setXY(i,(p.getX(i)-start.x)/span,1-(p.getZ(i)-start.z)/span);
  mesh.material.map=tex;
 }
 return {shade,finish};
}

export function buildFloor(plan,index){
 const group=new T.Group(),solid=batch(group),glass=batch(group,.30);
 const X=x=>(x-plan.origin[0])/unit,Z=z=>(z-plan.origin[1])/unit;
 const shape=coords=>{
  const points=[],p=outline(coords);
  for(let i=0;i<p.length;i+=2)points.push(new T.Vector2(X(p[i]),-Z(p[i+1])));
  return new T.Shape(points);
 };
 const slab=(path,base,depth,color)=>{
  const geom=new T.ExtrudeGeometry(path,{bevelEnabled:false,depth});
  solid.add(geom.rotateX(-Math.PI/2).translate(0,base,0),color);
 };
 const footprint=shape(plan.slab);
 if(index>0)footprint.holes.push(shape(plan.stair));
 slab(footprint,-.25,.04,plaster);
 slab(footprint,-.192,.182,plaster);
 slab(footprint,-.21,.018,gold);
 const surface=new T.Mesh(new T.ShapeGeometry(footprint).rotateX(-Math.PI/2),new T.MeshBasicMaterial());
 group.add(surface);
 const ground=flooring(new T.Box3().setFromObject(surface));
 const box=solid.box;
 function segment(a,b,c,d,type){
  const x=(X(a)+X(c))/2,z=(Z(b)+Z(d))/2;
  const alongX=b===d,len=Math.hypot(a-c,b-d)/unit;
  const beam=(width,base,height,color,draw=box,cap=0)=>{
   draw(x,z,alongX?len+cap:width,alongX?width:len+cap,base,height,color);
  };
  if(type==='rail'||type==='glass'){
   const h=type==='rail'?.83:cut;
   beam(.045,0,h,0x94b6c1,glass.box);
   beam(.052,h,.034,gold);
   beam(.09,0,.045,0x958879);
   const bays=Math.ceil(len/1.45);
   for(let j=0;j<=bays;j++){
    const offset=len*(j/bays-.5);
    box(x+(alongX?offset:0),z+(alongX?0:offset),.046,.046,0,h,0x887356);
   }
  }else{
   const width=type==='shell'?.23:.125;
   ground.shade(x,z,alongX?len:width,alongX?width:len,cut);
   beam(width,0,cut,plaster,box,width);
   beam(width+.004,cut,.018,type==='shell'?gold:0xd5be98,box,width);
  }
 }
 for(const type of ['shell','walls','glass','rail']){
  for(const p of plan[type]||[])for(let i=0;i<p.length-2;i+=2)segment(...p.slice(i,i+4),type);
 }
 // Los porches y patios se prolongan sobre losas independientes.
 for(const p of plan.paving||[])slab(shape(p),-.22,.216,0xebe4d7);
 const rooms=plan.rooms.map(([name,area,...coords])=>{
  const path=shape(coords);
  if(name==='pool'){
   const [a,b,c,d]=coords,x=X(a),z=Z(b),w=X(c)-x,h=Z(d)-z;
   const cx=x+w/2,cz=z+h/2;
   box(cx,cz,w+.30,h+.30,-.28,.24,plaster);
   box(cx,cz,w,h,-.04,.042,0x94b4bb);
   for(let j=0;j<5;j++)box(x+.13+j*.26,z+h-.40,.244,.79,.003,.01,0xc1d5d6);
   for(let j=0;j<3;j++)box(cx,cz+(j-1)*.41,w-.09,.012,.003,.006,0xbad1d4);
  }else if(exterior.has(name)){
   slab(path,-.225,.225,0xf4ecde);
  }
  const pick=new T.Mesh(new T.ShapeGeometry(path).rotateX(-Math.PI/2),
   new T.MeshBasicMaterial({color:gold,transparent:true,opacity:.42,depthWrite:false,side:T.DoubleSide}));
  pick.position.y=.024;pick.visible=false;
  pick.userData={name,area,index};
  group.add(pick);
  return pick;
 });
 // Dos tramos y descansillo. En primera se mira por el hueco hacia abajo.
 const [a,b,c,d]=plan.stair,vertical=d-b>c-a;
 const width=vertical?X(c)-X(a):Z(d)-Z(b),run=vertical?Z(d)-Z(b):X(c)-X(a);
 const landing=Math.min(width/2,run*.32),step=(run-landing)/8;
 const base=index===2?-cut:0;
 function tread(side,distance,w,length,y,h,color){
  if(vertical)box(X(a)+side,Z(b)+distance,w,length,base+y,h,color);
  else box(X(c)-distance,Z(b)+side,length,w,base+y,h,color);
 }
 tread(width/2,run-landing/2,width,landing,0,cut/2,0xe5cba7);
 for(let j=0;j<8;j++){
  const distance=step*(j+.5);
  for(let side=0;side<2;side++){
   const h=(side?16-j:j+1)*cut/16;
   tread(width*(side?.75:.25),distance,width/2-.022,step,0,h,0xf0d9b8);
   tread(width*(side?.75:.25),distance-step*.44,width/2-.022,.02,h,.008,gold);
  }
 }
 for(const [kind,x,z,angle=0,length] of plan.furniture){
  furnish(kind,X(x),Z(z),angle,length,box,ground.shade);
 }
 ground.finish(surface);
 solid.finish();glass.finish();
 // El encuadre de una planta en L sigue su contorno real. Un rectángulo
 // incluiría esquinas vacías y reduciría la escala, sobre todo en móvil.
 const corners=[];
 function addCorners(p,height){
  for(let i=0;i<p.length;i+=2){
   const x=X(p[i]),z=Z(p[i+1]);
   corners.push(new T.Vector3(x,-.25,z),new T.Vector3(x,height,z));
  }
 }
 addCorners(plan.slab,cut);
 for(const p of plan.paving||[])addCorners(outline(p),0);
 for(const [name,,...p] of plan.rooms)if(exterior.has(name))addCorners(outline(p),name==='pool'?0:.88);
 return {group,rooms,corners};
}
