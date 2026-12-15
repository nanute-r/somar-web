{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;
const reducedMotion=matchMedia('(prefers-reduced-motion:reduce)');

/* Reservar la esquina a la lectura y a los controles cuando no hay margen.
   El contacto sigue accesible con Tab. La barra de las villas tiene su propio espacio. */
const floating=$('.wa');
if(floating&&'IntersectionObserver' in window){
 const bar=floating.classList.contains('villa-contact');
 floating.classList.add('floating');
 let corner;
 function watchCorner(){
  corner?.disconnect();
  corner=null;
  floating.classList.remove('resting');
  if(innerWidth>=1240||(bar&&innerWidth<=900))return;
  const {top,left}=floating.getBoundingClientRect();
  const hits=new Set();
  corner=new IntersectionObserver((changes,observer)=>{
   if(observer!==corner)return;
   for(const {target,isIntersecting} of changes){
    if(isIntersecting)hits.add(target);
    else hits.delete(target);
   }
   floating.classList.toggle('resting',hits.size>0);
  },{rootMargin:`-${Math.max(0,top-4)}px 0px 0px -${Math.max(0,left-4)}px`});
  const content=[
   'h1,h2,h3,p,dl,summary,button,input,select,figcaption,.row a,.text-link',
   '.card .go,.card .tag,.crumbs,.stats>div>span,.data,.kpis,.cmap,.survey',
   '.chron-top,.partners,.ficha,.arch,.cos,.hmeta,.pager,.distances'
  ].join(',');
  $$(`main :is(${content}),.foot a,.foot p`).forEach(el=>corner.observe(el));
 }
 watchCorner();
 window.addEventListener('resize',watchCorner,{passive:true});
}


/* Dos vistas de la misma fachada. Una sola posición para ratón, tacto y teclado. */
const comparison=$('.drawing');
if(comparison){
 const slider=$('input',comparison),drawing=$('.outline',comparison);
 const position=()=>comparison.style.setProperty('--cut',slider.value+'%');
 drawing.decode().then(()=>{
  position();
  slider.addEventListener('input',position);
  window.addEventListener('pageshow',position);
  slider.hidden=drawing.hidden=$('figcaption span',comparison).hidden=false;
 }).catch(()=>{}); // La infografía y el enlace funcionan por sí solos.
}

/* Mejora progresiva de maquetas. La imagen es la primera pintura y el
   respaldo permanente. No se importa el modelo si no se puede mostrar. */
function enhanceModel(shell,entry){
 const canvas=$('canvas',shell),poster=$('img',shell);
 if(typeof WebGL2RenderingContext==='undefined'||!('IntersectionObserver' in window)||!('ResizeObserver' in window)||
    navigator.connection?.saveData||navigator.deviceMemory<=2||navigator.hardwareConcurrency<2)return;
 let inView=false,pending=false,lost=false,failed=false,scene;
 const enabled=()=>!lost&&!failed&&!reducedMotion.matches;
 const visible=()=>enabled()&&inView&&!document.hidden;
 const pause=()=>scene?.pause();
 function stop(){
  scene?.dispose();
  scene=null;
  shell.classList.remove('live');
 }
 async function sync(){
  if(!enabled()){stop();return}
  if(!visible()){pause();return}
  if(scene){scene.resume();return}
  if(pending)return;
  pending=true;
  try{
   await poster.decode();
   await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
   if(!visible())return;
   const module=await import(entry);
   if(!enabled())return;
   scene=await module.mount(canvas,shell,()=>{failed=true;stop()});
   if(!enabled()){stop();return}
   if(visible())scene.resume();
  }catch{
   failed=!lost;
   stop();
  }finally{
   pending=false;
  }
 }
 canvas.addEventListener('webglcontextlost',event=>{
  event.preventDefault();lost=true;stop();
 });
 canvas.addEventListener('webglcontextrestored',()=>{lost=false;failed=false;sync()});
 new IntersectionObserver(([e])=>{inView=e.isIntersecting;sync()}).observe(canvas);
 document.addEventListener('visibilitychange',sync);
 reducedMotion.addEventListener('change',sync);
 window.addEventListener('pageshow',sync);
 window.addEventListener('pagehide',pause);
}
/* La ficha solo solicita Three.js tras pulsar el botón. El plano en HTML
   sigue accesible si el dispositivo no ofrece WebGL o falla la descarga. */
/* Cada enlace solo contiene el estado público de la visita. */
const visitParams=new URLSearchParams(location.search);
const intent=$('dialog.intent');
if(intent?.showModal){
 for(const link of $$('[data-intent]')){
  link.setAttribute('aria-haspopup','dialog');
  link.addEventListener('click',e=>{
   if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
   e.preventDefault();
   intent.showModal();
  });
 }
}
for(const control of $$('.share-control')){
 const button=$('button',control),status=$('[role=status]',control),manual=$('input',control);
 let timer;
 control.hidden=false;
 button.addEventListener('click',async()=>{
  clearTimeout(timer);
  status.replaceChildren();
  manual.hidden=true;
  const link=new URL(location.pathname,location.origin);
  link.searchParams.set('lang',root.lang);
  const drawing=$('.site-drawing');
  if(drawing){
   if(drawing.dataset.selected)link.searchParams.set('parcela',drawing.dataset.selected);
   link.hash='masterplan';
  }
  if(studio?.dataset.level){
   link.searchParams.set('planta',studio.dataset.level);
   if(studio.dataset.room)link.searchParams.set('estancia',studio.dataset.room);
  }
  if(navigator.share&&matchMedia('(pointer:coarse), (max-width:760px)').matches){
   try{await navigator.share({title:document.title,url:link.href});return}
   catch(error){if(error.name==='AbortError')return}
  }
  try{
   await navigator.clipboard.writeText(link.href);
   status.replaceChildren($('template',control).content.cloneNode(true));
   timer=setTimeout(()=>status.replaceChildren(),2600);
  }catch{
   manual.value=link.href;
   manual.hidden=false;
   manual.select();
  }
 });
}

const studio=$('#studio');
if(studio&&studio.showModal){
 const trigger=$('[data-explore]'),canvas=$('canvas',studio),tools=$('.studio-tools',studio);
 const status=$('.model-space [role=status]',studio),fallback=$('.studio-fallback',studio);
 const still=$('.studio-still',studio),help=$('#studio-help');
 const levels=$$('[data-floor]',studio),model=studio.dataset.model;
 let session=0,dispose,load;
 function selectLevel(value){
  studio.dataset.level=value;
  studio.dataset.room='';
  for(const button of levels)button.setAttribute('aria-pressed',button.dataset.floor===value);
 }
 function staticLevel(value){
  selectLevel(value);
  still.alt=$('[data-floor="'+value+'"]',studio).innerText+' · '+$('#studio-title',studio).textContent;
  still.src=model?levels.find(b=>b.dataset.floor===value).dataset.still:still.dataset.base+(value==='-1'?'all':value)+'.webp';
  still.hidden=false;
 }
 for(const button of levels)button.addEventListener('click',()=>{
  if(!fallback.hidden)staticLevel(button.dataset.floor);
  else if(!status.hidden)selectLevel(button.dataset.floor);
 });
 function unavailable(){
  if(!studio.open)return;
  load?.abort();load=null;
  dispose?.();dispose=null;
  status.hidden=canvas.hidden=tools.hidden=help.hidden=true;
  fallback.hidden=false;
  staticLevel(studio.dataset.level||'-1');
 }
 trigger.hidden=false;
 if(levels.some(b=>b.dataset.floor===visitParams.get('planta'))){
  selectLevel(visitParams.get('planta'));
  if(!model){
   studio.dataset.room=visitParams.get('estancia')||'';
   requestAnimationFrame(()=>trigger.click());
  }
 }
 trigger.addEventListener('click',async()=>{
  const id=++session;
  status.hidden=help.hidden=false;
  fallback.hidden=still.hidden=true;
  studio.showModal();
  try{
   if(navigator.connection?.saveData||(!model&&(navigator.deviceMemory<2||navigator.hardwareConcurrency<2))){
    unavailable();return;
   }
   const gl=canvas.getContext('webgl2',{antialias:!model,alpha:true,powerPreference:'low-power'});
   if(!gl||gl.isContextLost()){unavailable();return}
   if(model){
    // Un enlace compartido preselecciona la planta. Solo el botón descarga el GLB.
    load=new AbortController();
    const {signal}=load;
    const viewer=await import('./scene/chilches.js?v='+studio.dataset.version);
    if(signal.aborted)return;
    const mounted=await viewer.mount(studio,gl,signal);
    if(signal.aborted||!studio.open||id!==session){mounted?.();return}
    dispose=mounted;
    status.hidden=true;
    tools.hidden=canvas.hidden=false;
    return;
   }
   const [viewer,{default:plan}]=await Promise.all([
    import('./villas/viewer.js?v=13'),import('./villas/'+studio.dataset.villa+'.js?v=13')
   ]);
   if(!studio.open||id!==session||!fallback.hidden)return;
   status.hidden=true;
   tools.hidden=canvas.hidden=false;
   dispose=viewer.mount(studio,plan,gl);
  }catch{if(id===session)unavailable()}
 });
 studio.addEventListener('close',()=>{
  session++;
  load?.abort();load=null;
  dispose?.();dispose=null;
  canvas.hidden=tools.hidden=true;
 });
 $('.studio-close',studio).addEventListener('click',()=>studio.close());
 $('a',fallback).addEventListener('click',()=>studio.close());
 canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();unavailable()});
}

