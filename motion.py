import re
p = '/workspace/portfolio/index.html'
s = open(p).read()

# ---------------------------------------------------------------- 1. CSS
anchor_css = """  .veil:after{content:"";position:absolute;inset:0;opacity:.05;
    background-image:radial-gradient(rgba(255,255,255,.85) 1px,transparent 1px);background-size:3px 3px}"""
assert anchor_css in s
new_css = anchor_css + """

  /* ---------- drifting background field ---------- */
  #field{position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.85}

  /* ---------- cursor arrow ---------- */
  #cur{position:fixed;left:0;top:0;width:34px;height:34px;z-index:200;pointer-events:none;display:none;
    will-change:transform;opacity:1;transition:opacity .3s}
  #cur .k{position:absolute;inset:0;border-radius:999px;border:1px solid transparent;
    transition:background .28s var(--ease),border-color .28s var(--ease),transform .28s var(--ease)}
  #cur svg{position:absolute;inset:0;margin:auto;width:17px;height:17px;color:var(--lime);
    transition:color .28s var(--ease);will-change:transform}
  #cur.hot .k{background:var(--lime);border-color:var(--lime);transform:scale(1.5)}
  #cur.hot svg{color:#101725}
  html.cursor-on #cur{display:block}
  html.cursor-on body,html.cursor-on a,html.cursor-on button,html.cursor-on .proj{cursor:none}
  html.cursor-on input,html.cursor-on textarea,html.cursor-on select{cursor:auto}

  /* ---------- chapter sweep ---------- */
  #sweep{position:fixed;inset:0;z-index:280;pointer-events:none;display:none;background:var(--ink)}
  #sweep i{position:absolute;left:0;right:0;top:0;height:2px;background:var(--lime)}
  #sweep .lbl{position:absolute;inset:0;display:grid;place-items:center;
    font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;letter-spacing:.44em;
    text-transform:uppercase;color:var(--lime)}"""
s = s.replace(anchor_css, new_css, 1)

# curtain name styles
anchor_curtain_css = """  #curtain .bar i{display:block;height:100%;background:var(--lime);transform:scaleX(0);transform-origin:left}"""
assert anchor_curtain_css in s
s = s.replace(anchor_curtain_css, anchor_curtain_css + """
  #curtain .cwrap{display:grid;place-items:center;gap:20px}
  #curtain .cname{position:relative;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
    font-size:11.5px;letter-spacing:.34em;text-transform:uppercase;color:var(--fg);height:16px}
  #curtain .cname .ghost{visibility:hidden}
  #curtain .cname .typed{position:absolute;left:0;top:0;display:flex;align-items:center;height:16px;white-space:pre}
  #curtain .cname .caret{display:inline-block;width:6px;height:13px;background:var(--lime);margin-left:5px;
    animation:cblink .85s steps(1,end) infinite}
  @keyframes cblink{0%,49%{opacity:1}50%,100%{opacity:0}}""", 1)

# reduced motion
anchor_rm = """  [dir="rtl"] .sideindex{right:auto;left:26px;align-items:flex-start}"""
assert anchor_rm in s
s = s.replace(anchor_rm, """  @media (prefers-reduced-motion: reduce){
    #cur,#sweep{display:none!important}
    #curtain .cname .caret{animation:none}
    #field{opacity:.55}
  }
""" + anchor_rm, 1)

# ---------------------------------------------------------------- 2. markup
old_curtain = """<div id="curtain">
  <svg class="mono" viewBox="0 0 40 40" fill="none" aria-hidden="true">"""
assert old_curtain in s
new_curtain = """<canvas id="field" aria-hidden="true"></canvas>

<div id="curtain" aria-hidden="true">
  <div class="cwrap">
  <svg class="mono" viewBox="0 0 40 40" fill="none" aria-hidden="true">"""
s = s.replace(old_curtain, new_curtain, 1)

old_curtain_end = """  </svg>
  <div class="bar"><i></i></div>
</div>"""
assert old_curtain_end in s
new_curtain_end = """  </svg>
  <div class="cname">
    <span class="ghost">YOUSSEF ELSAYED</span>
    <span class="typed"><span id="cname-txt"></span><i class="caret"></i></span>
  </div>
  </div>
  <div class="bar"><i></i></div>
</div>

<div id="cur" aria-hidden="true">
  <span class="k"></span>
  <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 19 L19 5 M9 5 h10 v10" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>
</div>

<div id="sweep" aria-hidden="true"><i></i><span class="lbl"></span></div>"""
s = s.replace(old_curtain_end, new_curtain_end, 1)

# ---------------------------------------------------------------- 3. intro timeline
old_intro = """  /* ---------- intro ---------- */
  const intro=gsap.timeline();
  intro.to('#curtain .bar i',{scaleX:1,duration:.6,ease:'power2.inOut'})
       .to('#curtain',{yPercent:-100,duration:.8,ease:'power4.inOut'},'+=.05')
       .set('#curtain',{display:'none'})
       .from('.hero .mask>span',{yPercent:112,duration:1.05,stagger:.09,ease:'power4.out'},'-=.45')
       .from('.hero [data-fade]',{y:26,opacity:0,duration:.9,stagger:.08,ease:'power3.out'},'-=.7');"""
