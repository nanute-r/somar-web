import * as T from '../vendor/three.module.min.js';

// Una malla opaca y una para todos los vidrios. Cada cara tiene su propia
// isla de luz. Se ordenan de mayor a menor altura antes de llenar las filas.
const colors={
 white:0xf9f7f1, stone:0xe4d4bc, graphite:0x474648, frame:0x282828,
 oak:0xbb895d, lawn:0x79894a, paving:0xe4dbcb, water:0x629897,
 roof:0xd9d6cf, rock:0xc5ac8d, voile:0xece4d9, lining:0x756657,
 glass:0x8798a0, rail:0xc9d4d5
};
const names=Object.keys(colors);
const rect=(width,height)=>[[0,0],[width,0],[width,height],[0,height]];
const quad=[0,1,2,0,2,3];
const size=1536;

export function envelope(solar){
 const faces=[],panes=[];
 let layer=0;
 // La densidad depende de la escala del detalle, no del dispositivo.
 function face(type,points,n,uv,idx=quad,density=24){
  const item={type,points,n,uv,idx,density,layer};
  if(type==='glass'||type==='rail')panes.push(item);
  else faces.push(item);
 }
 function upright(a,b,c,d,y,h,type,density){
  const len=Math.hypot(c-a,d-b);
  if(len<.001||h<.001)return;
  face(type,[[a,y,b],[c,y,d],[c,y+h,d],[a,y+h,b]],
   [(b-d)/len,0,(c-a)/len],rect(len,h),quad,density);
 }
 function lid(edges,y,type,density,down=false){
  const rings=edges.map(line=>Array.from({length:line.length/2},(_,i)=>new T.Vector2(line[2*i],line[2*i+1])));
  const ix=T.ShapeUtils.triangulateShape(rings[0],rings.slice(1)).flat();
  const points=rings.flat().map(v=>[v.x,y,v.y]);
  if(!down)ix.reverse();
  face(type,points,[0,down?-1:1,0],points.map(([x,,z])=>[x,z]),ix,density);
 }
 function block(path,y,h,type,top=type,density=22,bottom=type){
  // Las caras laterales siguen el sentido horario en la hoja del plano.
  let area=0;
  const pairs=path.length;
  for(let i=0;i<pairs;i+=2)area+=path[i]*path[(i+3)%pairs]-path[i+1]*path[(i+2)%pairs];
  for(let i=0;i<pairs;i+=2){
   const j=(i+2)%pairs;
   const a=area>0?j:i,b=area>0?i:j;
   upright(path[a],path[a+1],path[b],path[b+1],y,h,type,density);
  }
  if(top)lid([path],y+h,top,density);
  if(bottom)lid([path],y,bottom,Math.min(13,density),true);
 }
 function pack(){
  for(let scale=1;scale>.2;scale*=.9){
   for(const f of faces){
    const xs=f.uv.map(p=>p[0]),ys=f.uv.map(p=>p[1]);
    f.u=Math.min(...xs);f.v=Math.min(...ys);
    f.w=Math.max(...xs)-f.u;f.h=Math.max(...ys)-f.v;
    f.turn=f.h>f.w;
    f.width=Math.ceil(Math.max(f.w,f.h)*f.density*scale)+4;
    f.height=Math.ceil(Math.min(f.w,f.h)*f.density*scale)+4;
   }
   faces.sort((a,b)=>b.height-a.height);
   let x=0,y=0,row=0;
   for(const f of faces){
    if(x+f.width>size){y+=row;row=0;x=0}
    f.x=x;f.y=y;row=Math.max(row,f.height);x+=f.width;
   }
   if(y+row<=size&&faces.every(f=>f.width<=size))return;
  }
  throw new Error('Atlas de fachada insuficiente');
 }
 const uniforms={sun:{value:solar},atlas:{value:null},lit:{value:false},draft:{value:false}};
 function mesh(list,transparent){
  const pos=[],norm=[],uv=[],rgb=[],surface=[],index=[];
  for(const f of list){
   const color=new T.Color(colors[f.type]),start=surface.length;
   for(const [i,p] of f.points.entries()){
    pos.push(...p);norm.push(...f.n);
    rgb.push(color.r,color.g,color.b);surface.push(names.indexOf(f.type));
    if(transparent)uv.push(-1,-1);
    else{
     const u=(f.uv[i][0]-f.u)/f.w,v=(f.uv[i][1]-f.v)/f.h;
     uv.push((f.x+2+(f.turn?v:u)*(f.width-4))/size,(f.y+2+(f.turn?u:v)*(f.height-4))/size);
    }
   }
   for(const j of f.idx)index.push(start+j);
  }
  const g=new T.BufferGeometry();
  for(const [key,values] of Object.entries({position:pos,normal:norm,color:rgb,uv,surface})){
   g.setAttribute(key,new T.Float32BufferAttribute(values,key==='surface'?1:key==='uv'?2:3));
  }
  g.setIndex(index);
  const material=new T.ShaderMaterial({
   uniforms,vertexShader,fragmentShader:transparent?glazing:cladding,vertexColors:true,
   transparent,side:transparent?T.DoubleSide:T.FrontSide,depthWrite:!transparent
  });
  material.forceSinglePass=true;
  return new T.Mesh(g,material);
 }
 function finish(){
  pack();
  // Ordenar solo después de asignar las UV del atlas. Los rangos anidados
  // permiten aislar la parcela sin copiar mallas ni cambiar la luz horneada.
  faces.sort((a,b)=>a.layer-b.layer);
  const ends=[];
  let count=0;
  for(const f of faces)ends[f.layer]=count+=f.idx.length;
  const solid=mesh(faces,false);
  const through=last=>solid.geometry.setDrawRange(0,ends[last]??0);
  return {solid,windows:mesh(panes,true),uniforms,size,through};
 }
 return {block,lid,upright,finish,set layer(value){layer=value}};
}

