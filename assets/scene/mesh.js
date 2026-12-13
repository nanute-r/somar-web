/* Geometría en metros, Y hacia arriba. Los dos niveles de vegetación comparten la misma arquitectura. */
export const unit=([x,y,z])=>{
 const d=Math.hypot(x,y,z)||1;
 return [x/d,y/d,z/d];
};
export const cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a];
export const diff=([x,y,z],[a,b,c])=>[x-a,y-b,z-c];
export function seed(n){
 return ()=>((n=Math.imul(n,1664525)+1013904223>>>0)/4294967296);
}
export const STONE=1, GLASS=2, WOOD=3, LEAF=4, GRASS=5, PATH=6, WATER=8, RAIL=9;
export function mesh(){
 const solid=[],clear=[],leaves=[],simplified=[];
 const rgb=new Map();
 function face(a,b,c,d,col,mat=0,shade=1,batch){
  if(!rgb.has(col))rgb.set(col,[col>>16,col>>8&255,col&255].map(v=>v/255));
  const [r,g,h]=rgb.get(col);
  const [nx,ny,nz]=unit(cross(diff(b,a),diff(c,a)));
  const out=batch||(mat>=WATER?clear:solid);
  const add=p=>out.push(...p,nx,ny,nz,r*shade,g*shade,h*shade,mat);
  add(a);add(b);add(c);
  if(d){add(a);add(c);add(d)}
 }
 function box(x,y,z,X,Y,Z,color,mat=0){
  const a=[x,y,z],b=[X,y,z],c=[X,Y,z],d=[x,Y,z];
  const e=[x,y,Z],f=[X,y,Z],g=[X,Y,Z],h=[x,Y,Z];
  face(d,h,g,c,color,mat);
  face(a,b,f,e,color,mat);
  face(e,f,g,h,color,mat);
  face(a,d,c,b,color,mat);
  face(a,e,h,d,color,mat);
  face(b,c,g,f,color,mat);
 }
 function rod(a,b,ra,rb,color,n=7,mat=0){
  const axis=unit(diff(b,a));
  const u=unit(cross(axis,Math.abs(axis[0])<.85?[1,0,0]:[0,0,1]));
  const v=cross(axis,u);
  let p,q;
  for(let i=0;i<=n;i++){
   const theta=2*i*Math.PI/n;
   const radial=u.map((x,j)=>x*Math.cos(theta)+v[j]*Math.sin(theta));
   const r=a.map((x,j)=>x+ra*radial[j]),s=b.map((x,j)=>x+rb*radial[j]);
   if(i)face(p,r,s,q,color,mat);
   p=r;q=s;
  }
 }
 return {solid,clear,leaves,simplified,face,box,rod};
}