/* Solo el ratón precisa el aro de la foto y el pequeño desplazamiento del botón.
   El cursor del sistema y las zonas pulsables siguen siendo los nativos. */
const finePointer=matchMedia('(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference) and (forced-colors:none)');
let detachPointer;
function desktopFeedback(){
 detachPointer?.();
 if(!finePointer.matches)return;
 const ring=document.createElement('span');
 ring.className='photo-ring';
 ring.setAttribute('aria-hidden','true');
 const events=new AbortController(),options={signal:events.signal,passive:true};
 let active,bounds,x,y,frame=0;
 function clear(){
  if(!active)return;
  cancelAnimationFrame(frame);
  frame=0;
  active?.style.removeProperty('--pull');
  active=bounds=null;
  ring.classList.remove('active');
 }
 function draw(){
  frame=0;
  if(bounds){
   const u=(x-bounds.left)/bounds.width-.5,v=(y-bounds.top)/bounds.height-.5;
   active.style.setProperty('--pull',(u*8).toFixed(2)+'px '+(v*5).toFixed(2)+'px');
  }else{
   ring.style.transform='translate3d('+x+'px,'+y+'px,0)';
   ring.classList.add('active');
  }
 }
 document.addEventListener('pointermove',e=>{
  if(e.pointerType!=='mouse'||e.buttons){clear();return}
  const target=e.target.closest('main a.btn, main [data-gal], a.card:not(.ghost) .ph, a.hcard .ph, a [data-share]');
  if(!target){if(active)clear();return}
  if(target!==active){
   clear();
   active=target;
   if(target.matches('a.btn'))bounds=target.getBoundingClientRect();
   else if(!ring.isConnected)document.body.append(ring);
  }
  x=e.clientX;y=e.clientY;
  if(!frame)frame=requestAnimationFrame(draw);
 },options);
 for(const event of ['blur','pagehide','keydown','pointerdown','resize'])window.addEventListener(event,clear,options);
 document.addEventListener('pointerleave',clear,options);
 document.addEventListener('scroll',clear,{...options,capture:true});
 detachPointer=()=>{clear();events.abort();ring.remove()};
}
finePointer.addEventListener('change',desktopFeedback);
desktopFeedback();

