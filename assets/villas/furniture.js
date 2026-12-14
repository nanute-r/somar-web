import * as T from '../vendor/three.module.min.js';

// Detalles ilustrativos de los renders 006, 008, 010 y 012. Las piezas
// se dibujan en metros en su marco local. El plano fija centro y giro.
const ivory=0xf6f3ec,sand=0xd2c5b3,taupe=0xa6998b,oak=0xb98858;
const walnut=0x684a35,brass=0xbc985c,iron=0x302b28,white=0xfffef7;
const sides=[-1,1],quarter=Math.PI/2;
const accents={'4':0x889177,'5':0x405361,'8':0x824c48};
const cube=new T.BoxGeometry(1,1,1,3,3,3);
const disk=new T.CylinderGeometry(1,1,1,16);
const stick=new T.CylinderGeometry(1,1,1,6);
const leaf=new T.SphereGeometry(1,6,4);

// El bisel comparte la misma topología en todas las piezas. Cada esquina
// tiene tres normales tangentes para redondear la luz con pocas caras.
function softBox(w,h,d,r){
 const geometry=cube.clone();
 const {position:p,normal:n}=geometry.attributes;
 const radii=[w,h,d].map(v=>Math.min(v*.47,r));
 const dims=[w,h,d].map((v,i)=>v*.5-radii[i]);
 for(let i=0;i<p.count;i++){
  const a=p.getX(i),b=p.getY(i),c=p.getZ(i);
  const x=Math.abs(a)>.4?Math.sign(a):0;
  const y=Math.abs(b)>.4?Math.sign(b):0;
  const z=Math.abs(c)>.4?Math.sign(c):0;
  const f=1/Math.hypot(x,y,z);
  p.setXYZ(i,Math.sign(a)*dims[0]+f*x*radii[0],Math.sign(b)*dims[1]+f*y*radii[1],Math.sign(c)*dims[2]+f*z*radii[2]);
  n.setXYZ(i,f*x,f*y,f*z);
 }
 return geometry;
}

// Manta de lino sobre el edredón. El perfil pasa por el canto, cae
// por ambos lados y lleva pequeños pliegues a lo largo de la tela.
function blanket(){
 const section=[[-.838,.28],[-.84,.49],[-.83,.56],[-.79,.61],[-.74,.625],[0,.63],[.74,.625],[.79,.61],[.83,.56],[.84,.49],[.838,.31]];
 const geo=new T.PlaneGeometry(1,1,section.length-1,24),p=geo.attributes.position;
 for(let i=0;i<p.count;i++){
  const [u,v]=section[i%section.length],t=Math.floor(i/section.length)/24;
  const fold=.012*Math.sin(t*34+u*.8)+.007*Math.sin(t*61-u*1.2);
  p.setXYZ(i,u+Math.sign(u)*fold*(v<.6?1:0),v+(v>.55?fold:0),.12+t*.45+.02*Math.sin(u*4+t));
 }
 geo.computeVertexNormals();
 return geo;
}

