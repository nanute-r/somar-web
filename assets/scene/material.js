/* Luz directa, cielo y rebote del suelo. El color se expresa en sRGB
   de maqueta. La oclusión de los parasoles se calcula en el mapa de sombras. */
export const vertex=`#version 300 es
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec3 paint;
layout(location=3) in float material;
uniform mat4 camera;
out vec3 world;
flat out vec3 N;
flat out vec3 albedo;
flat out int kind;
void main(){
 world=position; N=normal; albedo=paint; kind=int(material);
 gl_Position=camera*vec4(world,1.);
}`;

export const fragment=`#version 300 es
precision highp float;
precision highp sampler2DShadow;
uniform mat4 light;
uniform vec3 sun,eye;
uniform vec2 resolution;
uniform sampler2D diffuse;
uniform vec4 projection;
uniform float evening, softness;
uniform sampler2DShadow shadow;
in vec3 world;
flat in vec3 N;
flat in vec3 albedo;
flat in int kind;
out vec4 color;

float grain(vec2 p){
 return fract(52.982*fract(dot(p,vec2(.06711,.005837))));
}
float visibility(vec3 p,float incident){
 vec3 q=(light*vec4(p+N*(.009+.024*(1.-incident)),1.)).xyz*.5+.5;
 if(min(q.x,q.y)<.002||max(q.x,q.y)>.998)return 1.;
 q.z-=.00038;
 float v=texture(shadow,q);
 if(softness>0.){
  vec2 t=vec2(softness,0.);
  v=(v+texture(shadow,q+t.xyy)+texture(shadow,q-t.xyy)+texture(shadow,q+t.yxy)+texture(shadow,q-t.yxy))*.2;
 }
 return v;
}
float tile(vec2 p){
 vec2 q=abs(fract(p)-.5);
 vec2 edge=(.5-q)/max(fwidth(p),vec2(.0001));
 return smoothstep(0.,1.,min(edge.x,edge.y));
}
vec3 horizon(vec2 uv){
 float h=uv.y-.405;
 float x=uv.x*4.;
 float ridge=.077+.034*sin(3.4*x)+.013*sin(x*8.)+.004*sin(27.*x)+.002*sin(47.*x);
 vec3 sky=mix(vec3(.972,.971,.961),vec3(.752,.823,.861),smoothstep(.0,.73,h));
 vec3 dusk=mix(vec3(1.,.842,.676),vec3(.414,.473,.57),smoothstep(.05,.68,h));
 vec2 point=vec2(.5+.434*sun.x,.548+.412*sun.y);
 float distanceToSun=length((uv-point)*vec2(resolution.x/resolution.y,1.));
 sky=mix(sky,dusk,evening);
 sky+=mix(vec3(.018,.013,.006),vec3(.104,.062,.027),evening)/(.11+distanceToSun);
 sky=mix(sky,vec3(1.,.992,.953),1.-smoothstep(.032,.035,distanceToSun));
 float mountains=(1.-smoothstep(ridge,ridge+.009,h))*.36+(1.-smoothstep(.48*ridge,.48*ridge+.013,h))*.48;
 vec3 land=mix(vec3(.856,.872,.858),vec3(.565,.54,.558),evening);
 return mix(sky,land,mountains*smoothstep(-.09,.066,h));
}
void main(){
 vec3 p=world;
 vec2 uv=gl_FragCoord.xy/resolution;
 float d=dot(p-vec3(6.,3.,10.),eye);
 float noise=grain(gl_FragCoord.xy)-.5;
 if(kind==5 && d < -14.){
  color=vec4(horizon(uv)+noise*.009,1.);
  return;
 }
 float incident=dot(N,sun);
 if(kind==4)incident=.19+.75*abs(incident);
 incident=clamp(incident,0.,1.);
 float directLight=visibility(p,incident);
 float sky=.5+.5*N.y;
 vec3 ambient=mix(vec3(.646,.619,.582),vec3(.79,.813,.845),sky);
 ambient*=mix(vec3(1.),vec3(.603,.625,.77),evening);
 vec3 beam=mix(vec3(.462,.41,.342),vec3(.788,.433,.177),evening);
 vec3 base=albedo;
 float indirect=texture(diffuse,(uv-projection.zw)*projection.xy+.5).r;
 float occlusion=.28+.72*indirect;
 float alpha=1.;
 if(kind==1){
  vec2 q=vec2(abs(N.x)>.5?p.z:p.x,p.y)*vec2(.96,2.35);
  q.x+=floor(q.y)*.5;
  base*=.952+.094*grain(floor(q))+.051*(tile(q)-1.)+.036*noise;
 }else if(kind==3){
  base*=1.+.04*noise;
 }else if(kind==4){
  base*=.85+.17*smoothstep(-.15,1.4,p.y);
 }else if(kind==5)base*=1.+.036*noise;
 else if(kind==6)base*=.974+.026*tile(p.xz*.86);
 vec3 lit=base*(ambient*occlusion+incident*directLight*beam*mix(.78,1.,indirect));
 if(kind==2){
  // El cielo se refleja en el cristal, al caer la tarde se ilumina el interior.
  vec3 reflected=reflect(-eye,N);
  float tint=reflected.y+.4*reflected.x+.08*sin(p.x*.4);
  float warm=smoothstep(0.,.98,evening);
  float height=p.y>3.35?p.y-3.5:p.y;
  float across=abs(N.x)>.5?p.z:p.x;
  float curtains=smoothstep(.78,.95,abs(cos(across*1.51)));
  vec3 interior=mix(vec3(.207,.222,.209),vec3(1.,.762,.512),warm);
  float recess=smoothstep(.83,.89,fract(across*.43+.07*height));
  float lamp=1.-smoothstep(0.,.86,length(vec2(sin(across*1.42),height-2.14)));
  interior*=.63+.29*smoothstep(0.,1.46,height)-.125*recess+.16*lamp;
  vec3 reflection=mix(vec3(.31,.374,.38),vec3(.888,.843,.74),(.44+tint*.42));
  lit=mix(interior,reflection,(.18+height*.092+incident*directLight*.16)*(1.-.59*warm));
  lit+=vec3(.93,.9,.86)*curtains*(.245+.032*sin(across*53.)+.015*sin(across*81.))*(1.-warm*.77);
  lit+=beam*pow(max(0.,dot(reflected,sun)),32.)*.44;
  lit*=.37+.63*occlusion;
 }else if(kind==8){
  float ripple=sin(32.*p.z+5.*sin(2.*p.x))+sin(61.*p.z+3.*sin(4.*p.x));
  lit=mix(vec3(.31,.418,.43),vec3(.656,.75,.738),smoothstep(12.,17.,p.z));
  lit*=mix(vec3(1.),vec3(.755,.724,.82),evening);
  lit+=vec3(.017)*ripple+directLight*beam*.23;
  float reflection=smoothstep(.48,.59,fract((p.x-eye.x*(p.z-9.))*1.02+.018*ripple));
  lit+=evening*vec3(.255,.158,.068)*reflection;
  lit=mix(lit,vec3(.84,.873,.86),.16*ripple*evening);
  lit*=.54+.49*occlusion;
  alpha=.83;
 }else if(kind==9){
  lit=mix(vec3(.31,.39,.411),vec3(.836,.902,.945),fract(p.y-.49))*(1.-.28*evening);
  alpha=.4;
 }
 if(kind==5){
  float edge=length((uv-projection.zw)*projection.xy);
  vec3 floorTone=mix(vec3(.96,.958,.951),vec3(.456,.435,.465),evening);
  lit=mix(lit,floorTone,smoothstep(.37,.54,edge));
  lit=mix(lit,horizon(uv),1.-smoothstep(-14.,-4.,d));
 }
 lit+=noise*.009;
 color=vec4(lit,alpha);
}`;
