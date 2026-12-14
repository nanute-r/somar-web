import * as T from '../vendor/three.module.min.js';

const {sin,cos,PI}=Math;
const turn=2.399963; // Ángulo áureo entre hojas sucesivas.
function sequence(seed){
 return ()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296);
}

// Una malla por especie. La luminosidad en los vértices simula la
// oclusión en el corazón de las copas y en el arranque de los setos.
function specimen(){
 const positions=[],colors=[],uv=[];
 const rgb=new T.Color();
 let density=1;
 function vertex(p,color,k){
  rgb.set(color);
  positions.push(...p);
  colors.push(rgb.r*k,rgb.g*k,rgb.b*k,density);
  uv.push(p[0]+p[2]*.74,p[1]+p[2]*.92);
 }
 function face(a,b,c,color,k=1,kb=k,kc=k){
  vertex(a,color,k);vertex(b,color,kb);vertex(c,color,kc);
 }
 function strip(a,b,c,d,color,lo,hi){
  face(a,b,c,color,lo,lo,hi);
  face(a,c,d,color,lo,hi,hi);
 }
 function limb(a,b,r,s,wood,n=6){
  const point=(p,r,t)=>[p[0]+r*cos(t),p[1],p[2]+r*sin(t)];
  for(let i=0;i<n;i++){
   const t=2*PI*i/n,u=2*PI*(i+1)/n;
   const light=.8+.18*cos(t*3);
   strip(point(a,r,t),point(a,r,u),point(b,s,u),point(b,s,t),wood,light*.76,light);
  }
 }
 function finish(){
  const g=new T.BufferGeometry();
  g.setAttribute('position',new T.Float32BufferAttribute(positions,3));
  g.setAttribute('color',new T.Float32BufferAttribute(colors,4));
  g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));
  g.computeVertexNormals();
  return g;
 }
 return {face,strip,limb,finish,set density(d){density=d}};
}

// Silueta de las palmeras en r4-002 y r5-004. El pecíolo sigue una
// parábola y las pinnas se abren a cada lado, cayendo hacia la punta.
function phoenix(small){
 const g=specimen(),rnd=sequence(413);
 let trunk=[0,0,0];
 const rings=small?6:16;
 for(let i=1;i<=rings;i++){
  const t=i/rings,p=[.115*t*t,t*5.82,.12*sin(PI*t)];
  g.limb(trunk,p,i===1?.19:.108,.098,i%2?0x9b7756:0xac9169);
  trunk=p;
 }
 const count=small?16:25,steps=small?18:33;
 for(let i=0;i<count;i++){
  const k=i/(count-1),a=turn*i,dx=cos(a),dz=sin(a);
  const len=(.68+1.53*sin(k*PI))*(.84+.3*rnd());
  const shade=(.56+.52*rnd())*(1.17-.4*k);
  const color=k>.92?0xa47e50:k>.62?0x586c33:0x738a45;
  const point=(t,off,h=0)=>{
   const d=t*len,arc=(2.21-1.13*k)*t-(1.03+1.58*k)*t*t;
   return [trunk[0]+d*dx-off*dz,trunk[1]+arc-h,d*dz+off*dx];
  };
  for(let j=0;j<steps;j++){
   const t=j/steps,u=(j+1)/steps;
   if(j%3===0){
    const m=(j+3)/steps;
    const w=.024*(1.08-t)+.029*sin(PI*t),v=.024*(1.08-m)+.029*sin(PI*m);
    g.strip(point(t,-w),point(t,w),point(m,v),point(m,-v),color,shade*(.49+.4*t),shade*(.49+.4*m));
   }
   for(const side of [-1,1]){
    const size=sin(.17+t*2.9)*(.26+.21*rnd());
    const tip=point(t+(.11+.13*rnd())*(1-t),size*side,size*(.29+.84*rnd()));
    g.face(point(t,0),point(u,0),tip,color,shade*.63,shade*.72,shade*(1.12+.44*rnd()));
   }
  }
 }
 return g.finish();
}

