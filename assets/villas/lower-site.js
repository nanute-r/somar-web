import * as T from '../vendor/three.module.min.js';
import {batch} from './finishes.js';

// En sótano el lindero es solo una referencia gráfica. El césped y la
// vegetación pertenecen a la cota superior. Todo se traza en la hoja de sótano.
export function lowerSite(entry,plan,edge,unit){
 const {group}=entry;
 const points=edge.map(v=>v.clone().sub(group.position));
 const paper=new T.Shape(points.map(p=>new T.Vector2(p.x,-p.z)));
 const base=new T.Mesh(new T.ShapeGeometry(paper).rotateX(-Math.PI/2),
  new T.MeshBasicMaterial({color:0xdcd5c7,transparent:true,opacity:.27,depthWrite:false}));
 base.position.y=-.25;
 group.add(base,new T.LineLoop(new T.BufferGeometry().setFromPoints(points),
  new T.LineBasicMaterial({color:0xb9aa97,transparent:true,opacity:.74})));

 // Lote independiente del atlas interior, que está indexado por vértice.
 const pieces=batch(group);
 const X=x=>(x-plan.origin[0])/unit,Z=z=>(z-plan.origin[1])/unit;
 function block(a,b,c,d,y,h,color,finish='stone'){
  pieces.box(X((a+c)/2),Z((b+d)/2),Math.abs(c-a)/unit,Math.abs(d-b)/unit,y,h,color,finish);
 }
 function paving(path){
  const ring=[];
  for(let i=0;i<path.length;i+=2)ring.push(new T.Vector2(X(path[i]),-Z(path[i+1])));
  const slab=new T.ExtrudeGeometry(new T.Shape(ring),{depth:.24,bevelEnabled:false});
  pieces.add(slab.rotateX(-Math.PI/2).translate(0,-.24,0),0xd9cebb,'paving');
 }
 // Los patios rotulados ya tienen solado en model.js. Se seccionan sus
 // muros por los tres lados libres, dejando abierto el frente acristalado.
 function court(a,b,c,d){
  const rim=(x,z,r,s)=>{
   block(x,z,r,s,-.22,1.15,0xe4d8c8);
   block(x,z,r,s,.93,.018,0xb08d57,'metal');
  };
  if(!plan.glass.some(([x,z,r])=>z===b&&x<r&&r>a&&x<c))rim(a-4,b-4,c+4,b);
  if(!plan.glass.some(([x,z,r])=>z===d&&x<r&&r>a&&x<c))rim(a-4,d,c+4,d+4);
  rim(a-4,b,a,d);
  if(!plan.glass.some(([x,z,r,s])=>x===c&&r===c&&z<d&&s>b))rim(c,b,c+4,d);
 }
 for(const [name,,...p] of plan.rooms)if(name==='patio')court(...p);
 if(plan.court){
  const [a,b,c,d]=plan.court;
  block(a,b,c,d,-.24,.24,0xe3d6c4,'paving');
  court(a,b,c,d);
 }
 if(plan.drive){
  // Villa 5, p. 1. Umbral retranqueado del portón, sin rampa. Al lado
  // se ve el arranque de la escalera peatonal hasta su primer descansillo.
  paving(plan.drive);
  block(238,81,247,96,0,1.48,0xeee7db);
  block(434,83,469,98,0,1.48,0xeee7db);
  block(247,94,434,96,0,.025,0x524e48,'metal');
  for(const x of [180,230])block(x,82,x+4,266,-.24,1.72,0xeee7db);
 }
 pieces.finish();
}