export function furnish(kind,x,z,turn,size,box,add,{plan,index,villa}){
 const angle=-turn*quarter,cos=Math.round(Math.cos(angle)),sin=Math.round(Math.sin(angle));
 const basement=index===0,accent=basement?0x445566:accents[villa];
 // La longitud libre de los nichos cambia según la villa. Ajustamos
 // el ancho y fondo de cada pieza manteniendo fijo el centro del plano.
 const px=Math.round(x*72/2.54+plan.origin[0]);
 const pz=Math.round(z*72/2.54+plan.origin[1]);
 const deck=plan.rooms.some(([name,,...p])=>{
  if(name!=='terrace'&&name!=='porch')return false;
  if(p.length===4)return px>p[0]&&px<p[2]&&pz>p[1]&&pz<p[3];
  let inside=false;
  for(let i=0,j=p.length-2;i<p.length;j=i,i+=2){
   const a=p[i+1],b=p[j+1];
   if((a>pz)!==(b>pz)&&px<p[i]+(p[j]-p[i])*(pz-a)/(b-a))inside=!inside;
  }
  return inside;
 });
 let sx=1,sz=1;
 if(kind==='bed')sz=.925;
 if(kind==='sink'){
  sx=.88;
  sz=({111:.81,381:.603,407:.54})[px]||.95;
 }
 if(kind==='counter'){sx=.758;sz=.978}
 if(kind==='closet'){sx=.89;sz=.975}
 if(kind==='shower')sz=.95;
 if(kind==='closet'&&villa==='4'&&basement&&px===257)sx=.46;
 if(kind==='shower'&&basement&&villa==='8'){sx=.87;sz=.685}
 if(kind==='shower'&&villa==='4'&&index===2)sz=.85;
 if(kind==='sofa'&&villa==='8'&&basement&&pz===383)sz=.84;
 if(kind==='coffee'&&villa==='8'&&index===2)sz=.82;
 function part(dx,dz,w,d,base,h,color,finish){
  dx*=sx;dz*=sz;w*=sx;d*=sz;
  box(x+dx*cos+dz*sin,z-dx*sin+dz*cos,sin?d:w,sin?w:d,base,h,color,finish);
 }
 function place(geometry,dx,y,dz,color,finish){
  geometry.translate(dx,y,dz);
  if(sx!==1||sz!==1)geometry.scale(sx,1,sz);
  add(geometry.rotateY(angle).translate(x,0,z),color,finish);
 }
 function soft(dx,dz,w,d,base,h,r,color,finish='fabric',lean=0,twist=0){
  const g=softBox(w,h,d,r);
  if(lean)g.rotateX(lean);
  if(twist)g.rotateY(twist);
  place(g,dx,base+h/2,dz,color,finish);
 }
 function round(dx,dz,rx,rz,base,h,color,finish='metal'){
  place(disk.clone().scale(rx,h,rz),dx,base+h/2,dz,color,finish);
 }
 function rod(dx,dz,r,base,h,color=iron,incline=0){
  const g=stick.clone().scale(r,h,r);
  if(incline)g.rotateZ(incline);
  place(g,dx,base+h/2,dz,color,'metal');
 }
 function rug(w,d,dz=0){
  part(0,dz,w,d,.005,.009,basement?0x887d72:0xb6a58d,'rug');
  part(0,dz,w-.045,d-.045,.014,.003,basement?0x716b66:0xe0d6c6,'rug');
 }
 function books(dx,dz,y){
  part(dx,dz,.245,.33,y,.036,iron,'darkwood');
  part(dx,dz,.24,.32,y+.036,.024,ivory);
  soft(dx,dz,.22,.29,y+.06,.025,.004,taupe,'fabric',0,-.16);
 }
 function bouquet(dx,dz,y){
  round(dx,dz,.087,.087,y,.155,walnut,'ceramic');
  round(dx,dz,.078,.078,y+.155,.006,iron);
  for(let i=0;i<7;i++){
   const a=i*2.4,tx=Math.cos(a),tz=-Math.sin(a),rise=.16+.065*(i%3);
   const stem=stick.clone().scale(.005,rise,.005).rotateZ(-.42).rotateY(a);
   place(stem,dx+tx*rise*.2,y+.15+rise*.45,dz+tz*rise*.2,0x635636,'leaf');
   for(const s of sides){
    const blade=leaf.clone().scale(.078,.012,.036).rotateZ(.38).rotateY(a+s*.52);
    place(blade,dx+tx*.15,y+.14+rise*.82+s*.04,dz+tz*.15,s===1?0x76864e:0x455332,'leaf');
   }
  }
 }
 switch(kind){
  case 'bed':{
   rug(2.22,1.58,.43);
   part(0,0,1.42,1.84,.015,.11,walnut,'darkwood');
   soft(0,0,1.63,2,.1,.245,.055,sand);
   soft(0,-.995,1.73,.12,.02,.96,.05,sand);
   soft(0,.015,1.58,1.94,.325,.18,.055,ivory);
   soft(0,.26,1.64,1.565,.375,.235,.115,white);
   soft(0,-.405,1.63,.22,.53,.096,.05,ivory);
   place(blanket(),0,0,0,accent,'fabric');
   for(const s of sides){
    soft(s*.386,-.724,.74,.357,.51,.195,.096,white,'fabric',.36,.035*s);
    soft(s*.367,-.536,.66,.246,.556,.173,.08,ivory,'fabric',.40,-.049*s);
    const dx=s*1.033;
    part(dx,-.775,.366,.34,.036,.295,oak,'oak');
    part(dx,-.775,.345,.325,.331,.1,walnut,'darkwood');
    part(dx,-.775,.38,.347,.431,.026,taupe,'stone');
    round(dx,-.81,.096,.096,.457,.024,iron);
    rod(dx,-.81,.012,.478,.19,brass);
    round(dx,-.81,.11,.11,.665,.118,ivory,'fabric');
    round(dx,-.81,.029,.029,.783,.009,brass);
   }
   soft(-.028,-.423,.476,.17,.657,.221,.082,accent,'fabric',-.275,.084);
   break;
  }
  case 'chair':{
   const color=deck?oak:basement?0x837363:sand;
   round(0,0,.285,.29,.012,.102,deck?walnut:brass,'metal');
   soft(0,.036,.764,.736,.098,.31,.15,color,deck?'oak':'fabric');
   soft(0,.064,.64,.589,.296,.145,.078,ivory);
   soft(0,-.292,.716,.172,.17,.627,.086,color,deck?'oak':'fabric',-.077);
   for(const s of sides)soft(s*.32,-.031,.123,.632,.217,.393,.059,color,deck?'oak':'fabric',-.063);
   soft(.008,-.138,.424,.139,.404,.301,.071,basement?accent:taupe,'fabric',-.25,.14);
   break;
  }
  case 'sofa':{
   const corner=deck&&villa==='8'&&turn===1;
   const w=corner?1.89:size===1.8&&villa==='5'?1.625:size||2.38;
   const n=Math.ceil(w/.89),cushion=(w-.268)/n;
   const upholstery=basement?0x857769:ivory;
   part(0,0,w-.21,.668,.029,.123,walnut,'darkwood');
   soft(0,0,w,.844,.107,.23,.075,deck?oak:upholstery,deck?'oak':'fabric');
   soft(0,-.362,w,.14,.254,.423,.06,deck?oak:upholstery,deck?'oak':'fabric');
   for(const s of sides)soft(s*(w/2-.072),0,.144,.836,.23,.364,.066,upholstery);
   for(let j=0;j<n;j++){
    const dx=-w/2+.134+(j+.5)*cushion;
    soft(dx,.083,cushion-.01,.698,.264,.179,.068,upholstery);
    soft(dx,-.235,cushion-.014,.19,.373,.412,.08,upholstery,'fabric',-.177);
   }
   for(const s of sides)soft(s*(w/2-.363),-.048,.365,.152,.425,.345,.076,s<0?taupe:basement?accent:sand,'fabric',-.33,-s*.32);
   break;
  }
  case 'table':
  case 'desk':{
   const study=kind==='desk',d=size||(study?1.68:2.4),n=study?1:d>2?3:2;
   const dark=!study&&!deck&&villa!=='4';
   if(!study&&!deck&&!basement)rug(2.36,d+.47);
   if(dark){
    for(const s of sides){
     round(0,s*d*.251,.178,.225,.017,.705,iron,'darkwood');
     round(0,s*d*.251,.19,.24,.017,.031,brass);
    }
   }else{
    for(const a of sides)for(const b of sides){
     part(a*.335,b*(d/2-.113),.045,.047,.012,.709,deck?walnut:iron,deck?'oak':'metal');
    }
   }
   const surface=dark?0x403b39:study||deck?oak:0xe8dfcd;
   soft(0,0,.925,d,.704,.057,.058,surface,study||deck?'oak':'stone');
   for(const s of study?[1]:sides)for(let i=0;i<n;i++){
    const line=(i-(n-1)/2)*.68,dx=s*.698;
    for(const a of sides)for(const b of sides){
     rod(dx+a*.17,line+b*.18,.018,.024,.395,iron,a*.168);
     rod(dx+a*.202,line+b*.18,.018,.015,.037,brass);
    }
    const chairTone=deck?sand:villa==='5'?0xbba797:0xd6c6b3;
    soft(dx,line,.446,.486,.404,.086,.047,chairTone);
    const back=softBox(.095,.406,.507,.053).rotateZ(-s*.207);
    place(back,dx+s*.203,.628,line,chairTone,'fabric');
   }
   if(study){
    books(0,-.507,.761);
    part(0,0,.248,.389,.761,.016,0xada6a0,'metal');
    part(-.12,0,.013,.388,.772,.238,iron,'metal');
    part(-.111,0,.006,.369,.784,.214,0x60666c,'metal');
    round(.01,.6,.105,.105,.761,.03,iron);
    rod(.01,.6,.017,.79,.335,brass);
    round(.01,.6,.129,.129,1.117,.095,iron);
   }else{
    bouquet(0,0,.761);
    for(const s of sides){
     round(0,s*.331,.06,.06,.761,.123,brass);
     round(0,s*.331,.047,.047,.883,.01,ivory,'ceramic');
    }
   }
   break;
  }
  case 'coffee':{
   if(!deck)rug(2.619,2.333);
   const frame=deck?walnut:iron;
   for(const s of sides){
    for(const t of sides)part(s*.333,t*.65,.024,.024,.012,.324,frame,'metal');
    part(s*.333,0,.024,1.323,.02,.022,frame,'metal');
    part(0,s*.65,.682,.024,.02,.022,frame,'metal');
   }
   soft(0,0,.724,1.374,.324,.039,.015,deck?oak:basement?0x4e4540:0xe6ddce,deck?'oak':'stone');
   books(-.046,.253,.363);
   bouquet(.039,-.247,.363);
   break;
  }
  case 'closet':
  case 'counter':
  case 'island':{
   const island=kind==='island',closet=kind==='closet';
   const niches={111:1.34,193:2.09,322:1.47,400:1.414};
   const d=size||niches[px]||(island?2.24:closet?1.64:2.54),w=island?.92:.565;
   const h=closet?1.409:.86,panels=Math.round(d/.57);
   const face=closet?0xc3ae96:0x473e37;
   part(0,0,w-.06,d-.09,0,.122,iron,'darkwood');
   part(0,0,w-.044,d,.112,h-.114,iron,'darkwood');
   for(let i=0;i<panels;i++){
    const dz=-d/2+d/panels*(i+.5);
    part(0,dz,w,d/panels-.012,.114,h-.114,face,closet?'oak':'darkwood');
    if(closet)for(const s of sides)part(s*(w/2+.008),dz,.018,.021,.614,.575,brass,'metal');
   }
   if(closet)break;
   soft(0,0,w+.054,d+.045,h,.056,.009,0x504844,'stone');
   if(island){
    part(0,.196,.49,.638,.916,.012,0x18191b,'ceramic');
    for(const s of sides)for(const t of sides){
     round(s*.122,.196+t*.158,.092,.092,.928,.002,0x514f4e);
     round(s*.122,.196+t*.158,.084,.084,.93,.002,0x27292b);
    }
    round(.024,-.679,.174,.174,.916,.046,ivory,'ceramic');
    for(let i=0;i<5;i++){
     const fruit=leaf.clone().scale(.05,.052,.05);
     place(fruit,.024+Math.cos(i*1.257)*.097,.991,-.679+Math.sin(i*1.257)*.097,i%2?0xa59832:0xd8af33,'ceramic');
    }
   }else{
    part(0,-.028,.388,.654,.916,.014,0x978b7d,'metal');
    part(0,-.028,.343,.603,.93,.005,iron,'metal');
    rod(0,.333,.02,.916,.283);
    part(0,.224,.034,.249,1.188,.022,iron,'metal');
    rod(0,.11,.017,1.132,.066);
    for(const s of sides){
     const dz=-d*.316+s*.095;
     round(0,dz,.076,.076,.916,s>0?.19:.14,ivory,'ceramic');
     round(0,dz,.08,.08,.916+(s>0?.19:.14),.022,walnut,'oak');
    }
   }
   break;
  }
  case 'sink':{
   part(0,0,.485,.94,.287,.397,0x99816e,'oak');
   part(0,0,.508,.96,.684,.014,walnut,'darkwood');
   part(0,0,.528,.995,.698,.049,0xd0c2b6,'stone');
   soft(0,0,.351,.485,.747,.107,.05,white,'ceramic');
   soft(0,0,.304,.446,.848,.009,.043,0xc4bdb4,'ceramic');
   round(.03,0,.025,.025,.857,.004,iron);
   rod(0,-.29,.019,.747,.232);
   part(0,-.21,.03,.191,.963,.023,iron,'metal');
   rod(0,-.124,.014,.928,.045);
   round(.017,.352,.045,.045,.747,.117,walnut,'ceramic');
   rod(.017,.352,.019,.864,.03,brass);
   break;
  }
  case 'shower':{
   part(0,0,1.514,.776,.006,.042,0xd9cbb2,'stone');
   part(0,.314,1.393,.047,.048,.006,iron,'metal');
   part(0,.315,1.39,.031,.054,.003,0xaf9a7b,'metal');
   rod(-.643,.28,.019,.047,1.287,iron);
   part(-.549,.28,.222,.029,1.311,.023,iron,'metal');
   part(-.428,.28,.17,.167,1.295,.018,iron,'metal');
   part(-.633,.28,.1,.055,.817,.044,iron,'metal');
   break;
  }
  case 'wc':
   soft(0,-.203,.373,.171,.117,.359,.045,white,'ceramic');
   round(0,.021,.179,.255,.113,.239,white,'ceramic');
   round(0,.04,.185,.256,.352,.014,taupe,'ceramic');
   round(0,.04,.188,.265,.366,.045,white,'ceramic');
   part(0,-.22,.166,.054,.476,.008,0x968677,'metal');
   break;
  case 'lounger':
   for(const s of sides){
    part(s*.296,0,.055,1.854,.124,.113,oak,'oak');
    part(s*.296,.797,.053,.067,0,.125,oak,'oak');
    const wheel=disk.clone().scale(.122,.065,.122).rotateZ(quarter);
    place(wheel,.338*s,.122,-.72,oak,'oak');
   }
   for(let i=0;i<13;i++)part(0,i*.143-.859,.703,.121,.236,.036,oak,'oak');
   soft(0,.306,.688,1.216,.272,.112,.044,ivory);
   soft(0,-.56,.688,.629,.413,.117,.051,ivory,.56);
   soft(0,-.647,.509,.22,.552,.121,.07,sand,.56);
   break;
  case 'car':{
   const enamel=x<0?0xbbb8ad:0x545459;
   soft(0,0,1.746,4.224,.199,.518,.223,enamel,'metal');
   soft(0,0,1.768,4.193,.31,.217,.112,enamel,'metal');
   soft(0,.091,1.732,3.622,.503,.355,.237,enamel,'metal');
   soft(0,.17,1.627,2.733,.683,.593,.316,0x263137,'ceramic');
   soft(0,.19,1.477,1.822,1.204,.129,.173,enamel,'metal');
   soft(0,.163,1.266,1.459,1.315,.031,.117,0x343a3f,'ceramic');
   for(const s of sides){
    for(const t of sides){
     const wheel=disk.clone().scale(.318,.189,.318).rotateZ(quarter);
     place(wheel,.814*s,.321,t*1.34,0x242221,'darkwood');
     const rim=disk.clone().scale(.231,.025,.231).rotateZ(quarter);
     place(rim,.911*s,.321,t*1.34,0xb5b3ae,'metal');
     const hub=disk.clone().scale(.138,.026,.138).rotateZ(quarter);
     place(hub,.916*s,.321,t*1.34,0x444549,'metal');
     part(.877*s,.062+t*.571,.022,.152,.653,.024,iron,'metal');
    }
    soft(.919*s,-.694,.166,.139,.804,.105,.052,enamel,'metal');
    soft(.543*s,-2.032,.436,.106,.546,.106,.05,white,'ceramic');
    soft(.542*s,2.057,.437,.084,.558,.081,.04,0x812d23,'ceramic');
   }
   part(0,-2.091,.572,.037,.338,.202,iron,'metal');
   break;
  }
 }
}
