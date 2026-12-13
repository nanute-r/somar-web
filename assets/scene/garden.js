/* La vegetación también proyecta sombra. La semilla mantiene inmóviles
   hojas y copas al volver a cargar la escena o recuperar el contexto. */
import {LEAF} from './mesh.js';
const sand=0xc1b7a5, greens=[0xb9bda7,0xc3c5b4,0xa1a693,0xd1d1ba];
const {cos,sin,PI}=Math;

export function palm({face,rod,leaves,simplified},random,x,z,height,size){
 const end=x+.39;
 rod([x,-.2,z],[end,height,z],.19,.138,sand,9);
 for(let i=0;i<21;i++){
  const t=i*2.4,dx=cos(t),dz=sin(t);
  const curl=i/21,l=size*(.8+random()*.41)*(.37+.63*sin(curl*PI));
  const point=(s,offset=0,hang=0)=>{
   const r=l*s;
   const y=height+size*((1.32-.94*curl)*s-(.5+.73*curl)*s*s-hang);
   return [end+r*dx-offset*dz,y,z+r*dz+offset*dx];
  };
  const c=greens[i%4];
  // En movimiento la sombra sigue la silueta de la palma, sin resolver cada hoja.
  for(let k=0;k<4;k++){
   const a=k/4,b=(k+1)/4;
   const w=size*.084*sin(.12+a*2.95),v=size*.084*sin(.12+b*2.95);
   face(point(a,-w,.04),point(a,w,.04),point(b,v,.04),point(b,-v,.04),c,LEAF,1.13-.29*curl,simplified);
  }
  for(let k=0;k<12;k++){
   const s=k/12,b=(k+1)/12;
   const w=size*.115*sin(.16+s*2.9);
   const h=w/size*(.32+random()*.97);
   for(const side of [-1,1]){
    const tip=b+.12*(1-s);
    face(point(s),point(tip-.044,w*side,h),point(tip,w*side*.97,h+.019),point(b),c,LEAF,1.13-.29*curl,leaves);
   }
  }
 }
}

export function shrub({face,leaves},rnd,x,y,z,r,h,color){
 const n=7;
 const center=[x,y+h,z];
 for(let i=0;i<13;i++){
  const t=i*2.401, slope=rnd()*.786+.21;
  const X=x+cos(t)*r*Math.sqrt(1-slope*slope),Z=z+sin(t)*r*Math.sqrt(1-slope*slope);
  const Y=y+h*slope;
  face([x+.56*(X-x),Y-h*.3,z+.56*(Z-z)],[X-.25*r,Y,Z+.21*r],[X,Y+.21*h,Z],null,color,LEAF,.89+rnd()*.24,leaves);
 }
 let a,b;
 for(let i=0;i<=n;i++){
  const t=i/n*2*PI,rad=r*(.94+.095*sin(i*91));
  const c=[x+cos(t)*rad,y+h*.13,z+sin(t)*rad];
  const d=[x+cos(t+.07)*rad*.84,y+h*(.63+.18*rnd()),z+sin(t+.07)*rad*.84];
  if(i){
   face(a,b,d,c,color,LEAF);
   face(b,center,d,null,color,LEAF);
  }
  a=c;b=d;
 }
}

export function garden(m,rnd){
 const {rod,box,face}=m;
 palm(m,rnd,-2.84,11.9,7.04,3.29);
 palm(m,rnd,-4.38,12.8,4.15,2.46);
 palm(m,rnd,17.73,5.25,6.25,3.31);
 palm(m,rnd,16.9,-2.24,4.34,2.71);
 for(const [x,z,h] of [[2.5,14.97,2.2],[1.68,15.3,1.4],[13.82,8.8,2.18],[-2.23,7.6,2.43]]){
  rod([x,.06,z],[x+.13,h,z],.09,.055,sand,6);
  for(let i=0;i<47;i++){
   const t=rnd()*2*PI,a=rnd()*2.1-.61,r=.92*cos(a);
   face([x+.13,h,z],[x+.09+cos(t)*r*.68,h+sin(a)*.64+.1,z+sin(t)*r*.68],
    [x+.12+cos(t)*r,h+sin(a),z+sin(t)*r],null,greens[i%4],LEAF);
  }
 }
 for(let i=0;i<67;i++){
  const a=i<33;
  const x=a?-3.65+rnd()*2:14.32+rnd()*2.38;
  const z=i%33*.64-3.5+rnd();
  shrub(m,rnd,x,-.24,z,.55+rnd()*.7,.46+rnd()*.87,greens[i%4]);
 }
 for(let i=0;i<12;i++){
  const a=i*.57;
  shrub(m,rnd,2.26+.96*cos(a),.09,15.2+.76*sin(a),.39+rnd()*.27,.36+rnd()*.43,greens[i%4]);
 }
 for(let i=0;i<9;i++){
  const x=13.64+rnd()*1.31,z=10.5+rnd()*6.65;
  for(let j=0;j<19;j++){
   const t=rnd()*2*PI,r=.21+rnd()*.42;
   face([x,-.173,z],[x-.08,.048,z+.047],[x+cos(t)*r,.19+rnd()*.73,z+sin(t)*r],null,greens[i%4],LEAF);
  }
 }
 for(let i=0;i<8;i++)box(12.98,-.17,1+i*1.15,14.04,-.102,1.99+i*1.15,0xe2ded6);
 for(const [x,z] of [[-.32,16.77],[3.43,16.75],[6.68,16.77],[12.48,10.54]]){
  box(x,.095,z,x+.083,.84,z+.083,0x554e44);
  box(x-.003,.73,z-.003,x+.086,.817,z+.087,0xf2e6c2);
 }
}
