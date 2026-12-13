/* Navegación esencial. El generador la incluye al pie de cada página. */
{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement;
const localizedAttributes=['alt','aria-label'].flatMap(attr=>
 $$('[data-'+attr+'-en]').map(el=>({el,attr,es:el.getAttribute('data-'+attr+'-es'),en:el.getAttribute('data-'+attr+'-en')}))
);

/* idioma */
const pageTitle={es:document.title,en:$('title').dataset.en};
const localizedOptions=$$('option[data-topic-es]');
const localizedLinks=$$('[data-href-en]').map(el=>[el,el.getAttribute('href')]);
// El HTML ya incluye todos los atributos en español.
let appliedLanguage='es';
const setLang=l=>{
 if(l===appliedLanguage||!['es','en'].includes(l))return;
 appliedLanguage=l;
 root.dataset.lang=l;root.lang=l;
 document.title=pageTitle[l]||pageTitle.es;
 localizedOptions.forEach(o=>o.textContent=l==='en'?o.dataset.topicEn:o.dataset.topicEs);
 $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l));
 localizedLinks.forEach(([el,es])=>el.setAttribute('href',l==='en'?el.dataset.hrefEn:es));
 localizedAttributes.forEach(({el,attr,es,en})=>el.setAttribute(attr,l==='en'?en:es));
};
setLang(root.dataset.lang);
window.addEventListener('pageshow',e=>{
 if(!e.persisted)return;
 try{setLang(localStorage.getItem('somar-lang'))}catch{}
});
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
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&nav.classList.contains('open')){
  e.preventDefault();
  toggleMenu(false);
  menu.focus();
 }
});
document.addEventListener('focusin',e=>{
 if(nav.classList.contains('open')&&!nav.contains(e.target))toggleMenu(false);
});
document.addEventListener('click',e=>{
 if(nav.classList.contains('open')&&(!nav.contains(e.target)||e.target.closest('a')))toggleMenu(false);
});
smallNav.addEventListener('change',()=>toggleMenu(false));
}