/* Cada titular conserva su texto, espacios y nodos de idioma. */
const title=$('main h1');
if(title&&!reducedMotion.matches){
 const walker=document.createTreeWalker(title,NodeFilter.SHOW_TEXT);
 const nodes=[];
 while(walker.nextNode())nodes.push(walker.currentNode);
 let order=0,language;
 for(const node of nodes){
  // La cursiva continúa la frase. Cada traducción comienza en la primera palabra.
  const group=node.parentElement.closest('[lang]');
  if(group!==language){language=group;order=0}
  const parts=node.textContent.split(/(\s+)/).map(word=>{
   if(!word.trim())return word;
   const span=document.createElement('span');
   span.className='word';
   span.textContent=word;
   span.style.setProperty('--order',Math.min(order++,9));
   return span;
  });
  node.replaceWith(...parts);
 }
}

/* Navegación nativa, también al volver desde una ficha. */
function sharePhoto(event,other){
 const transition=event.viewTransition;
 if(!transition)return;
 if(reducedMotion.matches){transition.skipTransition();return}
 if(!other)return;
 const url=new URL(other,location.href);
 if(url.origin!==location.origin||url.pathname===location.pathname)return;
 // En inicio puede haber dos enlaces a la misma ficha. Comparte el encuadre visible.
 const card=$$('a.card:not(.ghost) .ph, a.hcard .ph, .mcard:not([inert]) [data-share], .spanel [data-share]').find(image=>{
  if(image.closest('a').pathname!==url.pathname)return false;
  const box=image.getBoundingClientRect();
  return box.bottom>0&&box.top<innerHeight;
 });
 const header=$('.hero .bg:not(.slides), .hph');
 const photo=card||header;
 if(!photo)return;
 if(!card&&!location.pathname.startsWith(url.pathname)&&!url.pathname.endsWith('/inversores/'))return;
 const box=photo.getBoundingClientRect();
 if(box.bottom<=0||box.top>=innerHeight)return;
 const name='project-'+(card?url.pathname:location.pathname).split('/').filter(Boolean).at(-1);
 photo.style.viewTransitionName=name;
 const copy=photo===header&&photo.closest('.hero')?.querySelector('.in');
 if(copy)copy.style.viewTransitionName='cover-copy';
 const clear=()=>{
  photo.style.removeProperty('view-transition-name');
  if(copy)copy.style.removeProperty('view-transition-name');
 };
 transition.finished.then(clear,clear);
}
window.addEventListener('pageswap',event=>sharePhoto(event,event.activation?.entry?.url));
window.addEventListener('pagereveal',event=>sharePhoto(event,window.navigation?.activation?.from?.url||document.referrer));

