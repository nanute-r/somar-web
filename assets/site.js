{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;

/* idioma */
const localizedLinks=$$('[data-href-en]').map(el=>[el,el.getAttribute('href')]);
const setLang=l=>{
 root.dataset.lang=l;root.lang=l;
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l));
 localizedLinks.forEach(([el,es])=>el.setAttribute('href',l==='en'?el.dataset.hrefEn:es));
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
if(slideContainer&&!reducedMotion.matches){
 let index=0;
 const advance=async()=>{
  const pending=$('template',slideContainer);
  if(pending)pending.replaceWith(pending.content);
  const slides=$$('img',slideContainer),next=(index+1)%slides.length;
  if(await slides[next].decode().then(()=>true,()=>false)){
   $('img.on',slideContainer).classList.remove('on');
   slides[next].classList.add('on');
  }
  index=next;
  setTimeout(advance,6500);
 };
 setTimeout(advance,6500);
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
const lb=$('#lb');
if(lb){let list=[],i=0,last;const img=$('img',lb),cnt=$('#lb-n');
 const show=()=>{const it=list[i];img.src=it.dataset.full;img.alt=it.dataset.alt||'';cnt.textContent=(i+1)+' / '+list.length};
 const open=(g,k)=>{list=$$(`[data-gal="${g}"]`);i=k;last=document.activeElement;show();lb.classList.add('open');document.body.style.overflow='hidden';$('#lb-x').focus()};
 const close=()=>{lb.classList.remove('open');document.body.style.overflow='';last&&last.focus()};
 const go=d=>{i=(i+d+list.length)%list.length;show()};
 $$('[data-gal]').forEach(b=>b.addEventListener('click',()=>open(b.dataset.gal,$$(`[data-gal="${b.dataset.gal}"]`).indexOf(b))));
 $('#lb-x').addEventListener('click',close);$('#lb-p').addEventListener('click',()=>go(-1));$('#lb-nx').addEventListener('click',()=>go(1));
 lb.addEventListener('click',e=>{if(e.target===lb||e.target.classList.contains('stage'))close()});
 document.addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f.at(-1).focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}})}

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