// Volúmenes irregulares con borde de hojas. El uso de la misma semilla
// conserva la silueta al cerrar el diálogo o recuperar el contexto.
function crown(g,rnd,x,y,z,r,h,color,small,trim=false){
 g.density=trim?.71:.67;
 const n=small?5:7;
 const ring=(height,radius)=>Array.from({length:n},(_,i)=>{
  const angle=i*2*PI/n;
  const d=radius*r*(.79+.34*rnd());
  return [x+cos(angle)*d,y+h*(height+.13*rnd()),z+sin(angle)*d];
 });
 const bottom=ring(0,trim?.95:.65),belt=ring(trim?.66:.47,1),top=ring(.86,trim?.94:.71);
 for(let i=0;i<n;i++){
  const j=(i+1)%n,f=.82+.3*rnd();
  g.strip(bottom[i],bottom[j],belt[j],belt[i],color,.26*f,.74*f);
  g.strip(belt[i],belt[j],top[j],top[i],color,.69*f,.96*f);
  g.face(top[i],top[j],[x,y+h,z],color,f,f,1.10);
  g.face(bottom[i],bottom[j],[x,y,z],color,.24);
 }
 g.density=.625;
 const fringe=small?9:30;
 for(let i=0;i<fringe;i++){
  const t=rnd(),a=turn*i,d=r*(.84-.52*(t-.45)**2);
  const X=x+d*cos(a),Z=z+d*sin(a),Y=y+h*(.25+.69*t);
  const u=.21*r*cos(a),v=.23*r*sin(a);
  g.face([X-.33*r,Y-.18*h,Z-v],[X+.3*r,Y-.15*h,Z+v],
   [X+u,Y+h*(.03+.14*rnd()),Z+v],color,.42,.87,1.43);
 }
 g.density=1;
}
function olive(small){
 const g=specimen(),rnd=sequence(105);
 const wood=0x816f57;
 g.limb([0,0,0],[-.036,.63,.05],.177,.094,wood,8);
 g.limb([-.036,.63,.05],[.085,1.31,0],.1,.057,wood,8);
 const shoots=small?5:9;
 for(let i=0;i<shoots;i++){
  const a=i*turn,r=.82-.47*i/shoots;
  const X=r*cos(a),Z=r*sin(a),h=1.55+i/shoots*.88;
  const bend=[X*.52,h-.49,Z*.48];
  g.limb([.02,.94,0],bend,.063,.041,wood,4);
  g.limb(bend,[X,h,Z],.046,.024,wood,4);
  for(let j=0;j<(small?2:3);j++){
   const t=a+j*2.1;
   crown(g,rnd,X+.22*cos(t),h-.23+.32*rnd(),Z+.21*sin(t),.48+.22*rnd(),.67+.26*rnd(),
    [0x758153,0x8e9b68,0x8c9e6d][j],small);
  }
 }
 return g.finish();
}
function column(small){
 const g=specimen(),rnd=sequence(51);
 g.limb([0,0,0],[0,.7,0],.05,.042,0x79644c);
 for(let i=0;i<7;i++)crown(g,rnd,0,.23+i*.43,0,.42*(1-.79*(i/6)**2),.99,0x4e6939,small);
 return g.finish();
}
function low(small,trim){
 const g=specimen(),rnd=sequence(311);
 crown(g,rnd,0,0,0,1,1,trim?0x667d3e:0x96af74,small,trim);
 return g.finish();
}

// Trama local de hojas y caída radial de la sombra, ambas sin peticiones.
function texture(contact=false){
 const n=contact?32:48,data=new Uint8Array(n*n*4),rnd=sequence(11);
 for(let i=0;i<n*n;i++){
  const u=(i%n+.5)*2/n-1,v=(Math.floor(i/n)+.5)*2/n-1;
  const tint=contact?255:66+189*rnd();
  const alpha=contact?255*Math.max(0,1-u*u-v*v)**2:119+136*rnd();
  data.set([tint,tint,tint,alpha],i*4);
 }
 const map=new T.DataTexture(data,n,n);
 map.wrapS=map.wrapT=T.RepeatWrapping;
 map.magFilter=T.LinearFilter;
 map.minFilter=T.LinearMipmapLinearFilter;
 map.generateMipmaps=true;
 map.needsUpdate=true;
 return map;
}

export function garden({palm=[],tree=[],cypress=[],hedge=[],shrub=[]},reduced=false){
 const group=new T.Group(),rnd=sequence(831),shade=[];
 const material=new T.MeshLambertMaterial({vertexColors:true,map:texture(),alphaTest:.46,side:T.DoubleSide});
 const matrix=new T.Matrix4();
 function instances(items,make,paint=material){
  if(!items.length)return;
  const plants=new T.InstancedMesh(make(reduced),paint,items.length);
  plants.castShadow=plants.receiveShadow=paint===material&&!reduced;
  items.forEach(([x,z,yaw,w,h,d,intensity],i)=>{
   matrix.makeRotationY(yaw).scale(new T.Vector3(w,h,d)).setPosition(x,paint===material?0:.009,z);
   plants.setMatrixAt(i,matrix);
   if(paint===material)plants.setColorAt(i,new T.Color().setScalar(intensity));
  });
  group.add(plants);
 }
 function trees(positions,make,baseHeight){
  const plants=positions.map(([x,z,height=baseHeight])=>{
   const scale=height/baseHeight,w=scale*(.86+.27*rnd());
   shade.push([x,z,0,w*.98,1,w*.98]);
   return [x,z,2*PI*rnd(),w,scale,w,.89+.26*rnd()];
  });
  instances(plants,make);
 }
 trees(palm,phoenix,7);
 trees(tree,olive,3.18);
 trees(cypress,column,3.8);

 function border(lines,trim){
  const plants=[];
  for(const line of lines){
   for(let i=0;i+3<line.length;i+=2){
    const x=line[i],z=line[i+1],dx=line[i+2]-x,dz=line[i+3]-z;
    const length=Math.hypot(dx,dz);
    if(length<.05)continue;
    const count=Math.ceil(length/(reduced?.79:.54)),angle=-Math.atan2(dz,dx);
    for(let j=0;j<count;j++){
     const t=(j+.5)/count,d=trim?.365:.27+.18*rnd();
     const h=trim?1.14+.095*rnd():.31+.39*rnd();
     const w=Math.max(.16,length/count*.89);
     plants.push([x+dx*t,z+dz*t,angle+(rnd()-.5)*.48,w,h,d,.78+.4*rnd()]);
     shade.push([x+dx*t,z+dz*t,angle,w*1.32,1,d*1.65]);
    }
   }
  }
  instances(plants,small=>low(small,trim));
 }
 border(hedge,true);
 border(shrub,false);
 if(!reduced&&shade.length)instances(shade,()=>new T.PlaneGeometry(2,2).rotateX(-PI/2),
  new T.MeshBasicMaterial({color:0x19190e,map:texture(true),transparent:true,opacity:.46,depthWrite:false}));
 return group;
}