/* portada: imágenes que se suceden */
const slideContainer=$('.slides');
if(slideContainer){
 let index=0,timer,playing;
 const advance=async()=>{
  const started=timer;
  const pending=$('template',slideContainer);
  if(pending)pending.replaceWith(pending.content);
  const slides=$$('img',slideContainer),next=(index+1)%slides.length;
  const decoded=await slides[next].decode().then(()=>true,()=>false);
  if(!playing||timer!==started)return;
  if(decoded){
   $('img.on',slideContainer).classList.remove('on');
   slides[next].classList.add('on');
  }
  index=next;
  timer=setTimeout(advance,6500);
 };
 const update=on=>{
  playing=on;
  clearTimeout(timer);
  timer=on?setTimeout(advance,6500):undefined;
 };
 let inView=true;
 const sync=()=>update(inView&&!document.hidden&&!reducedMotion.matches);
 if('IntersectionObserver' in window){
  const io=new IntersectionObserver(([entry])=>{inView=entry.isIntersecting;sync()});
  io.observe(slideContainer);
 }
 document.addEventListener('visibilitychange',sync);
 reducedMotion.addEventListener('change',sync);
 sync();
}

/* Las zonas SVG, los enlaces HTML y la comparativa tienen una sola selección.
   El modelo 3D es opcional. La lista y las fichas siguen siendo enlaces. */
const survey=$('.survey');
if(survey){
 const drawing=$('.site-drawing',survey),info=$('.selected-info',survey);
 const pins=$$('[data-lot]',survey);
 const parts=$$('[data-lot],[data-area],[data-column],[data-listing]',survey);
 const number=el=>el?.dataset.lot||el?.dataset.area||el?.dataset.column||el?.dataset.listing;
 const pinFor=n=>pins.find(pin=>pin.dataset.lot===n);
 let active='',touch=false,lastTap='';
 function select(n){
  if(active===n)return;
  active=n;
  drawing.dataset.selected=n;
  parts.forEach(el=>el.classList.toggle('selected',number(el)===n));
  const link=pinFor(n);
  $('.legend',survey).hidden=!!link;
  info.hidden=!link;
  if(link){
   const available=link.classList.contains('av');
   $('strong span',info).textContent=n;
   $$('[data-sold]',info).forEach(el=>el.hidden=available);
   $$('[data-available]',info).forEach(el=>el.hidden=!available);
   $('.lot-link',info).href=available?link.href:'#villas';
  }
  drawing.dispatchEvent(new Event('lotchange'));
 }
 function item(e){
  return e.target.closest('[data-lot],[data-area],[data-column],[data-listing]');
 }
 survey.addEventListener('pointerover',e=>{
  const el=item(e);
  if(el&&e.pointerType==='mouse')select(number(el));
 });
 survey.addEventListener('focusin',e=>{
  const el=item(e);
  if(el)select(number(el));
 });
 survey.addEventListener('pointerdown',e=>{
  if(e.target.closest('.share-control'))return;
  touch=e.pointerType!=='mouse';
  if(!item(e)&&!e.target.closest('.plot-key')){lastTap='';select('')}
 });
 survey.addEventListener('click',e=>{
  const el=item(e);
  if(!el)return;
  const n=number(el),link=pinFor(n);
  select(n);
  if(el.matches('[data-column],[data-listing]'))return;
  if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  const preview=touch&&e.detail!==0&&lastTap!==n;
  lastTap=n;
  if(preview||!link.classList.contains('av')){e.preventDefault();return}
  if(el!==link)link.click();
 });
 survey.addEventListener('keydown',e=>{
  if(e.key==='Escape'){
   if(e.target.closest('.lot-link'))pinFor(active)?.focus({preventScroll:true});
   select('');lastTap='';return;
  }
  const i=pins.indexOf(e.target);
  if(i<0)return;
  const next={ArrowUp:i-1,ArrowLeft:i-1,ArrowDown:i+1,ArrowRight:i+1,Home:0,End:pins.length-1}[e.key];
  if(next!==undefined){
   e.preventDefault();
   pins[(next+pins.length)%pins.length].focus();
  }
 });
 if('IntersectionObserver' in window){
  new IntersectionObserver(([entry])=>survey.classList.toggle('in-view',entry.isIntersecting)).observe(survey);
 }
 const initialLot=visitParams.get('parcela');
 if(initialLot&&pinFor(initialLot))select(initialLot);
 enhanceModel(drawing,'./scene/plots.js');
}


/* Carril de interiores */
$$('[data-rail]').forEach(w=>{
 const rail=$('.rail',w),items=$$('figure',rail);
 $$('[data-dir]',w).forEach(b=>b.addEventListener('click',()=>{
  const offset=items[0].offsetLeft;
  const remaining=items.map(it=>it.offsetLeft-offset-rail.scrollLeft);
  const delta=b.dataset.dir==='1'?remaining.find(n=>n>2):remaining.findLast(n=>n<-2);
  if(delta!==undefined)rail.scrollBy({left:delta,behavior:reducedMotion.matches?'instant':'smooth'});
 }));
});

