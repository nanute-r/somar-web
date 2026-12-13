/* Un solo fotograma en vuelo. Los sucesivos eventos de desplazamiento
   se condensan en la posición más reciente en day.js. */
import {createDay} from './sun.js';

const canvas=new OffscreenCanvas(1,1);
canvas.addEventListener('webglcontextlost',event=>{
 event.preventDefault();
 postMessage({lost:true});
});

async function start(){
 const render=await createDay(canvas);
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
start().catch(()=>postMessage({ready:false}));
