// Piezas de maqueta. El centro y la orientación siguen los símbolos del PDF.
// Los detalles de acabado son ilustrativos.
const linen=0xfffcf4,oak=0xd3ae7f,clay=0xc29b77,stone=0xe8dfd0,brass=0xb08d57;
export function furnish(kind,x,z,turn,size,box,shade){
 const cos=Math.round(Math.cos(turn*Math.PI/2)),sin=Math.round(Math.sin(turn*Math.PI/2));
 function part(dx,dz,w,d,base,h,color,shadow=false){
  const px=x+dx*cos-dz*sin,pz=z+dx*sin+dz*cos;
  const width=sin?d:w,depth=sin?w:d;
  if(shadow)shade(px,pz,width*.96,depth*.96,base+h);
  box(px,pz,width,depth,base,h,color);
 }
 switch(kind){
  case 'bed':
   part(0,0,1.58,2.02,0,.32,oak,true);
   part(0,-.99,1.66,.08,0,.90,clay);
   part(0,0,1.54,1.94,.32,.19,linen);
   part(0,.55,1.57,.58,.51,.05,0xcab699);
   for(const s of [-1,1]){
    part(s*.38,-.68,.68,.40,.51,.11,stone);
    part(s*.96,-.78,.32,.38,0,.40,oak,true);
    part(s*.96,-.78,.16,.16,.4,.15,linen);
   }
   break;
  case 'chair':
  case 'sofa':{
   const w=kind==='chair'?.77:size||2.38,n=Math.ceil(w/.89);
   part(0,0,w,.80,0,.28,oak,true);
   part(0,-.345,w,.14,.28,.43,stone);
   for(const s of [-1,1])part(s*(w/2-.05),0,.1,.80,.28,.32,stone);
   const cushion=(w-.2)/n;
   for(let j=0;j<n;j++)part(-w/2+.10+(j+.5)*cushion,.06,cushion-.018,.62,.28,.14,linen);
   break;
  }
  case 'table':
  case 'desk':{
   const d=size||(kind==='desk'?1.8:2.40),n=d>2?3:2;
   part(0,0,.74,d-.22,0,.7,clay,true);
   part(0,0,.90,d,.70,.07,oak);
   for(const s of [-1,1])for(let i=0;i<n;i++){
    const line=(i-(n-1)/2)*.67;
    part(s*.64,line,.4,.43,0,.43,stone,true);
    part(s*.82,line,.06,.43,.43,.33,clay);
   }
   break;
  }
  case 'coffee':
   part(0,0,.54,1.17,0,.28,oak,true);
   part(0,0,.74,1.40,.28,.05,linen);
   part(.1,.28,.28,.38,.33,.04,clay);
   break;
  case 'closet':
  case 'counter':
  case 'island':{
   const d=size||(kind==='island'?2.24:kind==='closet'?1.64:2.54);
   const w=kind==='island'?.92:.57,h=kind==='closet'?1.4:.86;
   part(0,0,w,d,0,h,oak,true);
   for(let i=1;i<Math.round(d/.6);i++)part(0,-d/2+i*.6,w+.01,.015,0,h,brass);
   if(kind!=='closet'){
    part(0,0,w+.04,d+.04,h,.06,linen);
    part(0,.16,.37,.56,h+.06,.01,kind==='island'?0x746a5f:0xb6ae9f);
   }
   break;
  }
  case 'sink':
   part(0,0,.52,.97,0,.78,oak,true);
   part(0,0,.55,1,.78,.06,linen);
   part(0,0,.29,.53,.84,.01,stone);
   break;
  case 'shower':
   part(0,0,1.55,.81,0,.07,linen);
   part(0,.36,1.47,.02,.07,.02,brass);
   break;
  case 'wc':
   part(0,0,.38,.62,0,.37,linen,true);
   part(0,-.25,.38,.13,.37,.35,linen);
   break;
  case 'lounger':
   part(0,0,.71,1.81,.02,.2,oak);
   part(0,0,.68,1.78,.22,.1,linen);
   part(0,-.59,.66,.51,.32,.12,stone);
   break;
  case 'car':
   part(0,0,1.77,4.24,.10,.63,stone,true);
   part(0,.23,1.66,2.60,.73,.34,0xabaaaa);
   part(0,.18,1.47,1.97,1.07,.14,linen);
   break;
 }
}
