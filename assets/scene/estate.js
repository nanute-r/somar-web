/* Maqueta de implantación. Cada contorno, cada cuerpo edificado y el área
   de pulsación correspondiente se derivan del mismo trazado en Python. */
import {mesh,seed,GLASS,WOOD,GRASS,PATH} from './mesh.js';
import {shrub} from './garden.js';

const chalk=0xf4f1e9,cream=0xe7ded2,stone=0xc6bba8,oak=0xc0a174;
const {cos,sin,PI}=Math;
const rotation=20.5*PI/180;

// Huellas en el mismo sistema que el plano. Un giro alrededor del eje vertical.
function block(m,x,z,w,d,y,h,color,material=0,angle=rotation){
 const base=m.solid.length;
 m.box(0,y,0,w,y+h,d,color,material);
 const c=cos(angle),s=sin(angle);
 for(let i=base;i<m.solid.length;i+=10){
  const [u,v,n,r]=[m.solid[i],m.solid[i+2],m.solid[i+3],m.solid[i+5]];
  m.solid[i]=x+c*u-s*v;m.solid[i+2]=z+s*u+c*v;
  m.solid[i+3]=c*n-s*r;m.solid[i+5]=s*n+c*r;
 }
}
function strip(m,a,b,w,h,color){
 const x=b[0]-a[0],z=b[1]-a[1],length=Math.hypot(x,z);
 if(!length)return;
 const dx=w*.5*z/length,dz=w*.5*x/length;
 m.face([a[0]+dx,h,a[1]-dz],[a[0]-dx,h,a[1]+dz],
        [b[0]-dx,h,b[1]+dz],[b[0]+dx,h,b[1]-dz],color);
}

function edges(poly,visit){
 poly.forEach((a,i)=>visit(a,poly[(i+1)%poly.length]));
}

// Descomposición de los polígonos cóncavos sin tapar los caminos de entrada.
function slab(m,outline,paint){
 const top=outline.map(([x,z])=>[x,.12,z]);
 const turn=(a,b,c)=>(b[0]-a[0])*(c[2]-a[2])-(b[2]-a[2])*(c[0]-a[0]);
 while(top.length>2){
  const found=top.findIndex((p,i)=>{
   const a=top[(i+top.length-1)%top.length],b=top[(i+1)%top.length];
   if(turn(a,p,b)<=0)return false;
   if(top.some(q=>q!==p&&q!==a&&q!==b&&turn(p,b,q)>=0&&turn(b,a,q)>=0&&turn(a,p,q)>=0))return false;
   m.face(a,b,p,null,paint);
   return true;
  });
  if(found<0)break;
  top.splice(found,1);
 }
 edges(outline,(a,b)=>{
  const [x,z]=a,[X,Z]=b;
  m.face([x,-29,z],[x,0,z],[X,0,Z],[X,-29,Z],0x746e60);
  strip(m,a,b,1.86,.29,chalk);
 });
}

function house(m,[x,z,w,d],primary,available){
 const at=(u,v,...args)=>block(m,x+u*cos(rotation)-v*sin(rotation),z+u*sin(rotation)+v*cos(rotation),...args);
 const walls=available?chalk:cream;
 // Dos volúmenes, vuelo de la terraza, peto de cubierta y huecos de fachada.
 at(-3,-2,w+5,d+4,.3,1.1,stone);
 at(0,0,w,d,1.35,13.1,primary?0xcbbfa9:stone);
 at(-.9,-1,w+1.9,d+1.96,14.45,1.84,walls);
 at(w*.09,d-.1,w*.84,.27,1.6,11.4,0x726c63,GLASS);
 at(-.19,d*.12,.25,d*.72,1.7,11.2,0x656259,GLASS);
 for(const u of [.25,.5,.75])at(w*u,d-.08,.53,.43,1.45,11.6,walls);
 if(primary){
  at(w*.17,d*.05,w*.83,d*.75,16.22,12.66,walls);
  at(w*.25,d*.79,w*.71,.44,16.44,10.53,0x77766e,GLASS);
  at(w*.17-.1,d*.28,.35,d*.47,16.45,10.5,0x797c74,GLASS);
  at(w*.17-.56,d*.05-.46,w*.83+1.07,d*.75+1.3,28.8,1.72,walls);
  at(w*.17+1,d*.05+1,w*.83-2,d*.75-2,30.45,.32,available?0xe3e0d8:0xccc8c0);
  at(0,d-.73,w+.2,.52,16.22,2.55,0xb5b6ae);
  at(w*.17,d*.05,w*.77,.83,30.47,1.41,walls);
  at(w-.65,d*.05,.85,d*.75,30.47,1.41,walls);
  for(let i=0;i<11;i++)at(w*(.21+i*.061),d*.81,.95,d*.19,27.7,.92,oak,WOOD);
 }
}

