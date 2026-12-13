import {unit} from './mesh.js';
import {studio,camera} from './studio.js';
import {villa} from './villa.js';

export async function createDay(canvas){
 const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'low-power'});
 if(!gl)throw new Error('WebGL 2');

 // Oclusión difusa de esta misma geometría (cámara ortográfica 40 × 20).
 // El recorrido del sol y las sombras directas se calculan íntegramente en WebGL.
 const response=await fetch(new URL('../../img/boveda.webp',import.meta.url));
 const diffuse=await createImageBitmap(await response.blob(),{imageOrientation:'flipY'});
 const renderer=studio(gl,villa(),diffuse);
 diffuse.close();
 const center=[6.05,3.39,9.43];
 const eye=unit([.424,.213,1]);
 function draw({width,height,t,fine}){
  if(gl.isContextLost())return;
  if(canvas.width!==width)canvas.width=width;
  if(canvas.height!==height)canvas.height=height;
  const scale=Math.min(width/20.15,height/14.96);
  const offset=-.16;
  const view=camera(center,eye,width/scale,height/scale,offset);
  const projection=[width/scale/40,height/scale/20,.5,.5+offset*.5];
  const azimuth=t*1.82-.73;
  const elevation=.295+.725*Math.sin(2.97*t+.29);
  const sun=[Math.sin(azimuth)*Math.cos(elevation),Math.sin(elevation),Math.cos(azimuth)*Math.cos(elevation)];
  const light=camera(center,sun,30,30,0,35);
  const f=Math.max(0,(t-.605)/.395);
  const evening=f*f*(3-2*f);
  renderer.render({view,eye,projection,light,sun,evening,shadowSize:fine?2048:560,fine});
 }
 draw.dispose=renderer.dispose;
 return draw;
}
