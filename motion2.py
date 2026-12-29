import re
p = '/workspace/portfolio/index.html'
s = open(p).read()
def rep(old, new, n=1):
    global s
    assert old in s, old[:120]
    s = s.replace(old, new, n)

# ---------------------------------------------------------------- font + head
rep('<link rel="preconnect" href="https://cdn.jsdelivr.net" />',
    '<link rel="preconnect" href="https://cdn.jsdelivr.net" />\n'
    '<link rel="preload" href="assets/caveat-sub.woff2" as="font" type="font/woff2" crossorigin>')

rep('<style>\n  :root{',
    """<style>
  @font-face{
    font-family:'YE Hand';
    src:url(assets/caveat-sub.woff2) format('woff2');
    font-weight:600;font-style:normal;font-display:swap;
    unicode-range:U+0020-007E;
  }
  :root{""")

# script font family
rep('''  .script{font-family:"Segoe Script","Bradley Hand",cursive;font-size:clamp(30px,3.4vw,44px);color:var(--lime);line-height:1;margin-bottom:6px;transform:rotate(-3deg);display:inline-block}''',
    '''  .script{font-family:'YE Hand',"Segoe Script","Bradley Hand",cursive;font-weight:600;
    font-size:clamp(32px,3.6vw,48px);color:var(--lime);line-height:1;margin-bottom:8px;
    transform:rotate(-3deg);display:inline-block}''')

# ---------------------------------------------------------------- new CSS: thread, dots, outro
rep('''  /* ---------- curtain ---------- */''',
    """  /* ---------- connecting thread ---------- */
  #thread{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0;overflow:visible}
  #thread path{stroke:rgba(201,226,101,.40)}
  #threaddot{position:absolute;left:0;top:0;width:7px;height:7px;border-radius:999px;background:var(--lime);
    box-shadow:0 0 0 4px rgba(201,226,101,.12);pointer-events:none;z-index:0;opacity:0;transition:opacity .6s}
  #threaddot.on{opacity:1}
  @media(max-width:700px){#thread path{stroke:rgba(201,226,101,.26)}}

  /* ---------- portrait halftone ---------- */
  .portrait #dots{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}
  .portrait .pimg{transition:opacity .8s var(--ease)}
  .portrait.halftone .pimg{opacity:0}
  .portrait.halftone .screen{opacity:0}

  /* ---------- outro ---------- */
  .outro{overflow:hidden}
  .outro .signature{font-family:'YE Hand',"Segoe Script",cursive;font-weight:600;
    font-size:clamp(58px,11vw,140px);line-height:.9;color:var(--lime);transform:rotate(-4deg);
    display:block;margin:0 0 -6px -6px;opacity:.92;position:relative;z-index:0}
  .outro .wrap{position:relative;z-index:1}
  .outro-addr{display:flex;align-items:center;gap:12px;margin-top:56px;
    font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11px;letter-spacing:.3em;
    text-transform:uppercase;color:var(--muted)}
  .outro-addr:before{content:"";width:9px;height:9px;background:var(--lime);display:block}
  @media (prefers-reduced-motion: reduce){
    #thread path{stroke-dasharray:none!important;stroke-dashoffset:0!important}
    #threaddot{display:none}
  }

  /* ---------- curtain ---------- */""")

# ---------------------------------------------------------------- thread markup
rep('''<main id="top">''',
    '''<main id="top">

  <svg id="thread" viewBox="0 0 100 1000" preserveAspectRatio="none" aria-hidden="true">
    <path id="threadpath" d="M 12 -10 C 92 96, 2 206, 64 322 C 98 388, 6 452, 42 548 C 80 646, 2 716, 54 812 C 92 884, 18 942, 44 1010"
      fill="none" stroke-width="1.1" vector-effect="non-scaling-stroke" stroke-linecap="round"/>
  </svg>
  <span id="threaddot" aria-hidden="true"></span>''')

# ---------------------------------------------------------------- kickers + lime periods
rep('''      <div class="workhead">
        <h2 class="sec-title"><span class="mask"><span data-line>Work</span></span></h2>''',
    '''      <div class="script" data-fade>Selected work</div>
      <div class="workhead">
        <h2 class="sec-title"><span class="mask"><span data-line>Work<span class="lime">.</span></span></span></h2>''')

rep('''          <h2 class="sec-title"><span class="mask"><span data-line>About</span></span></h2>''',
    '''          <h2 class="sec-title"><span class="mask"><span data-line>About<span class="lime">.</span></span></span></h2>''')

rep('''      <h2 class="sec-title" style="margin-bottom:44px"><span class="mask"><span data-line>Experience</span></span></h2>''',
    '''      <div class="script" data-fade>Career</div>
      <h2 class="sec-title" style="margin-bottom:44px"><span class="mask"><span data-line>Experience<span class="lime">.</span></span></span></h2>''')

rep('''      <h2 class="sec-title" style="margin-bottom:44px"><span class="mask"><span data-line>Toolkit</span></span></h2>''',
    '''      <div class="script" data-fade>Day to day</div>
      <h2 class="sec-title" style="margin-bottom:44px"><span class="mask"><span data-line>Toolkit<span class="lime">.</span></span></span></h2>''')

# ---------------------------------------------------------------- outro markup
rep('''      <div class="script" data-fade>Let's talk</div>
      <h2 class="big">''',
    '''      <div class="script" data-fade>Let's talk</div>
      <div class="signature" aria-hidden="true">Yousef Elsayed</div>
      <h2 class="big">''')

rep('''      <div class="foot">
        <span>Yousef Elsayed · MUST · Computer Science · 2027</span>''',
    '''      <div class="outro-addr">uosiphsayed.github.io</div>
      <div class="foot">
        <span>Yousef Elsayed · MUST · Computer Science · 2027</span>''')