/* filtros de proyectos */
const chips=$('#chips');
if(chips){
 const cards=$$('[data-cat]'),buttons=$$('button',chips);
 const apply=cat=>{
  buttons.forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===cat));
  cards.forEach(card=>card.hidden=!(cat==='all'||card.dataset.cat===cat));
 };
 const fromHash=()=>{
  const hash=location.hash.slice(1);
  apply(buttons.find(b=>b.dataset.c===hash)?.dataset.c??'all');
 };
 buttons.forEach(b=>b.addEventListener('click',()=>{
  const url=new URL(location.href);
  url.hash=b.dataset.c==='all'?'':b.dataset.c;
  history.replaceState(null,'',url);
  apply(b.dataset.c);
 }));
 window.addEventListener('hashchange',fromHash);
 fromHash();
 chips.removeAttribute('inert');
}

/* Contacto. El texto se conserva hasta que FormSubmit confirme la recepción. */
const form=$('#form');
if(form){
 const topic=$('#f-topic'),nameField=$('#f-name'),contactField=$('#f-contact'),messageField=$('#f-msg');
 const requested=new URLSearchParams(location.search).get('interes');
 const selected=[...topic.options].find(o=>o.value===requested);
 if(selected)selected.defaultSelected=selected.selected=true;
 const show=id=>$$('[role=status] > span',form).forEach(span=>span.hidden=span.id!==id);
 const isEmail=value=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
 function validate(field){
  const value=field.value.trim(),error=$('#'+field.id+'-error');
  const valid=field===nameField?!!value:isEmail(value)||(/^[+\d(). /-]+$/.test(value)&&value.replace(/\D/g,'').length>=6);
  error.hidden=valid;
  if(valid){
   field.removeAttribute('aria-invalid');
   field.removeAttribute('aria-describedby');
  }else{
   field.setAttribute('aria-invalid','true');
   field.setAttribute('aria-describedby',error.id);
  }
  return valid;
 }
 function sending(active){
  form.setAttribute('aria-busy',active);
  nameField.readOnly=contactField.readOnly=messageField.readOnly=topic.disabled=active;
  $$('button[type=submit]',form).forEach(button=>button.setAttribute('aria-disabled',active));
 }
 form.addEventListener('input',e=>{
  if(e.target.hasAttribute('aria-invalid'))validate(e.target);
  if($('#f-note').hidden)show('f-note');
 });
 form.addEventListener('submit',async e=>{
  e.preventDefault();
  if(form.getAttribute('aria-busy')==='true')return;
  const invalid=[nameField,contactField].filter(field=>!validate(field));
  if(invalid.length){
   show('f-note');
   invalid[0].focus();
   return;
  }
  const es=root.lang==='es',interest=topic.selectedOptions[0].textContent;
  const name=nameField.value.trim(),contact=contactField.value.trim(),msg=messageField.value.trim();
  if(e.submitter?.dataset.via==='wa'){
   const intro=es?'Hola, soy':'Hello, I’m';
   const message=`${intro} ${name} (${contact}).\n${interest}\n${msg}`.trim();
   window.open('https://wa.me/'+form.dataset.wa+'?text='+encodeURIComponent(message),'_blank','noopener');
   show('f-fallback');
   return;
  }
  const controller=new AbortController();
  const timeout=setTimeout(()=>controller.abort(),15000);
  sending(true);
  show('f-wait');
  try{
   const response=await fetch('https://formsubmit.co/ajax/'+form.dataset.recipient,{
    method:'POST',signal:controller.signal,headers:{'Content-Type':'application/json',Accept:'application/json'},
    body:JSON.stringify({Nombre:name,Contacto:contact,Interes:interest,Mensaje:msg,Idioma:es?'ES':'EN',
     _subject:`Web SOMAR · ${interest} · ${name}`,_template:'table',_captcha:'false',
     _replyto:isEmail(contact)?contact:undefined})
   });
   const result=await response.json();
   if(!response.ok||!(result?.success===true||result?.success==='true'))throw new Error('FormSubmit');
   form.reset();
   show('f-ok');
  }catch{
   show('f-err');
  }finally{
   clearTimeout(timeout);
   sending(false);
  }
 });
 form.noValidate=true;
 $('fieldset',form).disabled=false;
 show('f-note');
}

/* Los valores publicados no se recalculan ni se sustituyen durante el recuento.
   El rodillo transitorio queda fuera del nombre accesible y conserva la anchura. */
