import * as T from '../vendor/three.module.min.js';
import {furnish} from './furniture.js?v=11';
import {batch} from './finishes.js';

// Las tres series están a 1:100 (72 pt/pulgada). X y Z siguen la lámina,
// Y es la altura. Cortamos la maqueta a media altura para ver las estancias.
const unit=72/2.54, cut=1.48, gold=0xb08d57, plaster=0xf8f6f1;
const square=(x,z,r,b)=>[x,z,r,z,r,b,x,b];
const outline=p=>p.length===4?square(...p):p;
const exterior=new Set(['terrace','porch','patio','pool']);
// En metros y con el origen de la baja. Ambas vistas usan las mismas
// once piezas de vaso, agua, coronación y escalera, en el mismo orden.
export function buildPool(coords,X,Z,box){
 const [a,b,c,d]=coords,x=X(a),z=Z(b),w=X(c)-x,h=Z(d)-z;
 const cx=x+w/2,cz=z+h/2;
 box(cx,cz,w+.32,h+.32,-.28,.245,0xe9ded0,'stone');
 box(cx,cz,w,h,-.035,.039,0x4a939a,'water');
 for(const sign of [-1,1]){
  box(cx,cz+sign*(h/2+.065),w+.28,.135,-.035,.072,plaster,'stone');
  box(cx+sign*(w/2+.065),cz,.135,h,-.035,.072,plaster,'stone');
 }
 for(let j=0;j<5;j++){
  box(x+.13+j*.26,z+h-.40,.25,.79,.005,.004,[0xb7d8d0,0xa7cfc6,0x99c3bd,0x85b6b5,0x74a9aa][j],'water');
 }
}

