function openAll(){document.querySelectorAll('details').forEach(function(d){if(!d.hasAttribute('data-was'))d.setAttribute('data-was',d.open?'1':'0');d.open=true;});}
function restore(){document.querySelectorAll('details[data-was]').forEach(function(d){d.open=d.getAttribute('data-was')==='1';d.removeAttribute('data-was');});}
/* PDF: abre los details y espera a que carguen todas las imágenes */
function printDoc(){
  openAll();
  var pend=[].slice.call(document.images).filter(function(i){return !i.complete||!i.naturalWidth;});
  var fired=false;function go(){if(fired)return;fired=true;setTimeout(function(){window.print();},120);}
  if(!pend.length){go();return;}
  var left=pend.length;function one(){if(--left<=0)go();}
  pend.forEach(function(i){i.addEventListener('load',one);i.addEventListener('error',one);});
  setTimeout(go,5000);
}
window.addEventListener('beforeprint',openAll);
window.addEventListener('afterprint',restore);

(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var top=document.getElementById('top'), prog=document.getElementById('prog');

  /* Scroll suave a las anclas, sin librerías */
  document.querySelectorAll('a[href^="#"]').forEach(function(a){
    a.addEventListener('click',function(e){
      var id=a.getAttribute('href'), el=id.length>1&&document.querySelector(id);
      if(!el)return; e.preventDefault();
      var off=id==='#inicio'?-12:-76;
      window.scrollTo({top:el.getBoundingClientRect().top+window.scrollY+off,behavior:reduce?'auto':'smooth'});
    });
  });

  /* Copiar código */
  document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
    var c=b.closest('.code').querySelector('pre').innerText;
    var ok=function(){b.textContent='Copiado';setTimeout(function(){b.textContent='Copiar';},1600);};
    var ko=function(){b.textContent='Seleccioná y copiá';setTimeout(function(){b.textContent='Copiar';},2200);};
    if(navigator.clipboard)navigator.clipboard.writeText(c).then(ok,ko);else ko();
  });});

  /* Barra, progreso y menú según el scroll */
  var navLinks=[].slice.call(document.querySelectorAll('.menu a'));
  var navSecs=navLinks.map(function(l){return document.querySelector(l.getAttribute('href'));});
  var blues=[].slice.call(document.querySelectorAll('[data-nav="blue"]'));
  var ticking=false;
  function frame(){
    var vh=window.innerHeight, y=window.scrollY;
    var h=document.documentElement.scrollHeight-vh;
    prog.style.transform='scaleX('+(h>0?Math.min(1,y/h):0)+')';
    var onBlue=blues.some(function(s){var r=s.getBoundingClientRect();return r.top<=38&&r.bottom>=38;});
    top.classList.toggle('light',!onBlue);
    var mark=y+vh*.35, act=-1;
    navSecs.forEach(function(s,i){if(s&&s.offsetTop<=mark)act=i;});
    navLinks.forEach(function(l,i){l.classList.toggle('on',i===act);});
    ticking=false;
  }
  function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(frame);}}
  window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('resize',onScroll);frame();

  /* Aparición */
  var items=document.querySelectorAll('[data-r]');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    items.forEach(function(el){io.observe(el);});
  } else items.forEach(function(el){el.classList.add('in');});
})();
