import * as T from '../vendor/three.module.min.js';
import {buildPool} from './model.js?v=13';
import {envelope} from './envelope.js?v=13';
import {lowerSite} from './lower-site.js';
import {land} from './land.js';
import {garden} from './grove.js';
import {furnish} from './furniture.js?v=11';
import {batch} from './finishes.js';

// Coordenadas en la lámina de baja. Encaje por los trazos comunes de
// escalera, patios y fachadas. Los dibujos individuales conservan su origen.
const registration={
 '4':[[-15,18],[0,0],[0,0]],
 '5':[[14,27],[0,0],[52,40]],
 '8':[[-78,-16],[0,0],[-66,12]]
};
const unit=72/2.54;
const rectangle=(a,b,c,d)=>[a,b,c,b,c,d,a,d];
const outline=p=>p.length===4?rectangle(...p):p;
const rise=3.22, basement=2.95; // Hipótesis de alzado, véase docs/STATUS.md.
const eaves=2*rise-.44;
const plus=(p,offset)=>p.map((x,i)=>x+offset[i%2]);
function segments(line,draw){
 for(let i=0;i+3<line.length;i+=2)draw(...line.slice(i,i+4));
}

export function house(plans,id,reduced=false){
 const group=new T.Group(),site=land[id],align=registration[id];
 const X=x=>(x-plans[1].origin[0])/unit,Z=z=>(z-plans[1].origin[1])/unit;
 const coords=p=>p.map((v,i)=>i%2?Z(v):X(v));
 const solar=new T.Vector3(...(id==='8'?[1,.85,.53]:id==='5'?[1,.72,.24]:[1,.84,.27])).normalize();
 const skin=envelope(solar);
 const streetLayer=0,gardenLayer=1,deckLayer=2,houseLayer=3;
 const volume=(p,...args)=>skin.block(coords(outline(p)),...args);
 const box=(a,b,c,d,...args)=>volume([a,b,c,d],...args);
 const plane=(p,y,type,density)=>skin.lid([coords(outline(p))],y,type,density);
 // Tramos paralelos a los ejes de las fachadas, con solape en las esquinas.
 function beam(a,b,c,d,y,h,w,type,extend=0,res=20){
  const half=w*unit/2,cap=extend*unit/2;
  const dx=a===c?half:cap,dz=a===c?cap:half;
  box(Math.min(a,c)-dx,Math.min(b,d)-dz,Math.max(a,c)+dx,Math.max(b,d)+dz,y,h,type,type,res);
 }
 function span(p,...args){segments(p,(...s)=>beam(...s,...args))}
 function entry(p){
  span(p,0,2.61,.135,'graphite');
  span(p,2.61,rise-2.61,.29,'stone');
 }
 function panel(a,b,c,d,y,h,rail=false){
  const len=Math.hypot(c-a,d-b)/unit,sections=Math.ceil(len/(rail?1.65:1.79));
  skin.upright(X(a),Z(b),X(c),Z(d),y,h,rail?'rail':'glass');
  beam(a,b,c,d,y,rail?.046:.056,rail?.068:.115,'frame',0,9);
  beam(a,b,c,d,y+h-.042,.042,rail?.027:.11,'frame',0,9);
  for(let i=0;i<=sections;i++){
   const x=a+(c-a)*i/sections,z=b+(d-b)*i/sections;
   const r=rail?.24:.87;
   box(x-r,z-r,x+r,z+r,y,h,rail?'graphite':'frame','frame',9);
  }
 }
 const rail=(p,y=rise,h=1.02)=>segments(p,(...s)=>panel(...s,y,h,true));
 function window(p,base,material){
  const [a,b,c,d]=p,len=Math.hypot(c-a,d-b)/unit;
  let sill=len<1.5?1.09:0;
  if(base<0||id==='5'&&a===633||id==='8'&&(b===438||a===230&&b===382))sill=0;
  if(id==='4'&&a===150&&b===414)sill=1.8;
  const height=base<0?2.62:2.68;
  if(sill)span(p,base,sill,.288,material);
  const cap=base<0?basement:base===rise?eaves+.575-rise:rise;
  span(p,base+height,cap-height,.29,material);
  panel(a,b,c,d,base+sill,height-sill);
  if(len>2.1&&base>=0){
   // Visillos retirados hacia los jambajes, como en las vistas 000 y 004.
   const middle=plans[1].origin;
   const dx=a===c?(a>middle[0]?-4:4):0;
   const dz=b===d?(b>middle[1]?-4:4):0;
   for(const side of [0,1]){
    const t=side?1-.28/len:0;
    const x=a+(c-a)*t+dx,z=b+(d-b)*t+dz;
    beam(x,z,x+.28*(c-a)/len,z+.28*(d-b)/len,base,2.64,.073,'voile',0,14);
   }
  }
 }
 function louvers(a,b,c,d,y){
  // Lamas de los vuelos trazados en la primera planta, sin apoyos añadidos.
  span([a,b,c,b,c,d,a,d],y,.315,.17,'graphite',.17);
  const n=Math.ceil((d-b)/7.6);
  for(let i=1;i<n;i++){
   const z=b+(d-b)*i/n;
   beam(a,z,c,z,y+.07,.16,.074,'oak',0,8);
  }
 }
 // Losa de maqueta, césped y caminos. Los patios ingleses atraviesan
 // también las losas del jardín y quedan abiertos hasta el sótano.
 const patios=plans[0].rooms.filter(r=>r[0]==='patio').map(r=>plus(r.slice(2),align[0]));
 const stairwell=id==='5'?[198,109,244,405]:null;
 // El acceso a cota de calle interrumpe el zócalo por delante.
 const contour=stairwell?[159,110,198,109,198,405,244,405,...site.plot.slice(2)]:site.plot;
 const base=id==='5'?-basement-.08:-.41;
 const plot=coords(contour);
 // Una máscara de profundidad con el recorte de parcela oculta las
 // cimentaciones bajo el canto de la maqueta al mirar desde el jardín.
 const vector=(x,z)=>new T.Vector2(x,-z);
 const mask=new T.Shape([vector(-90,-90),vector(90,-90),vector(90,90),vector(-90,90)]);
 mask.holes.push(new T.Path(Array.from({length:plot.length/2},(_,i)=>vector(plot[i*2],plot[i*2+1]))));
 const ground=new T.Mesh(new T.ShapeGeometry(mask).rotateX(-Math.PI/2),new T.MeshBasicMaterial({colorWrite:false}));
 ground.position.y=base;
 ground.renderOrder=-1;
 group.add(ground);
 skin.layer=gardenLayer;
 skin.block(plot,base,-.064-base,id==='5'?'rock':'lining',false,10,false);
 skin.lid([plot,...patios.map(p=>coords(outline(p)))],-.064,'lawn',22);
 for(const p of patios){
  plane(p,-basement,'paving');
  const [x,z,r,b]=p;
  span([x,z,r,z,r,b,x,b,x,z],-basement,basement-.024,.072,'stone',.072,12);
  const length=Math.max(r-x,b-z);
  for(let v=1;v<length;v+=3){
   if(r-x>b-z)beam(x+v,z,x+v,b,-.023,.019,.022,'graphite',0,5);
   else beam(x,z+v,r,z+v,-.023,.019,.022,'graphite',0,5);
  }
 }
 // Recorte de los pasos que atraviesan las rejillas de los patios de luz.
 function paving(p,y=-.027){
  const path=outline(p);
  const min=Math.min(...path.filter((_,i)=>i%2===0)),max=Math.max(...path.filter((_,i)=>i%2===0));
  const rowsZ=path.filter((_,i)=>i%2);
  const cuts=patios.filter(([x,z,r,b])=>x<max&&r>min&&z<Math.max(...rowsZ)&&b>Math.min(...rowsZ));
  cuts.sort((a,b)=>a[0]-b[0]);
  if(!cuts.length){plane(p,y,'paving');return}
  // Fraccionar solo los pavimentos ortogonales que contienen un patio.
  const rows=[...new Set([...path,...cuts.flat()].filter((_,i)=>i%2))].sort((a,b)=>a-b);
  for(let i=1;i<rows.length;i++){
   const z=rows[i-1],b=rows[i],mid=(z+b)/2,edges=[];
   segments([...path,...path.slice(0,2)],(a,u,c,v)=>{
    if((u<mid)!==(v<mid))edges.push(a+(mid-u)*(c-a)/(v-u));
   });
   edges.sort((a,b)=>a-b);
   for(let k=0;k<edges.length;k+=2){
    let left=edges[k];
    for(const [x,u,r,v] of cuts)if(u<mid&&mid<v&&r>left&&x<edges[k+1]){
     if(x>left)plane([left,z,x,b],y,'paving');
     left=r;
    }
    if(left<edges[k+1])plane([left,z,edges[k+1],b],y,'paving');
   }
  }
 }
 for(const [i,p] of site.paths.entries())if(!stairwell||i!==0)paving(p);
 skin.layer=deckLayer;
 for(const p of plans[1].paving||[])paving(p,-.012);
 skin.layer=gardenLayer;
 for(const p of site.walls)segments(p,(a,b,c,d)=>{
  const k=2.5/Math.hypot(d-b,c-a),dx=(d-b)*k,dz=(a-c)*k;
  volume([a+dx,b+dz,c+dx,d+dz,c-dx,d-dz,a-dx,b-dz],-.075,.28,'rock','stone');
 });
 if(stairwell){
  // Acceso al garaje bajo la plataforma y tres tramos de la escalera exterior.
  let z=109,y=-basement;
  skin.layer=streetLayer;
  for(const [start,end] of [[197,228],[293,325],[373,405]]){
   plane([198,z,244,start],y,'paving');
   if(start===293)skin.layer=gardenLayer;
   for(let i=0;i<5;i++){
    z=start+i*(end-start)/5;
    box(198,z,244,z+(end-start)/5,y,basement/15,'stone','paving',12);
    y+=basement/15;
   }
   z=end;
  }
  span([198,109,198,405,244,405,244,109],-basement,basement,.12,'stone');
  box(244,106,465,111,-basement,basement-.026,'white');
  box(276,105,433,107,-basement,2.42,'graphite');
  for(const x of [276,328,380,433])box(x-.5,104,x+.5,105,-basement,2.42,'frame');
 }
 // Plantas montadas sin separación. El exterior se dibuja a altura completa,
 // aislado de los muros seccionados y las selecciones de las vistas interiores.
 for(const [i,plan] of plans.entries()){
  const place=p=>plus(p,align[i]);
  const y=[-basement,0,rise][i],facade=i===1?'stone':'white';
  const slab=place(plan.slab);
  skin.layer=i===1?deckLayer:houseLayer;
  volume(slab,y-.27,.27,facade,i===2?'oak':'paving',17);
  skin.layer=houseLayer;
  const height=[basement,rise,eaves+.575-rise][i];
  for(const p of plan.shell)span(place(p),y,height,.29,facade,.29);
  for(const p of plan.glass){
   if(id==='4'&&i===2&&p[0]===225){
    span(p,y,height,.29,'white',.29);
    continue;
   }
   window(place(p),y,facade);
  }
  for(const p of plan.walls)span(place(p),y,2.76,.115,'white',.115,8);
  if(i===2){
   volume(slab,eaves,.575,'white','roof',18);
   const perimeter=slab.concat(slab.slice(0,2));
   span(perimeter,eaves-.02,.043,.308,'frame',.31,9);
   span(perimeter,eaves+.568,.027,.32,'graphite',.32,9);
  }
  if(i===1)skin.layer=deckLayer;
  for(const [name,,...p] of plan.rooms){
   if(name==='terrace'||name==='porch'){
    volume(place(p),y-(i===2?.39:.16),i===2?.39:.16,i===2?'white':'stone','paving',25,'oak');
   }
   if(name==='pool'){
    buildPool(p,X,Z,(x,z,w,d,base,h,_color,finish)=>{
     // Igual que BoxGeometry en baja, escalar en Float32 antes de trasladar.
     const [dx,dy,dz]=[w/2,h/2,d/2].map(Math.fround);
     const path=rectangle(x-dx,z-dz,x+dx,z+dz);
     skin.block(path,base+h/2-dy,2*dy,finish,finish,finish==='water'?32:22);
    });
   }
  }
 }
 skin.layer=houseLayer;
 if(id==='4'){
  entry([114,266,114,301]);
  span([112,301,112,414,166,414],0,2.81,.19,'oak');
  for(let z=303;z<411;z+=2.55)box(107,z,110,z+1,0,2.78,'oak','oak',6);
  for(const z of [176,393])box(551,z,560,z+29,0,rise,'stone');
  box(358,176,560,422,rise-.5,.506,'graphite','paving',24,'oak');
  span([358,176,560,176,560,422,329,422],rise-.5,.51,.17,'graphite',.17);
  span([329,419,557,419,557,390],rise,1.04,.206,'white',.206);
  span([557,259,557,178,479,178],rise,1.04,.206,'white',.206);
  span([557,390,557,259],rise,.46,.206,'white');
  rail([557,390,557,259],rise+.46,.58);
  rail([479,178,358,178]);
  box(329,265,357,419,eaves,.315,'graphite','roof',18,'oak');
  louvers(357,178,422,419,eaves);
  beam(357,291,422,291,eaves,.31,.16,'graphite');
 }else if(id==='5'){
  entry([280,409,280,443]);
  // Porche de piedra y dintel sobre el garaje, r5-002.
  box(245,201,354,211,0,rise,'stone');
  box(457,201,490,211,0,rise,'stone');
  box(245,201,490,211,2.63,.59,'stone');
  box(245,211,252,333,0,2.65,'stone');
  box(245,211,490,333,2.66,.2,'stone','stone',15,'oak');
  for(const p of plans[1].rail)rail(p,0);
  for(const z of [292,396])box(452,z-3,463,z+3,rise,2.7,'white');
  rail([457,200,489,200,489,328,640,328,640,534,457,534]);
  span([461,292,490,292],rise,1.01,.16,'white');
  louvers(490,285,681,327,2.83);
  louvers(640,327,681,411,2.83);
  beam(490,285,490,327,2.83,.315,.17,'graphite');
  louvers(457,293,514,532,eaves);
 }else{
  entry([268,193,303,193]);
  span([159,438,342,438,342,259],rise-.36,.46,.23,'white',.23);
  span([342,259,489,259,489,388,427,388,427,442],rise,1.04,.19,'white',.18);
  rail([342,442,427,442]);
  louvers(489,257,535,390,rise-.43);
  louvers(342,259,407,441,eaves);
 }
 const shell=skin.finish();
 group.add(shell.solid,shell.windows);
 // El mobiliario del salón y de los porches procede de la misma planta
 // que la vista seccionada. No se repiten ni los vidrios ni las barandillas.
 const dressing=new T.Group(),outdoorPieces=new T.Group();
 // Parejas de tumbonas de las láminas de baja y mesa bajo el vuelo
 // de la Villa 8 (r8-000). Las vistas de sección conservan sus atlas.
 const porch={
  '4':[['lounger',578,311,-1],['lounger',578,355,-1]],
  '5':[],
  '8':[['lounger',502,413],['table',228,424,1,2.08]]
 };
 for(const [index,layout,parent] of [[1,plans[1].furniture,dressing],[2,plans[2].furniture,dressing],[1,porch[id],outdoorPieces]]){
  if(!layout.length)continue;
  const plan=plans[index],pieces=batch(parent);
  const local={...plan,origin:plus(plans[1].origin,align[index].map(k=>-k))};
  for(const [kind,x,z,turn=0,length] of layout){
   if(!['sofa','coffee','chair','table','lounger','bed'].includes(kind))continue;
   const [a,b]=plus([x,z],align[index]);
   furnish(kind,X(a),Z(b),turn,length,pieces.box,pieces.add,{plan:local,index,villa:id});
  }
  const mesh=pieces.finish();
  mesh.position.y=index===1?0:rise;
  const {position,color}=mesh.geometry.attributes;
  // Más exposición en las zonas abiertas que detrás del acristalamiento.
  for(let i=0;i<position.count;i++){
   const x=position.getX(i)*unit+plans[1].origin[0],z=position.getZ(i)*unit+plans[1].origin[1];
   const outdoor=index===2?x>({4:358,5:457,8:342})[id]:
    id==='4'?x>468||x>358&&z<258:id==='5'?z<331||x>634:z>383;
   const k=outdoor?1.17:.40;
   color.setXYZ(i,color.getX(i)*k,color.getY(i)*k,color.getZ(i)*k);
  }
  mesh.material.uniforms.draft.value=true;
 }
 group.add(dressing,outdoorPieces);
 const points=list=>(list||[]).map(([x,z,h])=>[X(x),Z(z),h]);
 const grove=garden({palm:points(site.palms),tree:points(site.trees),cypress:points(site.cypress),
  hedge:site.hedges.map(coords),shrub:site.shrubs.map(coords)},reduced);
 grove.position.y=-.06;
 group.add(grove);
 const corners=[],lot=[];
 function bounds(target,line,lo,hi){
  for(let i=0;i<line.length;i+=2){
   for(const y of [lo,hi])target.push(new T.Vector3(X(line[i]),y,Z(line[i+1])));
  }
 }
 bounds(lot,site.plot,base,1.3);
 for(const [x,z,h] of site.palms)lot.push(new T.Vector3(X(x),h,Z(z)));
 // Las hojas pueden sobrepasar el lindero, en especial en cenital.
 // Proyectar las cajas de las copas, una por instancia, solo en sección.
 const crowns=[],matrix=new T.Matrix4();
 for(const plants of grove.children){
  plants.geometry.computeBoundingBox();
  const {min,max}=plants.geometry.boundingBox;
  if(max.y<=1.3)continue;
  for(let i=0;i<plants.count;i++){
   plants.getMatrixAt(i,matrix);
   for(const x of [min.x,max.x])for(const y of [min.y,max.y])for(const z of [min.z,max.z]){
    crowns.push(new T.Vector3(x,y,z).applyMatrix4(matrix).add(grove.position));
   }
  }
 }
 bounds(corners,plans[1].slab,0,rise);
 bounds(corners,plus(plans[2].slab,align[2]),rise,eaves+.6);
 for(const i of [1,2])for(const [name,,...p] of plans[i].rooms){
  if(['pool','terrace','porch'].includes(name))bounds(corners,plus(outline(p),align[i]),0,i===1?0:rise+1);
 }
 // La baja ya tiene su piscina, porches y pavimentos seccionados y
 // seleccionables. Solo desde primera se ven los de la envolvente.
 function section(index,entry){
  group.visible=index!==0||!!stairwell;
  ground.visible=grove.visible=index!==0;
  shell.windows.visible=index<0;
  shell.through([streetLayer,gardenLayer,deckLayer][index]??houseLayer);
  // La baja comparte el origen y el mobiliario exterior de Casa completa.
  (index===1?entry.group:group).add(outdoorPieces);
  outdoorPieces.visible=index!==0;
 }
 function register(entry,index){
  const [x,z]=plus(plans[index].origin,align[index]);
  const offset=entry.group.position.set(X(x),[-basement,0,rise][index],Z(z));
  for(const corner of entry.corners)corner.add(offset);
  if(index===0){
   const points=[];
   for(let i=0;i<site.plot.length;i+=2){
    points.push(new T.Vector3(X(site.plot[i]),-basement-.25,Z(site.plot[i+1])));
   }
   entry.corners.push(...points);
   lowerSite(entry,plans[0],points,unit);
  }else entry.corners.push(...lot,...crowns);
 }
 return {...shell,group,grove,dressing,solar,corners,lot:lot.concat(corners),section,register};
}
