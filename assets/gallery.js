/* El enlace a cada original sigue funcionando sin JavaScript. Solo se
   descarga la versión completa de la imagen que se está visitando. */
{
 const dialog=document.querySelector('#lb');
 if(dialog?.showModal)enableGallery(dialog);

 function enableGallery(lb){
  const get=s=>lb.querySelector(s);
  const stage=get('.stage'),screen=get('#lb-photo'),film=get('.film');
  const close=get('#lb-x'),crop=get('#lb-fit'),zoom=get('#lb-zoom'),count=get('#lb-n');
  const prev=get('#lb-p'),next=get('#lb-nx');
  const links=[...document.querySelectorAll('[data-gal]')];
  const reduced=matchMedia('(prefers-reduced-motion:reduce)');
  let group=[],index,framed=true,opener,previousOverflow,zoomed=false,revision=0,drag;
  const aspect=img=>Number(img.getAttribute('width'))/Number(img.getAttribute('height'));
  function fit(enlarge,x,y){
   zoomed=enlarge;
   const item=group[index],img=item.querySelector('img');
   const ratio=aspect(img);
   const w=stage.clientWidth,h=stage.clientHeight;
   const plan=item.dataset.focus;
   const canFrame=!film.hidden && h>w*.82 && ratio>1.2;
   crop.hidden=!canFrame||enlarge;
   crop.firstElementChild.hidden=!framed;
   crop.lastElementChild.hidden=framed;
   stage.classList.toggle('framed',!crop.hidden&&framed);
   const [cx,cy,span]=plan?plan.split(' ').map(Number):[.5,.5];
   const width=plan ? Math.max(w*1.45,Math.min(1600,w/span)) : Math.min(w,h*ratio)*(canFrame?2.75:2);
   const height=width/ratio;
   stage.classList.toggle('zoomed',enlarge);
   stage.tabIndex=enlarge?0:-1;
   zoom.firstElementChild.hidden=enlarge;
   zoom.lastElementChild.hidden=!enlarge;
   screen.style.width=enlarge?Math.round(width)+'px':'';
   screen.style.height=enlarge?Math.round(height)+'px':'';
   if(enlarge){
    stage.scrollLeft=width*(x??cx)-w/2;
    stage.scrollTop=height*(y??cy)-h/2;
   }else stage.scrollLeft=stage.scrollTop=0;
  }
  function show(i){
   index=(i+group.length)%group.length;
   const link=group[index],text=link.querySelector('img').alt;
   count.textContent=`${index+1} / ${group.length}`;
   get('[role=status] .sr').textContent=count.textContent+' · ';
   get('#lb-title').textContent=text;
   if(!film.hidden){
    [...film.children].forEach((btn,n)=>{
     btn.setAttribute('aria-pressed',n===index);
     btn.tabIndex=n===index?0:-1;
    });
    const thumb=film.children[index];
    if(film.contains(document.activeElement))thumb.focus({preventScroll:true});
    film.scrollTo({left:thumb.offsetLeft+(thumb.offsetWidth-film.clientWidth)/2,behavior:reduced.matches?'instant':'smooth'});
   }
   drag=null;
   const id=++revision;
   const thumb=link.querySelector('img');
   const img=new Image();
   img.alt=text;
   img.draggable=false;
   img.src=link.dataset.full;
   const reveal=()=>{
    if(!lb.open||id!==revision)return;
    const old=screen.lastElementChild;
    const plan=!!link.dataset.focus;
    fit(plan&&stage.clientWidth<760);
    screen.replaceChildren(img);
    if(reduced.matches||!img.animate)return;
    if(old&&!plan){
     old.alt='';
     screen.prepend(old);
     const fade=old.animate([{opacity:1},{opacity:0}],{duration:460,fill:'forwards'});
     fade.onfinish=()=>old.remove();
    }
    if(plan||!old)img.animate([{opacity:.6},{opacity:1}],{duration:220});
    if(!plan){
     img.style.transformOrigin=(index%2?'42%':'58%')+' 52%';
     img.animate([{transform:'scale(1.052)'},{transform:'none'}],{duration:1500,easing:'cubic-bezier(.19,.72,.18,1)'});
    }
   };
   if(!screen.children.length)fit(!!link.dataset.focus&&stage.clientWidth<760);
   if(!screen.children.length&&thumb.complete&&thumb.naturalWidth){
    const first=new Image();
    first.src=thumb.currentSrc;
    first.alt=text;
    screen.append(first);
   }
   img.decode().then(reveal,()=>{
    if(id!==revision)return;
    img.src=link.href;
    img.decode().then(reveal,()=>{if(id===revision)screen.textContent=text});
   });
  }
  function open(link,trigger){
   if(lb.open||!link)return;
   if(opener)restore();
   opener=trigger;
   framed=true;
   group=links.filter(el=>el.dataset.gal===link.dataset.gal);
   film.hidden=!link.dataset.preview;
   if(!film.hidden){
    group.forEach((item,i)=>{
     const btn=document.createElement('button'),img=new Image();
     btn.type='button';
     btn.setAttribute('aria-label',item.getAttribute('aria-label'));
     img.src=item.dataset.preview;
     img.alt='';
     btn.append(img);
     btn.addEventListener('click',()=>show(i));
     film.append(btn);
    });
   }
   prev.hidden=next.hidden=group.length<2;
   previousOverflow=document.body.style.overflow;
   document.body.style.overflow='hidden';
   lb.showModal();
   close.focus();
   show(group.indexOf(link));
  }
  for(const render of document.querySelectorAll('.room-action button,.studio-images button')){
   render.addEventListener('click',()=>{
    open(links.find(link=>link.dataset.full.endsWith('/'+render.dataset.image+'.webp')),render);
   });
  }
  for(const trigger of document.querySelectorAll('[data-gal],[data-tour]')){
   trigger.setAttribute('aria-haspopup','dialog');
   trigger.addEventListener('click',e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    e.preventDefault();
    open(trigger.hasAttribute('data-tour')?links[0]:trigger,trigger);
   });
   trigger.addEventListener('keydown',e=>{
    if(e.key===' '){e.preventDefault();trigger.click()}
   });
  }
  // El evento close llega en otro fotograma. Liberar la galería en el
  // mismo gesto evita que ese evento robe el foco al siguiente plano.
  function dismiss(){
   lb.close();
   restore();
  }
  function restore(){
   if(lb.open||!opener)return;
   ++revision;
   drag=null;
   fit(false);
   screen.replaceChildren();
   film.replaceChildren();
   document.body.style.overflow=previousOverflow;
   // Al recorrer otros niveles, dejar el plano consultado también en la ficha.
   const floor=group[index].closest('.floor');
   if(floor){
    document.getElementById(floor.getAttribute('aria-labelledby')).click();
    opener=group[index];
   }
   const target=opener;
   opener=null;
   target.focus({preventScroll:true});
  }
  lb.addEventListener('close',restore);
  lb.addEventListener('cancel',e=>{e.preventDefault();dismiss()});
  close.addEventListener('click',dismiss);
  next.addEventListener('click',()=>show(index+1));
  prev.addEventListener('click',()=>show(index-1));
  zoom.addEventListener('click',()=>fit(!zoomed));
  crop.addEventListener('click',()=>{
   framed=!framed;
   fit(false);
  });
  window.addEventListener('resize',()=>{if(lb.open)fit(zoomed)});
  reduced.addEventListener('change',()=>{
   if(reduced.matches)screen.getAnimations({subtree:true}).forEach(animation=>animation.finish());
  });
  lb.addEventListener('keydown',e=>{
   if(e.key==='Escape'){e.preventDefault();dismiss();return}
   if(e.key==='Tab'){
    const controls=[...lb.querySelectorAll('button:not([hidden]),.stage.zoomed')].filter(el=>el.tabIndex>=0&&el.offsetWidth);
    if(e.shiftKey&&e.target===controls[0]){e.preventDefault();controls.at(-1).focus()}
    if(!e.shiftKey&&e.target===controls.at(-1)){e.preventDefault();controls[0].focus()}
    return;
   }
   if(e.key==='+'||e.key==='-'){e.preventDefault();fit(e.key==='+');return}
   if(zoomed&&e.target===stage)return;
   const i={Home:0,End:group.length-1,ArrowRight:index+1,ArrowLeft:index-1}[e.key];
   if(i!==undefined){e.preventDefault();show(i)}
  });
  /* Un gesto horizontal cambia de estancia. Al ampliar, el dedo desplaza
     la imagen con el scroll nativo y el ratón arrastra el mismo lienzo. */
  stage.addEventListener('pointerdown',e=>{
   if(!e.isPrimary||e.button!==0){drag=null;return}
   if(zoomed&&e.pointerType!=='mouse')return;
   drag={x:e.clientX,y:e.clientY,left:stage.scrollLeft,top:stage.scrollTop};
   stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove',e=>{
   if(!drag||!zoomed)return;
   stage.scrollLeft=drag.left+drag.x-e.clientX;
   stage.scrollTop=drag.top+drag.y-e.clientY;
  });
  stage.addEventListener('pointercancel',()=>drag=null);
  stage.addEventListener('pointerup',e=>{
   if(!drag)return;
   const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
   drag=null;
   if(Math.abs(dx)<7&&Math.abs(dy)<7){
    const rect=screen.getBoundingClientRect();
    const sample=group[index].querySelector('img');
    const ratio=aspect(sample);
    const scale=stage.classList.contains('framed')?Math.max:Math.min;
    const w=scale(rect.width,rect.height*ratio),h=w/ratio;
    fit(!zoomed,.5+(e.clientX-rect.left-rect.width/2)/w,.5+(e.clientY-rect.top-rect.height/2)/h);
   }else if(!zoomed&&Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.4)show(index+(dx<0?1:-1));
  });
 }
}