const counters=$$('[data-count]');
if(counters.length&&'IntersectionObserver' in window&&Element.prototype.animate){
 const running=new Map();
 function count(el){
  const {count,dec=0,pre='',suf=''}=el.dataset;
  const total=Number(count),steps=Math.min(7,Math.ceil(total));
  const format=new Intl.NumberFormat(el.closest('[lang]').lang==='en'?'en-GB':'es-ES',{
   minimumFractionDigits:+dec,maximumFractionDigits:+dec
  });
  const wheel=document.createElement('span'),strip=document.createElement('span');
  wheel.className='wheel';
  strip.setAttribute('aria-hidden','true');
  strip.dataset.values=Array.from({length:steps},(_,i)=>pre+format.format(total*i/steps)+suf).join('\n');
  wheel.append(strip,...el.childNodes);
  el.append(wheel);
  const motion=wheel.animate([{transform:'translateY('+steps*100+'%)'},{transform:'none'}],{
   duration:360+steps*40,easing:'cubic-bezier(.24,.78,.32,1)'
  });
  running.set(el,motion);
  function finish(){
   strip.remove();
   wheel.replaceWith(...wheel.childNodes);
   running.delete(el);
   observer.unobserve(el);
  }
  motion.finished.then(finish,finish);
 }
 const observer=new IntersectionObserver(entries=>{
  for(const {target,isIntersecting,intersectionRatio} of entries){
   const motion=running.get(target);
   if(motion){
    if(!isIntersecting)motion.finish();
   }else if(isIntersecting&&intersectionRatio>=.4&&!document.hidden&&!reducedMotion.matches){
    count(target);
   }
  }
 },{threshold:[0,.4]});
 function stopCounters(){
  if(reducedMotion.matches||document.hidden)running.forEach(motion=>motion.finish());
 }
 counters.forEach(el=>observer.observe(el));
 reducedMotion.addEventListener('change',stopCounters);
 document.addEventListener('visibilitychange',stopCounters);
}

/* pestañas */
$$('[data-tabs]').forEach(box=>{
 const tabs=$$('[role=tab]',box),panels=$$('[role=tabpanel]',box);
 const show=i=>{
  tabs.forEach((tab,j)=>{
   tab.setAttribute('aria-selected',i===j);
   tab.tabIndex=i===j?0:-1;
  });
  panels.forEach((panel,j)=>panel.hidden=i!==j);
 };
 show(0);
 $('[role=tablist]',box).hidden=false;
 tabs.forEach((t,i)=>{
  t.addEventListener('click',()=>show(i));
  t.addEventListener('keydown',e=>{const n={ArrowRight:(i+1)%tabs.length,ArrowLeft:(i+tabs.length-1)%tabs.length,Home:0,End:tabs.length-1}[e.key];
   if(n!==undefined){show(n);tabs[n].focus();e.preventDefault()}});
 });
});

/* En móvil conservamos tres capítulos abiertos y un índice de los demás.
   Sin JS la cronología, las fotos y la lista permanecen completas. */
const archiveToggle=$('.archive-toggle');
if(archiveToggle){
 const small=matchMedia('(max-width:740px)');
 const chapters=$$('.tl .milestone');
 const archive=$('#archivo');
 const extra=$$('.acard:nth-child(n+5),.arch',archive);
 function syncChapter(button){
  const open=!small.matches||button.getAttribute('aria-expanded')==='true';
  button.hidden=!small.matches;
  const row=button.closest('li');
  if(!small.matches)button.before(...button.childNodes);
  else if(!button.childNodes.length){
   const heading=button.parentElement;
   button.append(...[...heading.childNodes].filter(node=>node!==button));
  }
  for(const el of $$('p,.chron-image',row))el.hidden=!open;
 }
 function syncArchive(){
  const open=archiveToggle.getAttribute('aria-expanded')==='true';
  archiveToggle.hidden=!small.matches;
  for(const el of extra)el.hidden=small.matches&&!open;
  for(const button of chapters)syncChapter(button);
 }
 for(const button of [...chapters,archiveToggle]){
  button.addEventListener('click',()=>{
   button.setAttribute('aria-expanded',button.getAttribute('aria-expanded')!=='true');
   syncArchive();
  });
 }
 small.addEventListener('change',syncArchive);
 syncArchive();
}

/* Cronología. La página sigue desplazándose de forma nativa, sin capturar
   rueda, teclas de página ni gestos. En pantallas bajas se conserva la lista. */
