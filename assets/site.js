{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};

/* idioma */
const setLang=l=>{root.dataset.lang=l;root.lang=l;store.set('somar-lang',l);$$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l))};
setLang(store.get('somar-lang')||((navigator.language||'es').startsWith('es')?'es':'en'));
$$('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l)));

/* menú móvil */
const nav=$('.nav'),menu=$('.menu');
if(menu)menu.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});

/* aparición */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.1,rootMargin:'0px 0px -6% 0px'});
$$('.rv').forEach(e=>io.observe(e));

/* portada: imágenes que se suceden */
const slides=$$('.hero .slides img');
if(slides.length>1&&!matchMedia('(prefers-reduced-motion:reduce)').matches){let i=0;setInterval(()=>{slides[i].classList.remove('on');i=(i+1)%slides.length;slides[i].classList.add('on')},6500)}

/* carriles con flechas */
$$('[data-rail]').forEach(w=>{const r=$('.rail',w);$$('[data-dir]',w).forEach(b=>b.addEventListener('click',()=>r.scrollBy({left:r.clientWidth*.8*(+b.dataset.dir),behavior:'smooth'})))});

/* filtros de proyectos */
const chips=$('#chips');
if(chips){const cards=$$('[data-cat]');const apply=c=>{$$('button',chips).forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===c));cards.forEach(k=>k.hidden=!(c==='all'||k.dataset.cat===c));if(c!=='all')history.replaceState(null,'','#'+c);else history.replaceState(null,'',location.pathname)};
 $$('button',chips).forEach(b=>b.addEventListener('click',()=>apply(b.dataset.c)));const h=location.hash.slice(1);if(h&&$(`button[data-c="${h}"]`,chips))apply(h)}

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
  const m=`${es?'Hola, soy':'Hello, I am'} ${$('#f-name').value} (${$('#f-contact').value}). ${es?'Me interesa':'Interested in'}: ${$('#f-topic').value}. ${$('#f-msg').value}`;
  const a=document.createElement('a');a.href='https://wa.me/34617443029?text='+encodeURIComponent(m);a.target='_blank';a.rel='noopener';document.body.append(a);a.click();a.remove();
  $('#f-note').textContent=es?'Si WhatsApp no se ha abierto, escríbenos al +34 617 44 30 29 o a info@gruposomarproperties.com.':'If WhatsApp did not open, message us on +34 617 44 30 29 or info@gruposomarproperties.com.'})}

const y=$('#yr');if(y)y.textContent=new Date().getFullYear();
}
