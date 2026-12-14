import * as T from '../vendor/three.module.min.js';

// Un solo dibujo opaco por planta. Se conserva el índice de cada pieza
// para compartir vértices, normales de bisel y muestras de iluminación.
const finishes=['matte','oak','fabric','stone','metal','leaf','ceramic','darkwood','rug','tile','parquet','paving','water'];
const cube=new T.BoxGeometry();
export function batch(group,glazed=false){
 const xyz=[],rgb=[],normals=[],types=[],indices=[];
 function add(geometry,color,finish='matte'){
  const {position:p,normal:n}=geometry.attributes,c=new T.Color(color);
  const type=Math.max(0,finishes.indexOf(finish)),offset=xyz.length/3;
  for(let i=0;i<p.count;i++){
   xyz.push(p.getX(i),p.getY(i),p.getZ(i));
   normals.push(n.getX(i),n.getY(i),n.getZ(i));
   rgb.push(c.r,c.g,c.b);
   types.push(type);
  }
  const ix=geometry.index;
  for(let i=0;i<(ix?ix.count:p.count);i++)indices.push(offset+(ix?ix.getX(i):i));
  geometry.dispose();
 }
 function box(x,z,w,d,base,h,color,finish){
  const geometry=finish==='wall'
   ?new T.BoxGeometry(w,h,d,Math.ceil(w/.29),5,Math.ceil(d/.29))
   :cube.clone().scale(w,h,d);
  add(geometry.translate(x,base+h/2,z),color,finish);
 }
 function finish(){
  const g=new T.BufferGeometry();
  g.setAttribute('position',new T.Float32BufferAttribute(xyz,3));
  g.setAttribute('normal',new T.Float32BufferAttribute(normals,3));
  g.setAttribute('color',new T.Float32BufferAttribute(rgb,3));
  g.setAttribute('surface',new T.Uint8BufferAttribute(types,1));
  g.setIndex(indices);
  g.computeBoundingBox();
  const b=g.boundingBox;
  const frame=new T.Vector4(b.min.x-.2,b.min.z-.2,b.max.x-b.min.x+.4,b.max.z-b.min.z+.4);
  const material=glazed?new T.MeshPhongMaterial({
   color:0xa6c5c7,specular:0xffffff,shininess:70,opacity:.17,transparent:true,depthWrite:false
  }):new T.ShaderMaterial({
   vertexColors:true,vertexShader,fragmentShader,
   uniforms:{bake:{value:null},frame:{value:frame},lit:{value:false},draft:{value:false}}
  });
  const mesh=new T.Mesh(g,material);
  group.add(mesh);
  return mesh;
 }
 return {add,box,finish};
}

// Cada atlas contiene la luz del pavimento y después una muestra por
// vértice. Las coordenadas locales conservan las sombras al separar pisos.
export function lighting(mesh,villa,index,redraw){
 const uniforms=mesh.material.uniforms;
 const url=new URL('./light/'+villa+'-'+index+'.webp',import.meta.url);
 let disposed=false;
 const texture=new T.TextureLoader().load(url.href,map=>{
  if(disposed)return;
  const count=mesh.geometry.attributes.position.count;
  if(map.image.height!==1024+Math.ceil(count/1024))return;
  uniforms.bake.value=map;
  uniforms.lit.value=true;
  redraw();
 },undefined,()=>{}); // La luz base permite consultar el modelo sin el atlas.
 texture.flipY=false;
 texture.generateMipmaps=false;
 texture.minFilter=T.LinearFilter;
 mesh.material.addEventListener('dispose',()=>{disposed=true;texture.dispose()});
}

const header=`
uniform sampler2D bake;
uniform vec4 frame;
uniform bool lit,draft;
varying vec3 point,base,N,V;
varying float irradiance;
flat varying int kind;
`;
const vertexShader=header+`
attribute float surface;
void main(){
 point=position;
 kind=int(surface);
 base=color;
 N=normal;
 V=vec3(viewMatrix[0].z,viewMatrix[1].z,viewMatrix[2].z);
 irradiance=.65+.26*normal.y+.12*normal.x-.09*normal.z;
 if(lit){
  float l=texelFetch(bake,ivec2(gl_VertexID%1024,1024+gl_VertexID/1024),0).r;
  irradiance=1.68*l*l;
 }
 gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
}`;

