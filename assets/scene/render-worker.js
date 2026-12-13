/* Tanto la luz como las parcelas usan la misma superficie. Solo se importa
   la geometría de la página que ha entrado en el área visible. */
const canvas=new OffscreenCanvas(1,1);
canvas.addEventListener('webglcontextlost',event=>{
 event.preventDefault();
 postMessage({lost:true});
});

async function start(layout){
 const render=layout
  ? (await import('./survey.js')).createEstate(canvas,layout)
  : await (await import('./sun.js')).createDay(canvas);
 self.onmessage=({data})=>{
  try{
   render(data);
   const frame=canvas.transferToImageBitmap();
   postMessage({frame},[frame]);
  }catch{
   postMessage({lost:true});
  }
 };
 postMessage({ready:true});
}
self.onmessage=({data})=>start(data).catch(()=>postMessage({ready:false}));