export function buildFloor(plan,index,villa){
 const group=new T.Group(),solid=batch(group),glass=batch(group,true);
 const X=x=>(x-plan.origin[0])/unit,Z=z=>(z-plan.origin[1])/unit;
 const shape=coords=>{
  const points=[],p=outline(coords);
  for(let i=0;i<p.length;i+=2)points.push(new T.Vector2(X(p[i]),-Z(p[i+1])));
  return new T.Shape(points);
 };
 const slab=(path,base,depth,color,finish)=>{
  const geom=new T.ExtrudeGeometry(path,{bevelEnabled:false,depth});
  solid.add(geom.rotateX(-Math.PI/2).translate(0,base,0),color,finish);
 };
 const footprint=shape(plan.slab);
 if(index>0)footprint.holes.push(shape(plan.stair));
 slab(footprint,-.25,.04,plaster);
 slab(footprint,-.192,.182,plaster);
 slab(footprint,-.21,.018,gold);
 function coat(path,y,color,finish){
  solid.add(new T.ShapeGeometry(path).rotateX(-Math.PI/2).translate(0,y,0),color,finish);
 }
 if(index===2)coat(footprint,0,0xd9b483,'parquet');
 else coat(footprint,0,0xe6ded0,'tile');
 const box=solid.box;
 function segment(a,b,c,d,type){
  const x=(X(a)+X(c))/2,z=(Z(b)+Z(d))/2;
  const alongX=b===d,len=Math.hypot(a-c,b-d)/unit;
  const beam=(width,base,height,color,draw=box,cap=0,finish)=>{
   draw(x,z,alongX?len+cap:width,alongX?width:len+cap,base,height,color,finish);
  };
  if(type==='rail'||type==='glass'){
   const h=type==='rail'?.83:cut;
   beam(.045,0,h,0x94b6c1,glass.box);
   beam(.054,h,.032,type==='rail'?gold:0x443c35,box,0,'metal');
   beam(.09,0,.045,0x514b44,box,0,'metal');
   // Cortinas recogidas en los extremos de las cristaleras de los dormitorios.
   if(type==='glass'&&index===2&&len>2.3){
    const inside=(alongX?(Z(b)>0?-1:1):(X(a)>0?-1:1))*.125;
    for(const side of [-1,1])for(let i=0;i<6;i++){
     const v=side*(len/2-.055-.044*i),fold=inside+(i%2)*.022;
     const g=new T.CylinderGeometry(.035,.047,cut-.03,9);
     solid.add(g.translate(x+(alongX?v:fold),cut/2,z+(alongX?fold:v)),0xf6f1e8,'fabric');
    }
   }
   const bays=Math.ceil(len/1.45);
   for(let j=0;j<=bays;j++){
    const offset=len*(j/bays-.5);
    box(x+(alongX?offset:0),z+(alongX?0:offset),.039,.039,0,h,0x413b35,'metal');
   }
  }else{
   const width=type==='shell'?.23:.125;
   beam(width,0,cut,plaster,box,width,'wall');
   beam(width+.015,0,.066,0xc8b8a5,box,width);
   beam(width+.006,cut,.018,type==='shell'?0xc29e67:0xeee5d9,box,width,'metal');
  }
 }
 for(const type of ['shell','walls','glass','rail']){
  for(const p of plan[type]||[])for(let i=0;i<p.length-2;i+=2)segment(...p.slice(i,i+4),type);
 }
 // Los porches y patios se prolongan sobre losas independientes.
 for(const p of plan.paving||[])slab(shape(p),-.22,.216,0xdbcdb8,'paving');
 function roomTarget(name,area,path){
  const pick=new T.Mesh(new T.ShapeGeometry(path).rotateX(-Math.PI/2),
   new T.MeshBasicMaterial({color:gold,transparent:true,opacity:.23,depthWrite:false,side:T.DoubleSide}));
  pick.position.y=.024;pick.visible=false;
  pick.userData={name,area,index};
  group.add(pick);
  return pick;
 }
 const rooms=plan.rooms.map(([name,area,...coords])=>{
  const path=shape(coords);
  if(name==='pool'){
   buildPool(coords,X,Z,box);
  }else if(exterior.has(name)){
   slab(path,-.225,.225,0xe3d6c4,'paving');
  }else if(index===2&&(name==='bath'||name==='wc')){
   coat(path,.003,0xe9e1d6,'tile');
  }
  return roomTarget(name,area,path);
 });
 if(plan.court)rooms.push(roomTarget('patio',null,shape(plan.court)));
 // Dos tramos y descansillo. En primera se mira por el hueco hacia abajo.
 const [a,b,c,d]=plan.stair,vertical=d-b>c-a;
 const width=vertical?X(c)-X(a):Z(d)-Z(b),run=vertical?Z(d)-Z(b):X(c)-X(a);
 const landing=Math.min(width/2,run*.32),step=(run-landing)/8;
 const base=index===2?-.25:0;
 const rise=index===2?.25:cut;
 function tread(side,distance,w,length,y,h,color){
  if(vertical)box(X(a)+side,Z(b)+distance,w,length,base+y,h,color,'oak');
  else box(X(c)-distance,Z(b)+side,length,w,base+y,h,color,'oak');
 }
 tread(width/2,run-landing/2,width,landing,0,rise/2,0xe5cba7);
 for(let j=0;j<8;j++){
  const distance=step*(j+.5);
  for(let side=0;side<2;side++){
   const h=(side?16-j:j+1)*rise/16;
   tread(width*(side?.75:.25),distance,width/2-.022,step,0,h,0xf0d9b8);
   tread(width*(side?.75:.25),distance-step*.44,width/2-.022,.025,h,.009,0x856949);
  }
 }
 // Amueblamiento orientativo del salón de ocio, según las vistas 012.
 const media=index!==0?[]:villa==='4'?
  [['sofa',455,192],['sofa',513,247,1],['coffee',455,248,1],['chair',400,244,3],['chair',400,275,3]]:
  villa==='5'?[['sofa',537,338],['sofa',591,391,1],['coffee',537,392,1],['chair',483,398,3]]:[];
 const terrace=villa==='4'&&index===2?[['chair',492,281,1],['coffee',467,318,1]]:[];
 for(const [kind,x,z,angle=0,length] of [...plan.furniture,...media,...terrace]){
  furnish(kind,X(x),Z(z),angle,length,box,solid.add,{plan,index,villa});
 }
 // Pareja de cuadros de la suite en las vistas de las villas 5 y 8.
 if(index===2&&villa!=='4'){
  const alongX=villa==='5';
  for(const side of [-1,1]){
   const canvas=(depth,edge,height,color)=>{
    const x=alongX?X(345)+side*.34:X(287)+depth;
    const z=alongX?Z(490)-depth:Z(371)+side*.34;
    box(x,z,alongX?edge:.014,alongX?.014:edge,1.22-height/2,height,color);
   };
   canvas(.13,.595,.464,0xb6a592);
   canvas(.145,.57,.44,0xfffdf5);
   canvas(.159,.48,.363,alongX?0xdbae41:0x813f34);
  }
 }
 // Jardineras de cerámica en las zonas exteriores, a escala de la losa.
 const pots={
  '4':[[[222,136],[270,411]],[[543,396],[542,192],[380,195],[348,281]],[[390,392],[537,204],[391,306]]],
  '5':[[],[[264,222],[260,309],[480,321],[548,267],[621,453]],[[570,306],[457,471],[394,475]]],
  '8':[[[218,189],[218,350],[448,259]],[[252,439],[412,438],[505,289],[475,271]],[[426,358],[477,414]]]
 };
 for(const [x,z] of pots[villa][index])plant(X(x),Z(z),solid.add);
 const mesh=solid.finish();
 glass.finish();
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
 return {group,rooms,corners,mesh};
}

// Hojas de distinta curvatura con nervio central y dos caras.
function plant(x,z,add){
 add(new T.CylinderGeometry(.22,.155,.4,18).translate(x,.2,z),0x9b8771,'ceramic');
 add(new T.CylinderGeometry(.2,.2,.012,18).translate(x,.4,z),0x493b2c);
 for(let j=0;j<24;j++){
  const a=2.4*j+x,h=.51+.63*(j%7)/6,w=.56-h*.29;
  const g=new T.PlaneGeometry(1,1,2,7);
  const p=g.attributes.position;
  for(let i=0;i<p.count;i++){
   const t=.5+p.getY(i),v=p.getX(i);
   const r=w*t*t,dy=h*t-.3*t*t*t;
   p.setXYZ(i,v*.223*Math.sin(Math.PI*t),dy+Math.abs(v)*.038,r);
  }
  g.computeVertexNormals();
  g.rotateY(a).translate(x,.4,z);
  const ix=Array.from(g.index.array);
  g.setIndex(ix.concat(ix.slice().reverse()));
  add(g,[0x3e5a2f,0x6e8439,0x32482a,0x7d9251][j%4],'leaf');
 }
}