export function daylight(house,id,redraw){
 const {uniforms,solid,size}=house;
 let disposed=false;
 const url=new URL('./light/'+id+'-house.webp',import.meta.url);
 const texture=new T.TextureLoader().load(url.href,t=>{
  if(disposed||t.image.width!==size||t.image.height!==size)return;
  uniforms.atlas.value=t;
  uniforms.lit.value=true;
  redraw();
 },undefined,()=>{});
 texture.flipY=false;
 texture.generateMipmaps=false;
 texture.minFilter=T.LinearFilter;
 solid.material.addEventListener('dispose',()=>{disposed=true;texture.dispose()});
}

const common=`
uniform vec3 sun;
uniform bool draft;
varying vec3 P,N,V,base;
varying vec2 st;
flat varying int kind;
`;
const vertexShader=common+`
attribute float surface;
void main(){
 P=position;N=normal;kind=int(surface);base=color;st=uv;
 V=vec3(viewMatrix[0].z,viewMatrix[1].z,viewMatrix[2].z);
 gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
}`;
const patterns=`
float hash(vec2 p){
 vec3 v=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
 v+=dot(v,v.yzx+33.33);
 return fract((v.x+v.y)*v.z);
}
float noise(vec2 p){
 vec2 a=floor(p),b=fract(p);
 b=b*b*(3.-2.*b);
 return mix(mix(hash(a),hash(a+vec2(1,0)),b.x),mix(hash(a+vec2(0,1)),hash(a+1.),b.x),b.y);
}
float joint(vec2 p){
 vec2 d=abs(fract(p-.5)-.5)/max(fwidth(p),vec2(.001));
 return 1.-smoothstep(.0,.8,min(d.x,d.y));
}
vec3 environment(vec3 r,vec2 q){
 vec3 sky=mix(vec3(.96,.88,.73),vec3(.38,.60,.81),smoothstep(-.06,.64,r.y));
 float green=noise(q*1.3)*.45+.23*noise(q*4.)+.32*hash(floor(q*23.));
 return mix(vec3(.13,.17,.08)*(.2+green),sky,smoothstep(.25,.28,r.y+.31*green));
}
`;
const glazing=common+patterns+`
void main(){
 vec3 n=gl_FrontFacing?N:-N;
 vec3 r=reflect(-V,n);
 float edge=pow(1.-abs(dot(n,V)),5.);
 float along=abs(n.x)>.5?P.z:P.x;
 vec2 q=vec2(.38*along+3.*(r.x+r.z),P.y*.28);
 vec3 horizon=draft?base:environment(r,q);
 float f=kind==13?.16:.44;
 horizon=mix(horizon,vec3(.70,.83,.98),.23*smoothstep(.0,2.9,mod(P.y,3.22)));
 gl_FragColor=vec4(.26*base+.74*horizon,f+(.87-f)*edge);
 #include <colorspace_fragment>
}`;
const cladding=common+patterns+`
uniform sampler2D atlas;
uniform bool lit;
// Término especular GGX con Fresnel de Schlick y enmascaramiento de Smith.
float highlight(vec3 n,float rough,float f0){
 vec3 h=normalize(V+sun);
 float nh=max(dot(n,h),0.),nv=max(dot(n,V),.001),nl=max(dot(n,sun),.001);
 float a=rough*rough,k=(rough+1.)*(rough+1.)*.125;
 float d=nh*nh*(a*a-1.)+1.;
 float F=f0+(1.-f0)*pow(1.-max(dot(h,V),0.),5.);
 return F*a*a/(12.566*d*d*mix(nv,1.,k)*mix(nl,1.,k));
}
void main(){
 vec3 n=N,c=base;
 vec2 illum=lit?texture2D(atlas,st).rg:vec2(.84,.75);
 vec2 p=abs(n.y)>.5?P.xz:abs(n.x)>.7?P.zy:P.xy;
 float rough=.74,f0=.035;
 if(!draft){
  if(kind==1||kind==6||kind==9){
   vec2 tile=p/(kind==1?vec2(.81,.52):kind==9?vec2(.53,.28):vec2(.90));
   if(kind!=6)tile.x+=.5*mod(floor(tile.y),2.);
   float seed=hash(floor(tile));
   float vein=noise(p*vec2(3.,10.)+noise(p*5.)+seed);
   c*=.86+.17*seed+.15*vein-.19*joint(tile)+.068*(hash(floor(p*145.))-.5);
  }else if(kind==4||kind==10){
   float grain=noise(p*vec2(117.,4.)+noise(p*3.));
   c*=.83+.27*grain;
   if(kind==10)c*=.78+.22*sin(p.x*61.);
   rough=.55;
  }else if(kind==5){
   float turf=.64+.35*noise(p*.72)+.20*noise(p*5.)+.33*hash(floor(p*85.));
   c*=vec3(turf,turf,.9*turf);
  }else if(kind==7){
   vec2 waves=vec2(noise(p*vec2(4.,17.)),noise(p*vec2(11.,5.)))-.5;
   n=normalize(n+vec3(waves.x,0.,waves.y)*.24);
   c*=.91+.23*noise(p*12.+waves*2.);
   vec3 r=reflect(-V,n);
   c=mix(c,environment(r,p*.3),.14+.62*pow(1.-max(.0,dot(V,n)),4.));
   rough=.22;
  }else if(kind==2||kind==3){
   rough=.43;f0=.22;
  }else if(kind==8)c*=1.-.075*joint(p/1.1);
  else c*=.98+.04*hash(floor(p*144.));
 }
 float nl=max(dot(n,sun),0.);
 float ao=illum.r;
 vec3 ambient=mix(vec3(.365,.325,.29),vec3(.46,.54,.68),.5+.5*n.y)*(.095+.905*ao*ao);
 vec3 direct=vec3(1.,.859,.68)*nl*1.07*illum.g;
 vec3 rgb=c*ambient+direct*(c+(draft?0.:highlight(n,rough,f0)));
 rgb=mix(rgb,.81+.19*(1.-exp(-max(rgb-.81,0.)/.19)),step(.81,rgb));
 gl_FragColor=vec4(rgb,1.);
 #include <colorspace_fragment>
}`;