assert old_intro in s
new_intro = """  /* ---------- intro: the name types itself out, then the curtain lifts ---------- */
  const NAME='YOUSSEF ELSAYED';
  const HOLD=/(?:\\?|&)intro=hold/.test(location.search);   /* screenshot/debug: freeze mid-type */
  const nameEl=document.getElementById('cname-txt');
  const typed={n:0};
  const intro=gsap.timeline({paused:true});
  intro.from('#curtain .mono',{opacity:0,y:10,duration:.45,ease:'power2.out'})
       .to(typed,{n:NAME.length,duration:NAME.length*0.048,ease:'none',
         onUpdate:()=>{ if(nameEl) nameEl.textContent=NAME.slice(0,Math.round(typed.n)); }},'-=.15')
       .to('#curtain .bar i',{scaleX:1,duration:.55,ease:'power2.inOut'},'+=.2')
       .to('#curtain',{yPercent:-100,duration:.8,ease:'power4.inOut'},'+=.05')
       .set('#curtain',{display:'none'})
       .from('.hero .mask>span',{yPercent:112,duration:1.05,stagger:.09,ease:'power4.out'},'-=.45')
       .from('.hero [data-fade]',{y:26,opacity:0,duration:.9,stagger:.08,ease:'power3.out'},'-=.7');
  if(HOLD){ intro.seek(0.85); } else { intro.play(0); }"""
s = s.replace(old_intro, new_intro, 1)

# ---------------------------------------------------------------- 4. nav links -> sweep
old_nav = """      a.addEventListener('click',e=>{
        const id=a.getAttribute('href');
        if(id.length>1){e.preventDefault();lenis.scrollTo(id,{offset:-70});}
      });"""
assert old_nav in s
new_nav = """      a.addEventListener('click',e=>{
        const id=a.getAttribute('href');
        if(id.length>1){e.preventDefault();sweepTo(id,(a.textContent||'').trim(),-70);}
      });"""
s = s.replace(old_nav, new_nav, 1)

# ---------------------------------------------------------------- 5. arrows -> sweep
old_goto = """  const goto=(dir)=>{
    idx=Math.max(0,Math.min(secs.length-1,idx+dir));
    const y=secs[idx].offsetTop;
    lenis?lenis.scrollTo(y,{offset:-60}):window.scrollTo({top:y,behavior:'smooth'});
  };"""
assert old_goto in s
new_goto = """  const goto=(dir)=>{
    idx=Math.max(0,Math.min(secs.length-1,idx+dir));
    sweepTo(secs[idx],secLabel(secs[idx]),-60);
  };"""
s = s.replace(old_goto, new_goto, 1)

