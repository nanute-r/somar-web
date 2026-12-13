import {unit} from './mesh.js';
import {estate} from './estate.js';
import {camera,studio} from './studio.js';

const vertex=`#version 300 es
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec3 paint;
layout(location=3) in float id;
uniform mat4 camera;
uniform float heights[9];
out vec3 world;
flat out vec3 N;
flat out vec3 albedo;
flat out int kind;
flat out float accent;
void main(){
 int lot=int(id)/16;
 kind=int(id)-16*lot;
 accent=heights[lot];
 world=position+vec3(0.,accent*29.,0.);
 N=normal; albedo=paint;
 gl_Position=camera*vec4(world,1.);
}`;

const fragment=`#version 300 es
precision highp float;
precision highp sampler2DShadow;
uniform mat4 light;
uniform vec3 sun;
uniform float softness;
uniform sampler2DShadow shadow;
in vec3 world;
flat in vec3 N;
flat in vec3 albedo;
flat in int kind;
flat in float accent;
out vec4 color;
void main(){
 float incidence=max(0.,dot(N,sun));
 vec3 q=(light*vec4(world+N*.43,1.)).xyz*.5+.5;
 q.z-=.00041;
 vec2 d=vec2(.00102,0.);
 float exposure=softness==0.?texture(shadow,q):.25*(texture(shadow,q+d.xyy)+texture(shadow,q-d.xyy)+texture(shadow,q+d.yxy)+texture(shadow,q-d.yxy));
 vec3 base=albedo;
 if(kind==5){
  // Siega en el campo y bandas de relieve. No se atribuyen hoyos al proyecto.
  float grass=world.x+.42*world.z+19.*sin(.014*world.z);
  float edge=smoothstep(140.,205.,grass)*(1.-smoothstep(230.,480.,world.x-world.z*.32));
  float stripe=smoothstep(.03,.19,sin(grass*.147));
  float contour=smoothstep(.925,.99,sin(.223*grass-2.));
  base*=.86+.075*stripe+.044*contour;
  base=mix(base,vec3(.284,.318,.267),edge*.35);
 }else if(kind==4)incidence=.08+.83*abs(dot(N,sun));
 if(accent>0.){
  float isGarden=1.-step(.24,world.y-accent*29.);
  base=mix(base,vec3(.93,.754,.492),accent*mix(.2,.75,isGarden));
 }
 vec3 sky=mix(vec3(.524,.475,.43),vec3(.72,.74,.753),.5+.5*N.y);
 vec3 lit=base*(sky+exposure*incidence*vec3(.444,.402,.342));
 color=vec4(lit,1.);
}`;

export function createEstate(canvas,{plots,view,available}){
 const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'low-power'});
 if(!gl)throw new Error('WebGL 2');
 const renderer=studio(gl,estate(plots,available),null,{vertex,fragment});
 const eye=unit(view.eye),sun=unit([-.75,1.08,-.48]);
 const projection=camera(view.center,eye,view.width,view.height,0,1200);
 const light=camera(view.center,sun,1020,1020,0,1160);
 function draw({width,height,lift,fine=true}){
  if(gl.isContextLost())return;
  if(canvas.width!==width)canvas.width=width;
  if(canvas.height!==height)canvas.height=height;
  renderer.render({view:projection,eye,sun,light,lift,fine,shadowSize:fine?1280:512});
 }
 draw.dispose=renderer.dispose;
 return draw;
}