function grove(m,rnd,x,z,scale){
 const r=scale*(.58+.61*rnd());
 m.rod([x,-6,z],[x,1.17*r,z],r*.109,r*.06,0x9a8b73,5);
 shrub(m,rnd,x,.7*r,z,r,1.48*r,rnd()>.5?0xa4a588:0x929478);
}

function landscape(m,rnd){
 function lane(points,level){
  const side=(i,offset)=>{
   const [x,z]=points[i];
   const [x0,z0]=points[Math.max(i-1,0)],[x1,z1]=points[Math.min(i+1,points.length-1)];
   const f=offset/Math.hypot(x1-x0,z1-z0);
   return [x+(z1-z0)*f,level,z-(x1-x0)*f];
  };
  for(let i=1;i<points.length;i++){
   for(const [a,b,color] of [[-18,-15,0xd1d1c4],[-15,15,0x898a82],[15,18,0xd1d1c4]]){
    m.face(side(i-1,b),side(i-1,a),side(i,a),side(i,b),color,PATH);
   }
  }
 }
 const road=[];
 for(let i=-6;i<=44;i++){
  const t=i/44;
  road.push([290+94*t+213*Math.max(t,0)**2.8,560*t]);
 }
 lane(road,-8.81);
 const lower=[];
 for(let i=0;i<=32;i++){
  const t=i/32;
  lower.push([-82+667*t,428+331*t-130*t*t]);
 }
 lane(lower,-8.68);
 const circle=[];
 for(let i=0;i<58;i++)circle.push([666+92*cos(i*2*PI/58),645+92*sin(i*2*PI/58)]);
 circle.push(circle[0]);lane(circle,-8.53);
 // Masas vegetales indicativas en el borde del golf.
 for(let i=0;i<82;i++){
  const left=i<40;
  const z=left?rnd()*463-15:rnd()*477-32;
  const x=left?179-z*.408-rnd()*85:366+.016*z+.00095*(z+65)**2+120*rnd();
  grove(m,rnd,x,z,6+8*rnd());
 }
}

const planting={
  1:[[219,85],[264,142],[195,144]],
  2:[[184,164],[246,257],[274,249]],
  3:[[151,246],[240,331],[301,283]],
  4:[[152,339],[238,421],[285,363]],
  5:[[116,407],[78,458],[148,482]],
  6:[[277,538],[265,494],[306,492]],
  7:[[333,459],[362,555],[317,520]],
  8:[[407,571],[453,520],[506,565]]
};

export function estate(plots,available){
 const m=mesh(),rnd=seed(587);
 const plants=seed(933);
 for(const [id,[outline,,buildings,pool]] of Object.entries(plots)){
  const base=m.solid.length,leaves=m.leaves.length;
  const open=available.includes(+id);
  slab(m,outline,open?0xbdb89d:0x93957d);
  const [x,z,w,d]=buildings[0];
  block(m,x-3,z-4,w+10,d+6,.17,.12,0xd7d3c7,PATH);
  buildings.forEach((part,index)=>house(m,part,!index,open));
  if(pool){
   const [x,z,w,d]=pool;
   block(m,x,z,w,d,.33,.68,chalk);
   block(m,x+.94,z+1.6,w-2.6,d-2.6,1,.22,0x8eaaa8);
  }
  for(const [px,pz] of planting[id]){
   shrub(m,plants,px,.21,pz,4.6,7.6,0x777f5a);
   shrub(m,plants,px-3.8,.21,pz+4.3,3.1,4.6,0x969979);
  }
  // La misma altura mueve de una pieza parcela, edificio, piscina y sombra.
  for(let j=base+9;j<m.solid.length;j+=10)m.solid[j]+=16*id;
  for(let j=leaves+9;j<m.leaves.length;j+=10)m.leaves[j]+=16*id;
 }
 landscape(m,rnd);
 m.box(-600,-17,-410,1050,-9,1010,0x67715f,GRASS);
 return m;
}