# ---------------------------------------------------------------- 6. new modules, inserted before the magnetic buttons block
old_mag = """  /* ---------- magnetic buttons ---------- */"""
assert old_mag in s
modules = """  /* ---------- chapter sweep (intro -> work -> about ...) ---------- */
  const SEC_LABELS={top:'INTRO',work:'WORK',about:'ABOUT',experience:'EXPERIENCE',skills:'SKILLS',contact:'CONTACT'};
  const secLabel=(el)=>{
    if(!el) return '';
    const id=el.id||'';
    if(SEC_LABELS[id]) return SEC_LABELS[id];
    const h=el.querySelector('h2,h3');
    return h?h.textContent.trim().slice(0,24).toUpperCase():'';
  };
  let sweeping=false;
  function sweepTo(target,label,offset){
    const el=typeof target==='string'?document.querySelector(target):target;
    if(!el) return;
    const y=Math.round(el.getBoundingClientRect().top+window.scrollY+(offset||0));
    if(reduced){ window.scrollTo(0,Math.max(0,y)); return; }
    if(sweeping) return;
    sweeping=true;
    const lbl=document.querySelector('#sweep .lbl');
    if(lbl) lbl.textContent=(label||secLabel(el)).toUpperCase();
    gsap.timeline({onComplete:()=>{sweeping=false;}})
      .set('#sweep',{display:'block',yPercent:100})
      .to('#sweep',{yPercent:0,duration:.38,ease:'power3.in'})
      .fromTo('#sweep .lbl',{opacity:0,y:10},{opacity:1,y:0,duration:.22,ease:'power2.out'},'-=.1')
      .add(()=>{ if(lenis) lenis.scrollTo(Math.max(0,y),{immediate:true}); else window.scrollTo(0,Math.max(0,y)); })
      .to('#sweep .lbl',{opacity:0,duration:.18},'+=.14')
      .to('#sweep',{yPercent:-100,duration:.5,ease:'power3.out'},'-=.06')
      .set('#sweep',{display:'none',yPercent:100});
  }
  window.sweepTo=sweepTo;

  /* ---------- background field: shapes that drift and parallax with scroll ---------- */
  const pointer={x:window.innerWidth/2,y:window.innerHeight/2};
  (function initField(){
    const cv=document.getElementById('field');
    if(!cv||!cv.getContext) return;
    const ctx=cv.getContext('2d');
    let W=0,H=0,shapes=[];
    function size(){
      const dpr=Math.min(window.devicePixelRatio||1,1.5);
      W=window.innerWidth; H=window.innerHeight;
      cv.width=Math.round(W*dpr); cv.height=Math.round(H*dpr);
      ctx.setTransform(dpr,0,0,dpr,0,0);
      const n=W<700?16:32;
      shapes=[];
      for(let i=0;i<n;i++){
        shapes.push({x:Math.random()*W,y:Math.random()*H,d:0.18+Math.random()*0.82,
          s:2.4+Math.random()*8,k:i%4,ph:Math.random()*Math.PI*2,
          sp:0.15+Math.random()*0.35,a:0.10+Math.random()*0.20,lime:Math.random()<0.35});
      }
    }
    function draw(t){
      ctx.clearRect(0,0,W,H);
      const sy=window.scrollY||0;
      const mx=(pointer.x-W/2)*0.02, my=(pointer.y-H/2)*0.02;
      for(let i=0;i<shapes.length;i++){
        const p=shapes[i];
        const px=(((p.x+mx*p.d+Math.sin(t*p.sp+p.ph)*10)%W)+W)%W;
        const py=(((p.y+my*p.d-sy*p.d*0.45+Math.cos(t*p.sp*0.8+p.ph)*12)%H)+H)%H;
        const col=p.lime?'rgba(201,226,101,'+p.a.toFixed(2)+')':'rgba(236,238,228,'+(p.a*0.75).toFixed(2)+')';
        ctx.strokeStyle=col; ctx.fillStyle=col; ctx.lineWidth=1;
        if(p.k===0){ ctx.beginPath(); ctx.arc(px,py,Math.max(1,p.s*0.26),0,6.2832); ctx.fill(); }
        else if(p.k===1){ ctx.beginPath(); ctx.arc(px,py,p.s,0,6.2832); ctx.stroke(); }
        else if(p.k===2){ ctx.beginPath(); ctx.moveTo(px,py-p.s); ctx.lineTo(px+p.s*0.87,py+p.s*0.5);
          ctx.lineTo(px-p.s*0.87,py+p.s*0.5); ctx.closePath(); ctx.stroke(); }
        else { ctx.beginPath(); ctx.moveTo(px-p.s*0.62,py); ctx.lineTo(px+p.s*0.62,py);
          ctx.moveTo(px,py-p.s*0.62); ctx.lineTo(px,py+p.s*0.62); ctx.stroke(); }
      }
    }
    size();
    if(reduced){ draw(0); window.addEventListener('resize',()=>{size();draw(0);}); return; }
    let last=0;
    (function loop(now){
      if(!document.hidden && now-last>33){ last=now; draw(now/1000); }
      requestAnimationFrame(loop);
    })(0);
    window.addEventListener('resize',size);
    window.addEventListener('mousemove',e=>{ pointer.x=e.clientX; pointer.y=e.clientY; },{passive:true});
  })();

  /* ---------- cursor arrow that travels with the pointer ---------- */
  (function initCursor(){
    if(reduced) return;
    if(!window.matchMedia('(pointer:fine)').matches) return;
    const el=document.getElementById('cur');
    if(!el) return;
    document.documentElement.classList.add('cursor-on');
    const svg=el.querySelector('svg');
    let tx=pointer.x,ty=pointer.y,cx=tx,cy=ty,lx=tx;
    window.addEventListener('mousemove',e=>{tx=e.clientX;ty=e.clientY;},{passive:true});
    document.addEventListener('mouseleave',()=>{el.style.opacity=0;});
    document.addEventListener('mouseenter',()=>{el.style.opacity=1;});
    document.addEventListener('mouseover',e=>{ if(e.target.closest&&e.target.closest('a,button,.proj,[data-card]')) el.classList.add('hot'); });
    document.addEventListener('mouseout',e=>{ if(e.target.closest&&e.target.closest('a,button,.proj,[data-card]')) el.classList.remove('hot'); });
    (function tick(){
      cx+=(tx-cx)*0.22; cy+=(ty-cy)*0.22;
      const vx=cx-lx; lx=cx;
      el.style.transform='translate3d('+(cx-17).toFixed(1)+'px,'+(cy-17).toFixed(1)+'px,0)';
      if(svg) svg.style.transform='rotate('+Math.max(-14,Math.min(14,vx*0.5)).toFixed(1)+'deg)';
      requestAnimationFrame(tick);
    })();
  })();

  /* ---------- magnetic buttons ---------- */"""
s = s.replace(old_mag, modules, 1)

open(p,'w').write(s)
print('patched', len(s))
