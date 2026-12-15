/* El control de mapa y el historial están en site.js. Conservamos la agrupación
   de las opciones originales incluso cuando el filtro recompone el selector. */
for(const map of document.querySelectorAll('.cmap')){
 const select=map.querySelector('select');
 const zones=[...select.querySelectorAll('optgroup')];
 const groups=zones.map(zone=>[zone,[...zone.children]]);
 const pins=[...map.querySelectorAll('.mpin')];
 const layers=map.querySelectorAll('[data-layer]');
 function translate(){
  for(const zone of zones)zone.label=zone.dataset[document.documentElement.lang];
 }
 function groupOptions(){
  const value=select.value;
  for(const [zone,options] of groups){
   const available=options.filter(option=>option.parentNode===select);
   if(!available.length)continue;
   zone.replaceChildren(...available);
   select.append(zone);
  }
  select.value=value;
 }
 function showRegion(){
  const chosen=pins[Number(select.value)];
  const {map:region,town}=chosen.dataset;
  const seen=new Set([town]);
  for(const layer of layers)layer.hidden=layer.dataset.layer!==region;
  // Un solo control por municipio. El selector y el teclado recorren todas las fichas.
  for(const pin of pins){
   if(pin.hidden)continue;
   const skip=pin.dataset.map!==region||seen.has(pin.dataset.town)||pin.classList.contains('regional');
   pin.classList.toggle('off-map',pin!==chosen&&skip);
   seen.add(pin.dataset.town);
  }
 }
 translate();
 new MutationObserver(translate).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
 document.addEventListener('DOMContentLoaded',()=>{
  if(!map.classList.contains('atlas'))return;
  groupOptions();
  showRegion();
  map.addEventListener('click',event=>{
   if(event.target.closest('.mfilter button'))groupOptions();
   if(event.target.closest('.mfilter button,.mpin'))showRegion();
  });
  select.addEventListener('change',showRegion);
  map.addEventListener('keydown',event=>{
   if(!event.target.closest('.mpin')||!event.defaultPrevented)return;
   showRegion();
   pins[Number(select.value)].focus({preventScroll:true});
  });
 });
}

function revealArchive(){
 const item=document.getElementById(location.hash.slice(1));
 if(!item?.closest('#archivo')||!item.closest('[hidden]'))return;
 document.querySelector('.archive-toggle')?.click();
 requestAnimationFrame(()=>item.scrollIntoView({block:'center'}));
}
window.addEventListener('hashchange',revealArchive);
document.addEventListener('DOMContentLoaded',revealArchive);