const fragmentShader=header+`
float hash(vec2 p){
 vec3 v=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
 v+=dot(v,v.yzx+33.33);
 return fract((v.x+v.y)*v.z);
}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p);
 f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float seam(vec2 st){
 vec2 d=abs(fract(st-.5)-.5)/max(fwidth(st),vec2(.001));
 return smoothstep(.0,.8,min(d.x,d.y));
}
// Distancia al borde entre dos ondas, en coordenadas de la piscina.
float caustic(vec2 q){
 vec2 cell=floor(q),p=fract(q);
 float first=4.,second=4.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
  vec2 a=vec2(float(i),float(j));
  vec2 v=a+vec2(hash(cell+a),hash(cell+a+13.))-p;
  float d=dot(v,v);
  second=min(second,max(first,d));
  first=min(first,d);
 }
 return 1.-smoothstep(.0,.088,second-first);
}
void main(){
 vec3 n=normalize(N),albedo=base;
 vec2 uv=abs(n.y)>.68?point.xz:abs(n.x)>.68?point.zy:point.xy;
 float exposure=irradiance;
 if(lit&&(kind>=9||kind==8)&&n.y>.6){
  vec2 p=(point.xz-frame.xy)/frame.zw;
  float l=texture2D(bake,p*vec2(1.,1024./float(textureSize(bake,0).y))).r;
  exposure=1.68*l*l;
 }
 if(draft){
  gl_FragColor=vec4(albedo*exposure,1.);
  #include <colorspace_fragment>
  return;
 }
 float gloss=.016;
 if(kind==10||kind==1||kind==7){
  vec2 wood=uv;
  if(kind==10){
   vec2 plank=uv/vec2(.188,1.92);
   plank.y+=hash(vec2(floor(plank.x),2.));
   float band=hash(floor(plank));
   wood.x+=band;
   albedo*=mix(.86,1.1,band)*mix(.76,1.,seam(plank));
  }
  float warp=noise(wood*vec2(12,2));
  float grain=noise(vec2(wood.x*113.+warp*3.,wood.y*3.));
  albedo*=.80+.27*grain+.13*warp;
  gloss=.043;
 }else if(kind==9||kind==11||kind==3){
  vec2 cell=uv/(kind==11?.6:.9);
  float layer=noise(uv*3.);
  float vein=noise(uv*vec2(5.,17.)+layer*2.);
  albedo*=.915+.08*vein+.09*layer;
  if(kind!=3)albedo*=mix(.955,1.045,hash(floor(cell)))*mix(.8,1.,seam(cell));
  gloss=kind==3?.105:.048;
 }else if(kind==2||kind==8){
  albedo*=.91+.18*noise(uv*210.);
  gloss=.009;
 }else if(kind==4||kind==6){
  gloss=kind==4?.42:.14;
 }else if(kind==12){
  vec2 q=uv*vec2(3.7,5.);
  float broad=noise(q*.55);
  float fine=noise(q*vec2(1.47,4.)+broad*2.);
  float rays=caustic(q+vec2(.77*broad,.65*noise(q*.9))+.18*fine);
  albedo=albedo*(.69+.34*broad+.27*fine)+vec3(.055,.123,.115)*rays;
  n=normalize(n+vec3(broad-.5,0.,fine-.5)*.36);
  gloss=.092;
 }
 vec3 reflected=reflect(-V,n);
 float grazing=pow(1.-max(dot(n,V),0.),4.);
 float glint=max(dot(reflected,normalize(vec3(-.42,.79,-.45))),0.);
 float sky=smoothstep(.02,.78,reflected.y);
 float shine=gloss*(.39*sky+1.64*pow(glint,kind==12?160.:36.)+.8*grazing);
 if(kind==12)shine+=.04*smoothstep(.57,.8,reflected.y);
 vec3 warmth=mix(vec3(.94,.958,.982),vec3(1.018,1.,.957),smoothstep(.36,1.18,exposure));
 vec3 c=(albedo*warmth+shine)*exposure;
 c*=mix(.82,1.,smoothstep(.14,.97,exposure));
 // Comprimir solo la zona más clara de los textiles y la piedra al sol.
 vec3 high=max(c-.78,0.);
 c=min(c,vec3(.78))+high/(1.+high*3.8);
 gl_FragColor=vec4(c,1.);
 #include <colorspace_fragment>
}`;