const historyTrack=$('.chron-track');
if(historyTrack&&'ResizeObserver' in window){
 const pin=$('.chron-pin',historyTrack),book=$('.tl',pin),items=$$('li',book);
 const reel=$('.reel>div',pin),rail=$('.years',pin),years=$$('button',rail);
 const wide=matchMedia('(min-width:960px) and (min-height:640px)');
 let frame,layoutFrame,current=-1,distance=0,dock=0;
 for(const item of items)reel.append($('b',item).cloneNode(true));

 function display(index,instant=false){
  if(index===current&&!instant)return;
  const near=Math.abs(current-index)===1;
  current=index;
  items.forEach((item,i)=>{
   item.classList.toggle('reading',i===index);
   years[i].setAttribute('aria-pressed',i===index);
  });
  reel.style.transform='translateY('+(-index)+'em)';
  rail.style.setProperty('--position',index/(items.length-1));
  if(distance){
   const behavior=!instant&&near?'smooth':'instant';
   book.scrollTo({left:index*book.clientWidth,behavior});
  }
 }
 function progress(instant=false){
  const rect=historyTrack.getBoundingClientRect();
  if(!instant&&(rect.top>=innerHeight||rect.bottom<=0))return;
  if(distance){
   const t=(dock-rect.top)/distance;
   display(Math.max(0,Math.min(items.length-1,Math.round(t*(items.length-1)))),instant);
  }else{
   const y=innerHeight*.42;
   const i=items.findLastIndex(item=>item.getBoundingClientRect().top<=y);
   display(Math.max(i,0),instant);
  }
 }
 function schedule(){
  if(frame)return;
  frame=requestAnimationFrame(()=>{frame=0;progress()});
 }
 function resize(){
  layoutFrame=0;
  let horizontal=wide.matches&&!reducedMotion.matches;
  pin.classList.toggle('across',horizontal);
  rail.hidden=!horizontal;
  if(horizontal&&pin.offsetHeight>innerHeight-104){
   horizontal=false;
   pin.classList.remove('across');
   rail.hidden=true;
  }
  dock=horizontal?Math.max(94,Math.round((innerHeight-pin.offsetHeight+72)/2)):0;
  distance=horizontal?Math.round(Math.min(innerHeight*.52,490)*(items.length-1)):0;
  pin.style.top=horizontal?dock+'px':'';
  historyTrack.style.height=horizontal?(distance+pin.offsetHeight)+'px':'';
  if(!horizontal)book.scrollLeft=0;
  progress(true);
 }
 function layout(){
  if(!layoutFrame)layoutFrame=requestAnimationFrame(resize);
 }
 function choose(i){
  if(!distance)return;
  const y=scrollY+historyTrack.getBoundingClientRect().top-dock;
  window.scrollTo({top:y+distance*i/(items.length-1),behavior:'instant'});
  display(i);
 }
 years.forEach((button,i)=>{
  button.addEventListener('click',()=>choose(i));
  button.addEventListener('keydown',e=>{
   const target={ArrowLeft:i-1,ArrowRight:i+1,Home:0,End:items.length-1}[e.key];
   if(target===undefined)return;
   e.preventDefault();
   const next=(target+items.length)%items.length;
   years[next].focus({preventScroll:true});
   choose(next);
  });
 });
 const bounds=new ResizeObserver(layout);
 bounds.observe(pin);
 window.addEventListener('scroll',schedule,{passive:true});
 window.addEventListener('resize',layout,{passive:true});
 window.addEventListener('pageshow',layout);
 wide.addEventListener('change',layout);
 reducedMotion.addEventListener('change',layout);
 pin.classList.add('tracked');
 resize();
}

/* La emulsión recupera el color cuando la fotografía llega a la zona de lectura. */
const prints=$$('.hcard,.acard');
if(prints.length&&'IntersectionObserver' in window){
 const reveal=new IntersectionObserver(entries=>{
  for(const entry of entries){
   entry.target.classList.toggle('developed',entry.isIntersecting);
  }
 },{threshold:0});
 for(const item of prints){item.classList.add('print');reveal.observe(item)}
}

/* La ficha y sus enlaces están en el HTML. El selector utiliza los mismos
   lugares que el mapa, también con teclado o con movimiento reducido. */
