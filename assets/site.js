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
if ('IntersectionObserver' in window && !reducedMotion.matches) {
 const observer=new IntersectionObserver(entries=>{
  entries.forEach(({isIntersecting,target})=>{
   if(!isIntersecting)return;
   if(!reducedMotion.matches)target.classList.add('rv-entered');
   observer.unobserve(target);
  });
 });
 $$('.rv').filter(el=>el.getBoundingClientRect().top>=innerHeight).forEach(el=>observer.observe(el));
}

/* portada: imágenes que se suceden */
const slideContainer=$('.hero .slides');
if(slideContainer){
 const control=$('.slide-toggle'),label=localizedAttributes.find(({el})=>el===control);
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
  control.hidden=reducedMotion.matches;
  control.classList.toggle('is-paused',!on);
  label.es=on?'Pausar fotos':'Reanudar fotos';
  label.en=on?'Pause photos':'Resume photos';
  control.setAttribute(label.attr,label[root.dataset.lang]);
 };
 control.addEventListener('click',()=>update(!playing));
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

/* Plano y tabla de villas */
const masterplan=$('#masterplan');
if(masterplan){
 const items=$$('[data-villa]',masterplan),panels=$$('[data-plot]',masterplan);
 let selected,hovered,focused;
 const update=()=>items.forEach(item=>item.classList.toggle('is-highlighted',item.dataset.villa===(hovered||focused||selected)));
 const select=villa=>{
  selected=villa;
  panels.forEach(panel=>panel.hidden=panel.dataset.plot!==villa);
  $$('.pin',masterplan).forEach(pin=>pin.setAttribute('aria-expanded',pin.dataset.villa===villa));
  update();
 };
 items.forEach(item=>{
  item.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hovered=item.dataset.villa;update()}});
  item.addEventListener('pointerleave',()=>{hovered=undefined;update()});
  item.addEventListener('focusin',()=>{focused=item.dataset.villa;update()});
  item.addEventListener('focusout',()=>{focused=undefined;update()});
 });
 $$('.pin',masterplan).forEach(pin=>{
  pin.setAttribute('aria-controls','plot-details');
  pin.setAttribute('aria-expanded','false');
  const openPin=focusLink=>{
   select(pin.dataset.villa);
   if(focusLink)$('[data-plot]:not([hidden]) a',masterplan)?.focus();
  };
  pin.addEventListener('click',e=>{
   if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
   e.preventDefault();
   openPin(e.detail===0);
  });
  pin.addEventListener('keydown',e=>{
   if(e.key!=='Enter'||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
   e.preventDefault();
   openPin(true);
  });
 });
 masterplan.addEventListener('keydown',e=>{
  if(e.key!=='Escape')return;
  if(selected){
   $(`.pin[data-villa="${selected}"]`,masterplan).focus({preventScroll:true});
  }
  hovered=focused=undefined;
  select(undefined);
 });
}

/* visor de fotos */
const lb=$('#lb'),galleryButtons=$$('[data-gal]');
if(galleryButtons.length){
 const closeButton=$('#lb-x'),nextButton=$('#lb-nx'),previousButton=$('#lb-p');
 let group=[],index=0,trigger,bodyOverflow;
 const show=()=>{
  const button=group[index],thumb=$('img',button);
  $('.stage',lb).classList.toggle('is-plan',button.dataset.gal.startsWith('p'));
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
 form.addEventListener('submit',e=>{e.preventDefault();const es=root.dataset.lang!=='en';
  const topic=$('#f-topic').selectedOptions[0].dataset;
  const m=`${es?'Hola, soy':'Hello, I am'} ${$('#f-name').value} (${$('#f-contact').value}). ${es?'Me interesa':'Interested in'}: ${es?topic.topicEs:topic.topicEn}. ${$('#f-msg').value}`;
  const a=document.createElement('a');a.href='https://wa.me/34617443029?text='+encodeURIComponent(m);a.target='_blank';a.rel='noopener';document.body.append(a);a.click();a.remove();
  $('#f-note').hidden=true;$('#f-fallback').hidden=false;
 })}

const y=$('#yr');if(y)y.textContent=new Date().getFullYear();
}
