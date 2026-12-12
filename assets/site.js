{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;
const localizedAttributes=['alt','aria-label'].flatMap(attr=>
 $$('[data-'+attr+'-en]').map(el=>({el,attr,es:el.getAttribute('data-'+attr+'-es'),en:el.getAttribute('data-'+attr+'-en')}))
);

/* idioma */
const localizedLinks=$$('[data-href-en]').map(el=>[el,el.getAttribute('href')]);
const setLang=l=>{
 root.dataset.lang=l;root.lang=l;
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l));
 localizedLinks.forEach(([el,es])=>el.setAttribute('href',l==='en'?el.dataset.hrefEn:es));
 localizedAttributes.forEach(({el,attr,es,en})=>el.setAttribute(attr,l==='en'?en:es));
};
setLang(root.dataset.lang==='en'?'en':'es');
$$('.lang button').forEach(b=>b.addEventListener('click',()=>{
 try{localStorage.setItem('somar-lang',b.dataset.l)}catch(e){}
 setLang(b.dataset.l);
}));
if($('base'))$('.skip').href=location.pathname+location.search+'#main';

/* menú móvil */
const nav=$('.nav'),menu=$('.menu');
const smallNav=matchMedia('(max-width:920px)');
function toggleMenu(open){
 nav.classList.toggle('open',open);
 menu.setAttribute('aria-expanded',open);
 if(open)$('nav a',nav).focus();
}
menu.addEventListener('click',()=>toggleMenu(!nav.classList.contains('open')));
nav.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&nav.classList.contains('open')){toggleMenu(false);menu.focus()}
});
document.addEventListener('click',e=>{if(nav.classList.contains('open')&&!nav.contains(e.target))toggleMenu(false)});
smallNav.addEventListener('change',()=>toggleMenu(false));

/* aparición */
const reducedMotion=matchMedia('(prefers-reduced-motion:reduce)');
if('IntersectionObserver' in window&&!reducedMotion.matches){
 const io=new IntersectionObserver(entries=>entries.forEach(({isIntersecting,target})=>{
  if(isIntersecting){target.classList.remove('rv-pending');io.unobserve(target)}
 }));
 $$('.rv').forEach(el=>{
  if(el.getBoundingClientRect().top>=innerHeight){el.classList.add('rv-pending');io.observe(el)}
 });
}

/* portada: imágenes que se suceden */
const slideContainer=$('.hero .slides');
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
 reducedMotion.addEventListener('change',()=>update(!reducedMotion.matches));
 update(!reducedMotion.matches);
}

/* carriles con flechas */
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
}

/* visor de fotos */
const lb=$('#lb'),galleryButtons=$$('[data-gal]');
if(galleryButtons.length){
 const closeButton=$('#lb-x'),nextButton=$('#lb-nx'),previousButton=$('#lb-p');
 let group=[],index=0,trigger,bodyOverflow;
 const show=()=>{
  const button=group[index],thumb=$('img',button);
  const picture=document.createElement('picture'),source=document.createElement('source'),img=document.createElement('img');
  source.type='image/webp';source.srcset=button.dataset.full;
  picture.append(source,img);
  $('#lb-photo').replaceChildren(picture);
  img.alt=button.getAttribute('aria-label');
  img.src=thumb.src;
  $('#lb-n').textContent=`${index+1} / ${group.length}`;
 };
 const go=delta=>{index=(index+delta+group.length)%group.length;show()};
 galleryButtons.forEach(button=>button.addEventListener('click',()=>{
  if(lb.open)return;
  trigger=button;
  group=galleryButtons.filter(item=>item.dataset.gal===button.dataset.gal);
  index=group.indexOf(button);
  bodyOverflow=document.body.style.overflow;
  document.body.style.overflow='hidden';
  show();
  lb.showModal();
  closeButton.focus();
 }));
 lb.addEventListener('close',()=>{
  document.body.style.overflow=bodyOverflow;
  trigger.focus({preventScroll:true});
 });
 closeButton.addEventListener('click',()=>lb.close());
 previousButton.addEventListener('click',()=>go(-1));
 nextButton.addEventListener('click',()=>go(1));
 lb.addEventListener('click',e=>{if(e.target===lb||e.target.classList.contains('stage'))lb.close()});
 lb.addEventListener('keydown',e=>{
  if(e.key==='ArrowRight'||e.key==='ArrowLeft'){
   e.preventDefault();
   go(e.key==='ArrowRight'?1:-1);
  }
  if(e.key==='Tab'&&e.shiftKey&&document.activeElement===closeButton){e.preventDefault();nextButton.focus()}
  if(e.key==='Tab'&&!e.shiftKey&&document.activeElement===nextButton){e.preventDefault();closeButton.focus()}
 });
}