$$('.cmap').forEach(map=>{
 const pins=$$('.mpin',map),files=$$('.mcard',map),filters=$$('.mfilter button',map);
 const select=$('select',map),options=[...select.options],world=$('.mworld',map);
 const zoom=$('.mzoom',map),[near,far]=zoom.children;
 const coastTitle=$('.sea',map);
 const points=[...pins,...$$('.city',map)].map(el=>({
  el,x:parseFloat(el.style.left),y:parseFloat(el.style.top),
  offsetX:parseInt(el.style.getPropertyValue('--dx'),10)||0,
  offsetY:parseInt(el.style.getPropertyValue('--dy'),10)||0,
  marker:el.classList.contains('mpin')
 }));
 let current=0,visible=[],close=false;

 function frame(detail){
  close=detail&&!reducedMotion.matches;
  const w=world.clientWidth,h=world.clientHeight,active=points[current];
  // El acercamiento conserva los 44 px de cada control y se modera en móvil estrecho.
  const scale=close?Math.min(1.64,1.5+Math.max(0,w-320)/500):1;
  const shift=value=>Math.max(100-100*scale,Math.min(0,50-value*scale));
  const x=shift(active.x),y=shift(active.y);
  // Se recortan las llamadas completas en el borde de la cámara. El selector
  // y las teclas de dirección siguen dando acceso a todos los destinos.
  coastTitle.classList.toggle('beyond',close);
  for(const point of points){
   const {el,offsetX,offsetY,marker}=point;
   const px=(scale*point.x+x)*w/100,py=(scale*point.y+y)*h/100;
   const pad=marker?22:0;
   const cut=px+offsetX<pad||px+offsetX>w-pad||py+offsetY<pad||py+offsetY>h-pad;
   const outside=px<0||px>w||py<0||py>h-(marker?0:el.offsetHeight+2);
   el.classList.toggle('beyond',close&&(cut||outside));
  }
  world.style.transform='translate('+x+'%,'+y+'%) scale('+scale+')';
  world.style.setProperty('--fixed',1/scale);
  zoom.hidden=reducedMotion.matches;
  near.hidden=close;
  far.hidden=!close;
 }
 function focusProject(i,detail=true){
  // Las miniaturas fuera de vista no compiten con la primera imagen de la página.
  const photo=$('template',files[i]);
  if(photo)photo.replaceWith(photo.content);
  current=i;
  pins.forEach((pin,j)=>{
   pin.tabIndex=j===i?0:-1;
   pin.setAttribute('aria-pressed',j===i);
   files[j].toggleAttribute('inert',j!==i);
   files[j].setAttribute('aria-hidden',j!==i);
  });
  select.value=String(i);
  frame(detail);
 }
 function filter(button){
  filters.forEach(b=>b.setAttribute('aria-pressed',b===button));
  const group=button.dataset.f;
  visible=[];
  pins.forEach((pin,i)=>{
   pin.hidden=group!=='all'&&pin.dataset.g!==group;
   if(!pin.hidden)visible.push(i);
  });
  select.replaceChildren(...visible.map(i=>options[i]));
  focusProject(visible[0],false);
 }
 pins.forEach((pin,i)=>{
  pin.setAttribute('role','button');
  pin.setAttribute('aria-controls',files[i].id);
  pin.addEventListener('click',e=>{
   e.preventDefault();
   focusProject(i,i!==current||!close);
  });
  pin.addEventListener('keydown',e=>{
   if(e.key===' '){e.preventDefault();pin.click();return}
   const n=visible.indexOf(i),len=visible.length;
   const step={ArrowLeft:n-1,ArrowUp:n-1,ArrowRight:n+1,ArrowDown:n+1,Home:0,End:len-1}[e.key];
   if(step===undefined)return;
   e.preventDefault();
   const next=visible[(step+len)%len];
   focusProject(next);
   pins[next].focus({preventScroll:true});
  });
 });
 filters.forEach(button=>button.addEventListener('click',()=>filter(button)));
 select.addEventListener('change',()=>focusProject(Number(select.value)));
 zoom.addEventListener('click',()=>frame(!close));
 map.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&close){frame(false);e.preventDefault()}
 });
 reducedMotion.addEventListener('change',()=>frame(false));
 if('ResizeObserver' in window)new ResizeObserver(()=>frame(close)).observe(world);
 // Solo se guarda la elección en la entrada de historial que abre la ficha.
 // Al volver se recupera el filtro incluso sin caché de navegación.
 const saved=history.state?.somarMap;
 filter(filters.find(b=>b.dataset.f===saved?.group)||filters[0]);
 if(visible.includes(saved?.index))focusProject(saved.index,saved.detail);
 // Al volver a la portada puede variar la altura del
 // recorrido solar cambia, de modo que restauramos el punto de lectura local.
 window.addEventListener('pageshow',event=>{
  const state=history.state?.somarMap;
  if(!state||!Number.isFinite(state.top))return;
  const {top,width,...choice}=state;
  try{history.replaceState({...history.state,somarMap:choice},'')}catch{}
  if(event.persisted||width!==innerWidth||performance.getEntriesByType('navigation')[0]?.type!=='back_forward')return;
  requestAnimationFrame(()=>{
   const delta=map.getBoundingClientRect().top-top;
   if(Math.abs(delta)>1)window.scrollBy({top:delta,behavior:'instant'});
  });
 });
 $('.mfiles',map).addEventListener('click',event=>{
  if(!event.target.closest('a'))return;
  const group=$('.mfilter [aria-pressed=true]',map).dataset.f;
  const somarMap={index:current,group,detail:close,width:innerWidth,top:map.getBoundingClientRect().top};
  try{history.replaceState({...history.state,somarMap},'')}catch{}
 });
 $('.mtools',map).hidden=false;
 map.classList.add('atlas');

 if('IntersectionObserver' in window&&!reducedMotion.matches){
  const line=new IntersectionObserver(entries=>{
   if(entries.some(e=>e.isIntersecting)){
    world.classList.add('inked');
    line.disconnect();
   }
  },{threshold:.16});
  line.observe(world);
 }
});

const y=$('#yr');if(y)y.textContent=new Date().getFullYear();
}
