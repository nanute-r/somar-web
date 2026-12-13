/* En navegadores sin WebGL fuera del hilo principal se usa el mismo
   modelo y el mismo shader, directamente sobre el lienzo de la página. */
export async function painter(canvas,present,failed,layout=null){
 if('OffscreenCanvas' in window&&'ImageBitmapRenderingContext' in window&&'Worker' in window){
  const worker=new Worker(new URL('./render-worker.js',import.meta.url),{type:'module'});
  worker.postMessage(layout);
  const ready=await new Promise(resolve=>{
   worker.onerror=e=>{e.preventDefault();resolve(false)};
   worker.onmessage=({data})=>resolve(data.ready);
  });
  const target=ready&&canvas.getContext('bitmaprenderer');
  if(target){
   worker.onerror=failed;
   worker.onmessage=({data})=>{
    if(data.lost){failed();return}
    if(canvas.width!==data.frame.width)canvas.width=data.frame.width;
    if(canvas.height!==data.frame.height)canvas.height=data.frame.height;
    target.transferFromImageBitmap(data.frame);
    present();
   };
   return {render:data=>worker.postMessage(data),dispose:()=>worker.terminate()};
  }
  worker.terminate();
 }
 const draw=layout
  ? (await import('./survey.js')).createEstate(canvas,layout)
  : await (await import('./sun.js')).createDay(canvas);
 return {render(data){draw(data);present()},dispose:draw.dispose};
}
