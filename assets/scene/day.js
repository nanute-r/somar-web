import {painter} from './painter.js';

/* El desplazamiento es nativo. Un control de rango permite recorrer la misma
   luz con el dedo o el teclado, sin mover la página. */
export async function mount(canvas,shell,failed){
 const slider=shell.querySelector('input');
 const stay=shell.querySelector('.sun-stay');
 const events=new AbortController();
 const options={signal:events.signal,passive:true};
 let awake=false,frame=0,timer=0,last=-1,t=0,scale=1,previous=0,slow=0;
 let busy=false,queued=null,manual=false,firstDraw=0;
 const model=await painter(canvas,present,failed);
 function present(){
  busy=false;
  if(!awake)return;
  if(!shell.classList.contains('live')){
   // La latencia real de la primera imagen orienta la resolución en movimiento.
   const latency=performance.now()-firstDraw;
   scale=latency>92 ? .44 : latency>44 ? .72 : 1;
   shell.classList.add('live');
   slider.disabled=false;
  }
  if(queued){
   const next=queued;
   queued=null;
   render(next);
  }
 }
 function render(spec){
  if(busy){queued=spec;return}
  busy=true;
  if(!firstDraw)firstDraw=performance.now();
  try{model.render(spec)}catch{failed()}
 }
 function paint(fine){
  if(!awake)return;
  const w=canvas.clientWidth,h=canvas.clientHeight;
  if(!w||!h)return;
  const dpr=fine?Math.min(Math.max(devicePixelRatio,1.45),1.7):Math.min(devicePixelRatio,1.26);
  const budget=fine?1780000:380000*scale;
  const ratio=Math.min(dpr,Math.sqrt(budget/(w*h)),2400/w);
  const width=Math.round(w*ratio),height=Math.round(h*ratio);
  last=t;
  render({width,height,t,fine});
 }
 function settle(){
  previous=0;slow=0;
  paint(true);
 }
 function tick(now){
  frame=0;
  if(!awake||last===t)return;
  if(previous&&(busy||now-previous>23)&&++slow>=4){
   scale=Math.max(.44,scale*.75);slow=0;
  }
  previous=now;
  paint(false);
  clearTimeout(timer);
  timer=setTimeout(settle,165);
 }
 function change(value){
  t=value;
  if(!frame&&awake)frame=requestAnimationFrame(tick);
 }
 function progress(){
  const rect=shell.getBoundingClientRect();
  const length=Math.max(rect.height-stay.offsetHeight,canvas.clientHeight*.59);
  const f=Math.max(0,Math.min(1,-rect.top/length));
  slider.value=Math.round(100*f);
  return f;
 }
 function scroll(){
  if(awake&&!manual)change(progress());
 }
 function resize(){
  if(!awake)return;
  shell.classList.toggle('fits',stay.offsetHeight<=innerHeight+5);
  if(last<0)t=progress();
  settle();
 }
 const size=new ResizeObserver(resize);
 // Desplazar el foco nativo hasta el control no debe anular Inicio y Fin.
 const release=()=>{manual=false};
 slider.addEventListener('input',()=>{
  manual=true;
  change(slider.valueAsNumber/100);
 },options);
 slider.addEventListener('blur',release,options);
 window.addEventListener('wheel',release,options);
 window.addEventListener('pointerdown',release,options);
 window.addEventListener('scroll',scroll,options);
 function pause(){
  awake=false;size.disconnect();cancelAnimationFrame(frame);clearTimeout(timer);
  frame=0;previous=0;queued=null;
 }
 function resume(){
  if(awake)return;
  awake=true;
  if(last>=0&&!manual)t=progress();
  size.observe(stay);size.observe(canvas);
 }
 function dispose(){
  pause();events.abort();model.dispose();slider.disabled=true;
  shell.classList.remove('fits');
 }
 return {resume,pause,dispose};
}
