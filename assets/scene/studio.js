/* Proyección ortográfica y mapa de profundidad solar. No hay bucle de
   animación aquí. Solo se dibuja al cambiar la luz o la ventana. */
import {unit,cross} from './mesh.js';
import {vertex,fragment} from './material.js';

export function camera(center,eye,width,height,offset=0,depth=80){
 const right=unit(cross([0,1,0],eye)),up=cross(eye,right);
 const m=new Float32Array(16);
 for(const [row,axis,factor] of [[0,right,2/width],[1,up,2/height],[2,eye,-1/depth]]){
  for(let j=0;j<3;j++){
   m[row+j*4]=axis[j]*factor;
   m[row+12]-=factor*axis[j]*center[j];
  }
 }
 m[13]+=offset;
 m[15]=1;
 return m;
}

function program(gl,vs,fs){
 const result=gl.createProgram();
 for(const [type,source] of [[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){
  const shader=gl.createShader(type);
  gl.shaderSource(shader,source);gl.compileShader(shader);
  gl.attachShader(result,shader);gl.deleteShader(shader);
 }
 gl.linkProgram(result);
 if(!gl.getProgramParameter(result,gl.LINK_STATUS)){
  const message=gl.getAttachedShaders(result).map(s=>gl.getShaderInfoLog(s)).join(' ');
  gl.deleteProgram(result);
  throw new Error(message);
 }
 return result;
}

export function studio(gl,model,diffuse,shaders={vertex,fragment}){
 const scene=program(gl,shaders.vertex,shaders.fragment);
 const depth=program(gl,shaders.vertex,`#version 300 es
 precision highp float;
 void main(){}`);
 const uniforms={};
 for(const name of ['camera','light','sun','eye','resolution','evening','softness','projection']){
  uniforms[name]=gl.getUniformLocation(scene,name);
 }
 const depthCamera=gl.getUniformLocation(depth,'camera');
 const heights=[depth,scene].map(pass=>gl.getUniformLocation(pass,'heights[0]'));
 const buffer=gl.createBuffer();
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
 const details=model.leaves.length/10,opaque=model.solid.length/10,proxy=model.simplified.length/10;
 const end=details+opaque+proxy,translucent=model.clear.length/10;
 const data=new Float32Array(10*(end+translucent));
 data.set(model.leaves);data.set(model.solid,10*details);
 data.set(model.simplified,10*(details+opaque));data.set(model.clear,10*end);
 gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
 for(let i=0;i<4;i++){
  gl.enableVertexAttribArray(i);
  gl.vertexAttribPointer(i,i===3?1:3,gl.FLOAT,false,40,i*12);
 }
 let ambient;
 if(diffuse){
  ambient=gl.createTexture();
  gl.activeTexture(gl.TEXTURE1);
  gl.bindTexture(gl.TEXTURE_2D,ambient);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,diffuse);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  gl.useProgram(scene);
  gl.uniform1i(gl.getUniformLocation(scene,'diffuse'),1);
  gl.activeTexture(gl.TEXTURE0);
 }
 const map=gl.createTexture(),fbo=gl.createFramebuffer();
 gl.bindTexture(gl.TEXTURE_2D,map);
 for(const [key,value] of [
  [gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],
  [gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],
  [gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]
 ])gl.texParameteri(gl.TEXTURE_2D,key,value);
 gl.bindFramebuffer(gl.FRAMEBUFFER,fbo);
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,map,0);
 gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);
 let lastSize=0;
 gl.enable(gl.DEPTH_TEST);
 gl.clearColor(.96,.965,.97,1);
 function render({view,eye,projection,sun,light,evening=0,shadowSize=1536,fine=true,lift}){
  const {width,height}=gl.canvas;
  gl.bindFramebuffer(gl.FRAMEBUFFER,fbo);
  if(lastSize!==shadowSize){
   gl.texImage2D(gl.TEXTURE_2D,0,gl.DEPTH_COMPONENT24,shadowSize,shadowSize,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);
   if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw new Error('WebGL framebuffer');
   lastSize=shadowSize;
  }
  gl.viewport(0,0,shadowSize,shadowSize);gl.clear(gl.DEPTH_BUFFER_BIT);
  gl.useProgram(depth);
  if(lift)gl.uniform1fv(heights[0],lift);
  gl.uniformMatrix4fv(depthCamera,false,light);
  gl.enable(gl.POLYGON_OFFSET_FILL);
  gl.polygonOffset(1,1);
  gl.drawArrays(gl.TRIANGLES,fine?0:details,opaque+(fine?details:proxy));
  gl.disable(gl.POLYGON_OFFSET_FILL);
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);
  gl.viewport(0,0,width,height);
  gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  gl.useProgram(scene);
  if(lift)gl.uniform1fv(heights[1],lift);
  gl.uniformMatrix4fv(uniforms.camera,false,view);
  gl.uniformMatrix4fv(uniforms.light,false,light);
  gl.uniform3fv(uniforms.sun,sun);
  gl.uniform3fv(uniforms.eye,eye);
  gl.uniform2f(uniforms.resolution,width,height);
  if(projection)gl.uniform4fv(uniforms.projection,projection);
  gl.uniform1f(uniforms.evening,evening);
  gl.uniform1f(uniforms.softness,fine?1.32/shadowSize:0);
  gl.drawArrays(gl.TRIANGLES,0,details+opaque);
  if(translucent){
   gl.enable(gl.BLEND);gl.depthMask(false);
   gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
   gl.drawArrays(gl.TRIANGLES,end,translucent);
   gl.depthMask(true);gl.disable(gl.BLEND);
  }
 }
 function dispose(){
  if(ambient)gl.deleteTexture(ambient);
  gl.deleteBuffer(buffer);gl.deleteTexture(map);gl.deleteFramebuffer(fbo);
  gl.deleteProgram(scene);gl.deleteProgram(depth);
 }
 return {render,dispose};
}
