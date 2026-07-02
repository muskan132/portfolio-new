  var root=document.documentElement, nav=document.getElementById('nav'), toggle=document.getElementById('themeToggle');
  var hamburger=document.getElementById('hamburger'), mobileMenu=document.getElementById('mobileMenu');
  var sun='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  var moon='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  function gS(){try{return localStorage.getItem("theme");}catch(e){return null;}} function sS(v){try{localStorage.setItem("theme",v);}catch(e){}}
  function setTheme(t){root.setAttribute("data-theme",t); toggle.innerHTML=(t==="dark")?sun:moon;}
  setTheme(gS()||(window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"));
  toggle.addEventListener("click",function(){var n=root.getAttribute("data-theme")==="dark"?"light":"dark"; setTheme(n); sS(n);});
  window.addEventListener("scroll",function(){nav.classList.toggle("scrolled",window.scrollY>8);});
  hamburger.addEventListener("click",function(){var o=mobileMenu.classList.toggle("open"); hamburger.setAttribute("aria-expanded",o);});
  mobileMenu.querySelectorAll("a").forEach(function(a){a.addEventListener("click",function(){mobileMenu.classList.remove("open");});});
  // ===== Floating wand: TAP to enter wand mode (then tap titles), or DRAG to paint magic across titles =====
  var fw=document.getElementById('floatWand'), bd=document.body, fwh=document.getElementById('fwHint');
  function reduceMotion(){return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;}
  var suppressClick=false;
  if(fw){
    var dragging=false, moved=false, sx=0, sy=0, hcx=0, hcy=0;
    function showHint(){ if(fwh){ fwh.classList.add('show'); clearTimeout(fwh._t); fwh._t=setTimeout(function(){fwh.classList.remove('show');},3200);} }
    fw.addEventListener('pointerdown', function(e){
      dragging=true; moved=false; sx=e.clientX; sy=e.clientY;
      var r=fw.getBoundingClientRect(); hcx=r.left+r.width/2; hcy=r.top+r.height/2;
      try{ fw.setPointerCapture(e.pointerId); }catch(_){}
      e.preventDefault();
    });
    fw.addEventListener('pointermove', function(e){
      if(!dragging) return;
      var dx=e.clientX-sx, dy=e.clientY-sy;
      if(!moved && (Math.abs(dx)+Math.abs(dy))>7){
        moved=true; fw.classList.add('dragging'); fw.classList.add('wand-lit'); bd.classList.add('wand-on');
        if(fwh) fwh.classList.remove('show');
      }
      if(moved){
        fw.style.transform='translate('+(e.clientX-hcx)+'px,'+(e.clientY-hcy)+'px) rotate(-14deg)';
        paintAt(e.clientX, e.clientY);
      }
    });
    function endPointer(e){
      if(!dragging) return;
      dragging=false;
      try{ fw.releasePointerCapture(e.pointerId); }catch(_){}
      if(moved){
        suppressClick=true;
        fw.classList.remove('dragging'); fw.classList.add('returning');
        fw.style.transform='';
        bd.classList.remove('wand-on'); fw.classList.remove('wand-lit');
        setTimeout(function(){ fw.classList.remove('returning'); },440);
      } else {
        var on=bd.classList.toggle('wand-on');
        fw.setAttribute('aria-pressed', on);
        fw.classList.toggle('wand-lit', on);
        fw.animate([{transform:'rotate(0)'},{transform:'rotate(-18deg)'},{transform:'rotate(14deg)'},{transform:'rotate(0)'}],{duration:480});
        if(on) showHint(); else if(fwh) fwh.classList.remove('show');
      }
    }
    fw.addEventListener('pointerup', endPointer);
    fw.addEventListener('pointercancel', endPointer);
  }
  function paintAt(x,y){
    var els=document.querySelectorAll('.magicable'), i;
    for(i=0;i<els.length;i++){
      var el=els[i], r=el.getBoundingClientRect();
      if(x>=r.left-4 && x<=r.right+4 && y>=r.top-4 && y<=r.bottom+4){
        if(!el.classList.contains('magic')){ el.classList.add('magic'); wandSparkle(el); }
      }
    }
  }
  document.addEventListener('click', function(e){
    if(suppressClick){ suppressClick=false; return; }
    if(!bd.classList.contains('wand-on')) return;
    if(e.target.closest && e.target.closest('#floatWand')) return;
    var el=e.target.closest ? e.target.closest('.magicable') : null;
    if(!el) return;
    var nowOn=el.classList.toggle('magic');
    if(nowOn) wandSparkle(el);
  });
  function wandSparkle(el){
    if(reduceMotion()) return;
    var r=el.getBoundingClientRect(), n=12, i;
    for(i=0;i<n;i++){
      var sp2=document.createElement('span'); sp2.className='sparkle';
      sp2.style.left=(r.left+window.scrollX+Math.random()*r.width)+'px';
      sp2.style.top=(r.top+window.scrollY+Math.random()*r.height)+'px';
      var a=Math.random()*6.283, d=26+Math.random()*46;
      sp2.style.setProperty('--dx',(Math.cos(a)*d).toFixed(1)+'px');
      sp2.style.setProperty('--dy',(Math.sin(a)*d).toFixed(1)+'px');
      sp2.style.animationDelay=(Math.random()*120).toFixed(0)+'ms';
      bd.appendChild(sp2);
      (function(z){setTimeout(function(){z.remove();},950);})(sp2);
    }
  }
  // ===== Navbar wand: MAGIC MODE — rewrites copy into plain language =====
  var mgb=document.getElementById('magicBtn'), mbar=document.getElementById('magicBar'), moff=document.getElementById('magicOff');
  var ambTimer=null, COLORS=['#ffffff','#E8C9FF','#FFD66B','#A9C9FF','#FFB3D9'];
  function startAmbient(){
    if(ambTimer || reduceMotion()) return;
    ambTimer=setInterval(function(){
      if(!bd.classList.contains('magic-mode')){ stopAmbient(); return; }
      var s=document.createElement('span'); s.className='amb-spark';
      s.style.left=(Math.random()*100)+'vw';
      s.style.top=(42+Math.random()*54)+'vh';
      var c=COLORS[(Math.random()*COLORS.length)|0];
      s.style.background='radial-gradient(circle, '+c+' 0%, rgba(255,255,255,0) 70%)';
      document.body.appendChild(s);
      setTimeout(function(){ s.remove(); }, 2400);
    }, 480);
  }
  function stopAmbient(){ if(ambTimer){ clearInterval(ambTimer); ambTimer=null; } }
  function setMagic(on){
    if(on && !bd.classList.contains('magic-mode')){
      window._prevTheme=document.documentElement.getAttribute('data-theme')||'light';
      document.documentElement.setAttribute('data-theme','dark');
    } else if(!on && bd.classList.contains('magic-mode')){
      document.documentElement.setAttribute('data-theme', window._prevTheme||'light');
    }
    bd.classList.toggle('magic-mode', on);
    if(mgb){ mgb.setAttribute('aria-pressed', on); mgb.classList.toggle('wand-lit', on); mgb.setAttribute('data-tip', on ? 'Magic\u2019s on \u2014 tap to turn it off' : 'Too much jargon? Turn the magic on \u2728'); }
    if(mbar){ mbar.classList.toggle('show', on); clearTimeout(mbar._t); if(on){ mbar._t=setTimeout(function(){ mbar.classList.remove('show'); }, 4800); } }
    var els=document.querySelectorAll('[data-magic]'), i;
    for(i=0;i<els.length;i++){
      var el=els[i];
      if(on){
        if(el.getAttribute('data-orig')===null){ el.setAttribute('data-orig', el.innerHTML); }
        el.innerHTML=el.getAttribute('data-magic');
      } else if(el.getAttribute('data-orig')!==null){
        el.innerHTML=el.getAttribute('data-orig');
      }
    }
    if(on) startAmbient(); else stopAmbient();
  }
  if(mgb){ mgb.addEventListener('click', function(){
      var willOn=!bd.classList.contains('magic-mode');
      setMagic(willOn);
      if(willOn){ mgb.animate([{transform:'rotate(0)'},{transform:'rotate(-18deg)'},{transform:'rotate(14deg)'},{transform:'rotate(0)'}],{duration:480}); }
  }); }
  if(moff){ moff.addEventListener('click', function(){ setMagic(false); }); }
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("visible"); io.unobserve(e.target);}});},{threshold:0.12});
    document.querySelectorAll(".reveal, .proj2-card, .paper-card, .award-card, .lead-card, .edu-row").forEach(function(el){io.observe(el);});
  } else { document.querySelectorAll(".reveal, .proj2-card, .paper-card, .award-card, .lead-card, .edu-row").forEach(function(el){el.classList.add("visible");}); }

  document.querySelectorAll('.tl-toggle').forEach(function(btn){
    btn.addEventListener('click', function(){
      var card=btn.closest('.tl-card');
      var open=card.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
      btn.firstChild.textContent = open ? 'Less detail' : 'More details';
    });
  });

  var filters=document.querySelectorAll('.pf'); var cards=document.querySelectorAll('.proj-card');
  filters.forEach(function(btn){
    btn.addEventListener('click', function(){
      filters.forEach(function(b){b.classList.remove('active');}); btn.classList.add('active');
      var f=btn.getAttribute('data-filter');
      cards.forEach(function(c){
        var cats=c.getAttribute('data-cats')||'';
        c.classList.toggle('hide', !(f==='all' || cats.indexOf(f)>-1));
      });
    });
  });

  // project filters
  var filters=document.querySelectorAll('.pf'); var pcards=document.querySelectorAll('.proj2-card');
  filters.forEach(function(btn){
    btn.addEventListener('click', function(){
      filters.forEach(function(b){b.classList.remove('active');}); btn.classList.add('active');
      var f=btn.getAttribute('data-filter');
      pcards.forEach(function(c){ var cats=c.getAttribute('data-cats')||''; var show=(f==='all'||cats.indexOf(f)>-1); c.classList.toggle('hide', !show); if(show) c.classList.add('visible'); });
    });
  });
  // project modal
  var overlay=document.getElementById('projModal');
  if(overlay){
    var body=document.getElementById('modalBody'), closeBtn=document.getElementById('modalClose');
    function openModal(card){ var full=card.querySelector('.proj2-full'); if(!full) return; body.innerHTML=full.innerHTML; overlay.classList.add('open'); overlay.setAttribute('aria-hidden','false'); }
    function closeModal(){ overlay.classList.remove('open'); overlay.setAttribute('aria-hidden','true'); }
    document.querySelectorAll('.proj2-card, .paper-card').forEach(function(c){
      c.addEventListener('click', function(){ openModal(c); });
      c.addEventListener('keydown', function(e){ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); openModal(c); } });
    });
    closeBtn.addEventListener('click', closeModal);
    overlay.addEventListener('click', function(e){ if(e.target===overlay) closeModal(); });
    document.addEventListener('keydown', function(e){ if(e.key==='Escape') closeModal(); });
  }

  // scroll-linked timeline progress fill
  function updFills(){
    document.querySelectorAll('.tl-track').forEach(function(t){
      var f=t.querySelector('.tl-fill'); if(!f) return;
      var r=t.getBoundingClientRect(); var vh=window.innerHeight||document.documentElement.clientHeight;
      var h=Math.min(Math.max((vh*0.6)-r.top,0), Math.max(r.height-20,0));
      f.style.height=h+'px';
    });
  }
  window.addEventListener('scroll',updFills,{passive:true});
  window.addEventListener('resize',updFills);
  updFills();
  // ===== Contact form: AJAX submit -> clean redirect, graceful errors =====
  var cform=document.querySelector('form[name="contact"]');
  if(cform){
    cform.addEventListener('submit', function(e){
      e.preventDefault();
      var st=document.getElementById('cfStatus'), btn=cform.querySelector('.cf-btn');
      if(btn){ btn.disabled=true; btn.dataset.label=btn.textContent; btn.textContent='Sending\u2026'; }
      if(st){ st.className='cf-status'; st.textContent=''; }
      var body=new URLSearchParams(new FormData(cform)).toString();
      fetch('/', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'}, body:body})
        .then(function(r){ if(r.ok){ window.location.assign('/thank-you.html'); } else { throw new Error('HTTP '+r.status); } })
        .catch(function(){
          if(btn){ btn.disabled=false; btn.textContent=btn.dataset.label||'Send message'; }
          if(st){ st.className='cf-status err'; st.innerHTML='That didn\u2019t go through. Please email me directly at <a href="mailto:muskangoyal4000@gmail.com">muskangoyal4000@gmail.com</a>.'; }
        });
    });
  }

  // cursor sparkle trail (magic mode, pointer devices)
  var lastTrail=0;
  window.addEventListener('mousemove', function(e){
    if(!bd.classList.contains('magic-mode')) return;
    if(reduceMotion && reduceMotion()) return;
    if(window.matchMedia && matchMedia('(pointer: coarse)').matches) return;
    var now=Date.now(); if(now-lastTrail<55) return; lastTrail=now;
    var s=document.createElement('span'); s.className='trail-spark';
    s.style.left=e.clientX+'px'; s.style.top=e.clientY+'px';
    var c=['#ffffff','#E8C9FF','#FFD66B','#A9C9FF'][(Math.random()*4)|0];
    s.style.background='radial-gradient(circle, '+c+' 0%, rgba(255,255,255,0) 70%)';
    document.body.appendChild(s);
    setTimeout(function(){ s.remove(); }, 740);
  });

  // award card + leadership card expand
  document.addEventListener('click', function(e){
    var a=e.target.closest ? e.target.closest('.award-card.has-desc, .hstat.has-desc, .stat-tile.has-desc') : null;
    if(a){ var o=a.classList.toggle('open'); a.setAttribute('aria-expanded', o); return; }
    var lm=e.target.closest ? e.target.closest('.lead-more') : null;
    if(lm){ var card=lm.closest('.lead-card'); if(card){ var oo=card.classList.toggle('open'); lm.setAttribute('aria-expanded', oo); } }
  });
  document.addEventListener('keydown', function(e){
    var t=e.target;
    if((e.key==='Enter'||e.key===' ') && t.classList && t.classList.contains('has-desc') &&
       (t.classList.contains('award-card')||t.classList.contains('hstat')||t.classList.contains('stat-tile'))){
      e.preventDefault(); var o=t.classList.toggle('open'); t.setAttribute('aria-expanded', o);
    }
  });

  // rotating role tagline (typewriter)
  (function(){
    var rot=document.getElementById('rotator');
    if(!rot) return;
    var roles=["AI Product Manager","Tech Strategy Consultant","Product Marketer","AI/ML Specialist"];
    if(reduceMotion && reduceMotion()){ rot.textContent=roles[0]; return; }
    var i=0, ch=0, del=false;
    rot.textContent='';
    function tick(){
      var w=roles[i];
      if(!del){
        ch++; rot.textContent=w.slice(0,ch);
        if(ch===w.length){ del=true; return setTimeout(tick,1500); }
        return setTimeout(tick,75);
      }
      ch--; rot.textContent=w.slice(0,ch);
      if(ch===0){ del=false; i=(i+1)%roles.length; return setTimeout(tick,350); }
      return setTimeout(tick,45);
    }
    setTimeout(tick,550);
  })();
