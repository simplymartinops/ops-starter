/* motion.js: the OPS front page's copy buttons and scroll motion. First-party, no libraries, no network, no storage.
   Does nothing when the visitor asks for reduced motion; the page is complete without it. */
/* Start and Update buttons: copy a prompt built into this page, then (for the two app buttons) open the app.
   No outside request, no storage; the prompts are embedded when the page is published (ops_publish.py). */
(function(){
  var data={}; try{data=JSON.parse(document.getElementById('ops-prompts').textContent)}catch(e){}
  var names={claude:'Claude',chatgpt:'ChatGPT'};
  function say(el,msg){var b=el.closest('[data-ops-block]')||el.parentNode, s=b&&b.querySelector('[data-ops-status]'); if(s){s.textContent='';setTimeout(function(){s.textContent=msg},30)}}
  function copy(text){
    if(navigator.clipboard&&window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function(ok,no){var t=document.createElement('textarea');t.value=text;t.setAttribute('readonly','');t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();
      try{document.execCommand('copy')?ok():no()}catch(e){no(e)} document.body.removeChild(t)});
  }
  document.addEventListener('click',function(ev){
    var el=ev.target.closest('[data-ops-copy]'); if(!el) return;
    var text=data[el.getAttribute('data-ops-copy')], app=el.getAttribute('data-ops-open');
    if(!text) return;   /* no embedded prompt: let the link open the app as a plain link */
    ev.preventDefault();
    var win=null;
    if(app==='claude') win=window.open('https://claude.ai/new?q='+encodeURIComponent(text),'_blank','noopener');
    else if(app==='chatgpt') win=window.open('https://chatgpt.com/','_blank','noopener');
    copy(text).then(function(){
      say(el, app==='claude' ? 'Copied, and Claude is opening with it in the message box. If it asks you to sign in, paste it after.'
            : app==='chatgpt' ? 'Copied. ChatGPT is opening: paste it into the message box (Cmd-V or Ctrl-V), read it, then send.'
            : 'Copied. Paste it into a chat with your AI.');
    },function(){
      say(el,'Your browser blocked the copy. Open the prompt on GitHub and copy it from there.');
    });
  });
})();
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