/* formulario de contacto → WhatsApp */
const form=$('#form');
if(form){const q=new URLSearchParams(location.search).get('interes');if(q){const o=$$('#f-topic option').find(o=>o.value===q);if(o)o.selected=true}
 const show=id=>['f-note','f-ok','f-wait','f-fallback'].forEach(x=>{$('#'+x).hidden=x!==id});
 form.addEventListener('submit',async e=>{e.preventDefault();const es=root.dataset.lang!=='en';
  const via=(e.submitter&&e.submitter.dataset.via)||'mail';
  const topic=$('#f-topic').selectedOptions[0].dataset,name=$('#f-name').value,contact=$('#f-contact').value,msg=$('#f-msg').value,tp=es?topic.topicEs:topic.topicEn;
  if(via==='wa'){
   const m=`${es?'Hola, soy':'Hello, I am'} ${name} (${contact}). ${es?'Me interesa':'Interested in'}: ${tp}. ${msg}`;
   const a=document.createElement('a');a.href='https://wa.me/34617443029?text='+encodeURIComponent(m);a.target='_blank';a.rel='noopener';document.body.append(a);a.click();a.remove();
   show('f-fallback');return;
  }
  const btns=$$('button[type=submit]',form);btns.forEach(b=>b.disabled=true);show('f-wait');
  try{
   const r=await fetch('https://formsubmit.co/ajax/info@gruposomarproperties.com',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
    body:JSON.stringify({Nombre:name,Contacto:contact,Interes:tp,Mensaje:msg,Idioma:es?'ES':'EN',_subject:`Web SOMAR · ${tp} · ${name}`,_template:'table',_captcha:'false',_replyto:contact.includes('@')?contact:undefined})});
   const j=await r.json().catch(()=>({}));
   if(!r.ok||String(j.success)==='false')throw new Error(j.message||r.status);
   show('f-ok');form.reset();
  }catch(err){
   location.href='mailto:info@gruposomarproperties.com?subject='+encodeURIComponent('Web SOMAR · '+tp)+'&body='+encodeURIComponent(`${name}\n${contact}\n\n${msg}`);
   show('f-fallback');
  }finally{btns.forEach(b=>b.disabled=false)}
 })}

/* cifras que cuentan al aparecer */
const counters=$$('[data-count]');
if(counters.length){
 const fmt=(n,d,g)=>n.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d,useGrouping:!g});
 const run=el=>{
  const to=parseFloat(el.dataset.count),d=+(el.dataset.dec||0),pre=el.dataset.pre||'',suf=el.dataset.suf||'',g=!!el.dataset.nosep;
  if(reducedMotion.matches){el.textContent=pre+fmt(to,d,g)+suf;return}
  const t0=performance.now(),dur=1400;
  const step=now=>{const k=Math.min(1,(now-t0)/dur),e=1-Math.pow(1-k,3);el.textContent=pre+fmt(to*e,d,g)+suf;if(k<1)requestAnimationFrame(step)};
  requestAnimationFrame(step);
 };
 if('IntersectionObserver' in window){
  const co=new IntersectionObserver(es=>es.forEach(({isIntersecting,target})=>{if(isIntersecting){run(target);co.unobserve(target)}}),{threshold:.4});
  counters.forEach(el=>co.observe(el));
 }else counters.forEach(run);
}

/* pestañas */
$$('[data-tabs]').forEach(box=>{
 const tabs=$$('[role=tab]',box),panels=$$('[role=tabpanel]',box);
 const show=i=>{tabs.forEach((t,j)=>{t.setAttribute('aria-selected',i===j);t.tabIndex=i===j?0:-1});panels.forEach((p,j)=>p.hidden=i!==j)};
 tabs.forEach((t,i)=>{
  t.addEventListener('click',()=>show(i));
  t.addEventListener('keydown',e=>{const k={ArrowRight:1,ArrowLeft:-1}[e.key];if(k){const n=(i+k+tabs.length)%tabs.length;show(n);tabs[n].focus();e.preventDefault()}});
 });
});

/* mapa: filtros y ficha del punto activo */
$$('.cmap').forEach(m=>{
 const pins=$$('.mpin',m),card=$('.mcard',m),btns=$$('.mfilter button',m);
 const fill=pin=>{
  pins.forEach(p=>p.classList.toggle('act',p===pin));
  $('.mc-t',card).innerHTML=pin.dataset.t;$('.mc-k',card).innerHTML=pin.dataset.k;$('.mc-d',card).innerHTML=pin.dataset.d;
  const a=$('a',card);a.href=pin.getAttribute('href');
 };
 pins.forEach(p=>{p.addEventListener('mouseenter',()=>fill(p));p.addEventListener('focus',()=>fill(p))});
 btns.forEach(b=>b.addEventListener('click',()=>{
  btns.forEach(x=>x.setAttribute('aria-pressed',x===b));
  const f=b.dataset.f;m.dataset.f=f;
  pins.forEach(p=>p.classList.toggle('dim',f!=='all'&&p.dataset.g!==f));
 }));
});

const y=$('#yr');if(y)y.textContent=new Date().getFullYear();
}
