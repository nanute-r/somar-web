import {painter} from './painter.js';

export async function mount(canvas,shell,failed){
 const layout=JSON.parse(shell.dataset.layout);
 layout.available=[...shell.querySelectorAll('.pin.av')].map(a=>+a.dataset.lot);
 let awake=false,waiting=false,queued=null,frame=0;
 let settle=0,start=0,target=0,firstDraw=0,limit=425000;
 const lift=new Float32Array(9),from=new Float32Array(9);
 const model=await painter(canvas,present,failed,layout);

 function render(spec){
  if(waiting){queued=spec;return}
  waiting=true;
  if(!firstDraw)firstDraw=performance.now();
  try{model.render(spec)}catch{failed()}
 }
 function present(){
  waiting=false;
  if(!awake)return;
  if(!shell.classList.contains('live')){
   const latency=performance.now()-firstDraw;
   if(latency>13)limit=latency>21?128000:194000;
   shell.classList.add('live');
  }
  if(queued){
   const next=queued;
   queued=null;
   render(next);
  }
 }
 function paint(moving){
  if(!awake)return;
  const w=canvas.clientWidth,h=canvas.clientHeight;
  if(!w||!h)return;
  const scale=moving ? Math.min(devicePixelRatio,1.18,Math.sqrt(limit/(w*h)))
                     : Math.min(1.8,Math.max(devicePixelRatio,1.45));
  render({width:Math.round(w*scale),height:Math.round(h*scale),lift:lift.slice(),fine:!moving});
 }
 function tick(now){
  if(waiting&&limit>128000)limit=Math.max(128000,Math.floor(limit*.88));
  const t=Math.min(1,Math.max(0,(now-start)/340));
  const ease=1-(1-t)**3;
  for(let n=1;n<=8;n++)lift[n]=from[n]+((n===target?1:0)-from[n])*ease;
  paint(true);
  // Al recorrer varias parcelas seguidas solo se afina el plano al detenerse.
  if(t===1)settle=setTimeout(()=>paint(false),90);
  frame=t<1?requestAnimationFrame(tick):0;
 }
 function change(){
  target=Number(shell.dataset.selected)||0;
  if(!awake)return;
  clearTimeout(settle);
  from.set(lift);
  start=performance.now();
  if(!frame)frame=requestAnimationFrame(tick);
 }
 const size=new ResizeObserver(()=>paint(false));
 shell.addEventListener('lotchange',change);
 function resume(){
  if(awake)return;
  awake=true;
  target=Number(shell.dataset.selected)||0;
  lift.fill(0);
  if(target)lift[target]=1;
  size.observe(canvas);
 }
 function pause(){
  awake=false;cancelAnimationFrame(frame);clearTimeout(settle);size.disconnect();
  frame=0;queued=null;
 }
 function dispose(){
  pause();shell.removeEventListener('lotchange',change);model.dispose();
 }
 return {resume,pause,dispose};
}
