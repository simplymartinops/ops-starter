/* motion.js: scroll motion for the OPS front page. First-party, no libraries, no network, no storage.
   Does nothing when the visitor asks for reduced motion; the page is complete without it. */
(function(){
  if(!window.matchMedia||matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var root=document.documentElement; root.classList.add('js-motion');
  var app=document.querySelector('.stage'), back=document.querySelector('.backdrop'), loop=document.querySelector('.loop');
  var appEl=document.querySelector('.app'), chat=document.querySelector('.chat');
  var rv=document.querySelectorAll('.reveal');
  function clamp(x){return x<0?0:x>1?1:x}
  var ticking=false;
  function frame(){
    ticking=false; var vh=innerHeight, y=scrollY;
    if(back) back.style.setProperty('--p',Math.min(y,1200)*0.22);
    if(app){var r=app.getBoundingClientRect(); var t=clamp((r.top-vh*0.25)/(vh*0.6));
      appEl.style.setProperty('--t',t.toFixed(3)); chat.style.setProperty('--t',t.toFixed(3));}
    for(var i=0;i<rv.length;i++){var el=rv[i]; if(!el.classList.contains('in')&&el.getBoundingClientRect().top<vh*0.92) el.classList.add('in');}
    if(loop){var l=loop.getBoundingClientRect(); loop.style.setProperty('--d',clamp((vh*0.9-l.top)/(vh*0.5)).toFixed(3));}
  }
  function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(frame)}}
  addEventListener('scroll',onScroll,{passive:true}); addEventListener('resize',onScroll); frame();
})();