# ---------------------------------------------------------------- portrait canvas
rep('''          <img class="pimg" id="pimg" src="assets/portrait.jpg" alt="Yousef Elsayed" />''',
    '''          <img class="pimg" id="pimg" src="assets/portrait.jpg" alt="Yousef Elsayed" />
          <canvas id="dots" aria-hidden="true"></canvas>''')

# ---------------------------------------------------------------- halftone: shuffle + activate
rep('''    function paint(progress){
      ctx.clearRect(0,0,w,h);''',
    '''    function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));const t=a[i];a[i]=a[j];a[j]=t;}}

    function paint(progress){
      ctx.clearRect(0,0,w,h);
      if(progress>0.02 && dots.length>150) box.classList.add('halftone');''')

rep('''        dots.push({x:px,y:py,r:1.6*(0.5+dens),a:0.2+dens*0.75,lime:Math.random()<0.05});
      }
      paint(reduced?1:portraitProgress);''',
    '''        dots.push({x:px,y:py,r:1.6*(0.5+dens),a:0.2+dens*0.75,lime:Math.random()<0.05});
      }
      shuffle(dots);
      paint(reduced?1:portraitProgress);''')

rep('''      paint(reduced?1:portraitProgress);
      if(typeof ScrollTrigger!=='undefined') ScrollTrigger.refresh();''',
    '''      shuffle(dots);
      paint(reduced?1:portraitProgress);
      if(typeof ScrollTrigger!=='undefined') ScrollTrigger.refresh();''')

rep('''  drawDots=null;''', '''  drawDots=buildHalftone();''')

# ---------------------------------------------------------------- intro hold seek fix
rep('''  if(HOLD){ intro.seek(0.85); } else { intro.play(0); }''',
    '''  if(HOLD){ intro.seek(0.85,false); } else { intro.play(0); }''')

# ---------------------------------------------------------------- cards fly in
rep('''    gsap.fromTo(card,
      {yPercent:12,clipPath:'inset(16% 0% 0% 0% round 20px)',opacity:0},
      {yPercent:0,clipPath:'inset(0% 0% 0% 0% round 20px)',opacity:1,duration:1.15,ease:'power3.out',
       scrollTrigger:{trigger:card,start:'top 92%',toggleActions:'play none none reverse'}});''',
    '''    gsap.fromTo(card,
      {yPercent:16,rotate:i%2?1.4:-1.4,scale:.97,opacity:0},
      {yPercent:0,rotate:0,scale:1,opacity:1,duration:1.1,ease:'power3.out',
       scrollTrigger:{trigger:card,start:'top 94%',toggleActions:'play none none reverse'}});''')

# ---------------------------------------------------------------- thread + drift + halftone trigger
rep('''  /* ---------- chapter sweep (intro -> work -> about ...) ---------- */''',
    '''  /* ---------- connecting thread: one line drawn as you scroll ---------- */
  (function threadLine(){
    const path=document.getElementById('threadpath');
    const dot=document.getElementById('threaddot');
    const mainEl=document.getElementById('top');
    if(!path||!mainEl||reduced) return;
    const L=path.getTotalLength();
    path.style.strokeDasharray=L; path.style.strokeDashoffset=L;
    ScrollTrigger.create({trigger:mainEl,start:'top top',end:'bottom bottom',scrub:.4,
      onUpdate:self=>{
        const p=self.progress;
        path.style.strokeDashoffset=(L*(1-p)).toFixed(1);
        if(dot){
          const pt=path.getPointAtLength(L*p);
          dot.style.transform='translate3d('+(pt.x/100*mainEl.clientWidth-3.5).toFixed(1)+'px,'+(pt.y/1000*mainEl.clientHeight-3.5).toFixed(1)+'px,0)';
          dot.classList.toggle('on',p>0.005&&p<0.995);
        }
      }});
  })();

  /* ---------- floating captions drift ---------- */
  gsap.utils.toArray('.script,.tagline,.outro-addr').forEach(el=>{
    gsap.to(el,{yPercent:-14,ease:'none',
      scrollTrigger:{trigger:el,start:'top bottom',end:'bottom top',scrub:true}});
  });

  /* ---------- portrait: dots converge out of noise ---------- */
  if(drawDots){
    const po={v:0};
    gsap.to(po,{v:1,duration:1.5,ease:'power2.out',
      scrollTrigger:{trigger:'[data-portrait]',start:'top 82%',once:true},
      onUpdate:()=>{ portraitProgress=po.v; drawDots(po.v); }});
  }

  /* ---------- chapter sweep (intro -> work -> about ...) ---------- */''')

# ---------------------------------------------------------------- arabic map
rep("""    ['.script',['أهلاً!','خلّينا نتكلم']],""",
    """    ['.script',['أعمال مختارة','أهلاً!','المسار المهني','يوم بيوم','خلّينا نتكلم']],""")

for old,new in [
    ("['#work .sec-title .mask>span','الأعمال']", "['#work .sec-title .mask>span','الأعمال<span class=\"lime\">.</span>']"),
    ("['#about .sec-title .mask>span','نبذة']", "['#about .sec-title .mask>span','نبذة<span class=\"lime\">.</span>']"),
    ("['#experience .sec-title .mask>span','الخبرة']", "['#experience .sec-title .mask>span','الخبرة<span class=\"lime\">.</span>']"),
    ("['#skills .sec-title .mask>span','الأدوات']", "['#skills .sec-title .mask>span','الأدوات<span class=\"lime\">.</span>']"),
]:
    rep(old,new)

open(p,'w').write(s)
print('pass2 patched', len(s))
