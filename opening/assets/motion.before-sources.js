/* DESIGN AI 8.0 opening deck: motion engine (GSAP).
   The deck script fires `deck:go` on every slide change; this file runs the
   transition and the scene of the slide that comes in. Every scene builds from
   a clean state, so going back and forth always replays it in full. */
(function(){
  if(!window.gsap) return;
  const G=gsap, stage=document.getElementById('stage');
  const slides=[...document.querySelectorAll('.slide')];
  G.defaults({ease:'power3.out'});

  /* ---------- helpers ---------- */
  const $=(s,r)=>r.querySelector(s), $$=(s,r)=>[...r.querySelectorAll(s)];
  const dIndex=el=>{const m=el.className.match(/\bd(\d)\b/);return m?+m[1]:0};

  // wrap words (or chars) of every text node in el; nested tags stay intact
  function split(el,mode){
    if(!el||el.dataset.split===mode) return el?$$(mode==='chars'?'.ch':'.wi',el):[];
    const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
    const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
    nodes.forEach(n=>{
      if(n.parentNode.closest('.wi,.ch')) return;
      if(!n.textContent.trim()) return;
      const frag=document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach(tok=>{
        if(!tok) return;
        if(/^\s+$/.test(tok)){frag.appendChild(document.createTextNode(tok));return}
        if(mode==='chars'){
          [...tok].forEach(c=>{const s=document.createElement('span');s.className='ch';s.textContent=c;frag.appendChild(s)});
        }else{
          const w=document.createElement('span');w.className='w';
          const i=document.createElement('span');i.className='wi';i.textContent=tok;
          w.appendChild(i);frag.appendChild(w);
        }
      });
      n.parentNode.replaceChild(frag,n);
    });
    el.dataset.split=mode;
    return $$(mode==='chars'?'.ch':'.wi',el);
  }

  // count a number inside el from 0 to its own value
  function countUp(tl,el,at,dur){
    const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let node;
    while(walker.nextNode()){if(/\d/.test(walker.currentNode.textContent)){node=walker.currentNode;break}}
    if(!node) return;
    if(!node._orig) node._orig=node.textContent;
    const orig=node._orig, m=orig.match(/[\d,]*\.?\d+/); if(!m) return;
    const raw=m[0], target=parseFloat(raw.replace(/,/g,'')); if(!target) return;
    const dec=(raw.split('.')[1]||'').length, comma=raw.includes(',');
    const fmt=v=>{let s=v.toFixed(dec);if(comma)s=Number(s).toLocaleString('en-US');return orig.replace(raw,s)};
    const o={v:0};node.textContent=fmt(0);
    tl.to(o,{v:target,duration:dur||1.4,ease:'power2.out',onUpdate:()=>{node.textContent=fmt(o.v)}},at);
  }

  // mono label that decodes itself
  const GLYPHS='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/#_+';
  function scramble(tl,el,at,dur){
    if(!el) return;
    if(el._orig==null) el._orig=el.textContent;
    const txt=el._orig, o={p:0};
    tl.to(o,{p:1,duration:dur||.9,ease:'none',onStart:()=>{el.style.opacity=1},onUpdate:()=>{
      const n=Math.floor(o.p*txt.length);let s='';
      for(let i=0;i<txt.length;i++){const c=txt[i];s+=(i<n||c===' '||c==='·')?c:GLYPHS[(Math.random()*GLYPHS.length)|0]}
      el.textContent=s;
    },onComplete:()=>{el.textContent=txt}},at);
  }

  // offset of el inside its slide, unaffected by stage scale or transforms
  function local(el,slide){
    let x=0,y=0,n=el;
    while(n&&n!==slide){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}
    return {x,y,w:el.offsetWidth,h:el.offsetHeight};
  }

  /* ---------- ambient: rising bubbles (crisp, no glow) ---------- */
  function bubbles(slide,ctx,opts){
    let cv=$('canvas.bub',slide);
    if(!cv){cv=document.createElement('canvas');cv.className='bub';cv.width=1920;cv.height=1080;
      const c=$('.content',slide);slide.insertBefore(cv,c)}
    const g=cv.getContext('2d'),N=(opts&&opts.n)||28,xMin=(opts&&opts.xMin)||0,xMax=(opts&&opts.xMax)||1920;
    const B=[...Array(N)].map(()=>({x:xMin+Math.random()*(xMax-xMin),y:1080+Math.random()*1100,r:3+Math.random()*13,
      v:28+Math.random()*60,ph:Math.random()*6.3,f:Math.random()<.45,c:Math.random()<.2?'#38C8F0':'#D6F225'}));
    let last=performance.now(),raf;
    const tick=t=>{const dt=Math.min(.05,(t-last)/1000);last=t;g.clearRect(0,0,1920,1080);
      B.forEach(b=>{b.y-=b.v*dt;b.ph+=dt*1.6;const x=b.x+Math.sin(b.ph)*10;
        if(b.y<-30){b.y=1080+Math.random()*200;b.x=xMin+Math.random()*(xMax-xMin)}
        g.beginPath();g.arc(x,b.y,b.r,0,6.283);
        if(b.f){g.fillStyle=b.c;g.fill()}g.lineWidth=2;g.strokeStyle='#101012';g.stroke();
        if(b.r>7){g.beginPath();g.arc(x-b.r*.35,b.y-b.r*.35,b.r*.22,0,6.283);g.fillStyle='#fff';g.fill()}
      });raf=requestAnimationFrame(tick)};
    raf=requestAnimationFrame(tick);ctx.rafs.push(()=>cancelAnimationFrame(raf));
  }


  /* ---------- particles that gather into a headline (Daniel's vapor text, in ink and lime) ---------- */
  function vapor(slide,h,tl,at,ctx){
    const r=local(h,slide),cs=getComputedStyle(h),fs=parseFloat(cs.fontSize),lh=parseFloat(cs.lineHeight)||fs*.92;
    const lines=h.innerText.split('\n').map(x=>x.trim()).filter(Boolean);
    const off=document.createElement('canvas');off.width=1920;off.height=1080;const o=off.getContext('2d');
    o.font='900 '+fs+'px Ploni';o.direction='rtl';o.textAlign='right';o.fillStyle='#000';
    lines.forEach((ln,i)=>o.fillText(ln,r.x+r.w,r.y+lh*i+fs*.78));
    const d=o.getImageData(0,0,1920,1080).data,P=[],step=5;
    for(let y=Math.max(0,r.y-20);y<Math.min(1080,r.y+r.h+40);y+=step)for(let x=Math.max(0,r.x-40);x<Math.min(1920,r.x+r.w+40);x+=step){
      if(d[(y*1920+x)*4+3]>120){const li=Math.min(lines.length-1,Math.floor((y-r.y)/lh));
        const a=Math.random()*6.283,R=500+Math.random()*900;
        P.push({tx:x,ty:y,sx:x+Math.cos(a)*R,sy:y+Math.sin(a)*R*.6,dl:Math.random()*.7,c:li===lines.length-1?(Math.random()<.75?'#9fb800':'#101012'):'#101012',s:2+Math.random()*2.6})}}
    let cv=$('canvas.vap',slide);if(!cv){cv=document.createElement('canvas');cv.className='vap';cv.width=1920;cv.height=1080;$('.content',slide).appendChild(cv)}
    const g=cv.getContext('2d');G.set(cv,{opacity:1});G.set(h,{opacity:0});
    const st={t:0};
    tl.to(st,{t:2.2,duration:2.2,ease:'none',onUpdate:()=>{g.clearRect(0,0,1920,1080);
      P.forEach(p=>{let k=Math.max(0,Math.min(1,(st.t-p.dl)/1.3));k=1-Math.pow(1-k,3);
        const x=p.sx+(p.tx-p.sx)*k,y=p.sy+(p.ty-p.sy)*k;g.globalAlpha=Math.min(1,k*2+.15);g.fillStyle=p.c;g.fillRect(x,y,p.s,p.s)});
      g.globalAlpha=1}},at);
    tl.to(h,{opacity:1,duration:.5},at+2);
    tl.to(cv,{opacity:0,duration:.6},at+2.1);
    $$('.hl',h).forEach(hl=>tl.fromTo(hl,{'--hl':'0%'},{'--hl':'100%',duration:.6,ease:'power2.inOut'},at+2.3));
  }

  /* ---------- generic layers ---------- */
  function headings(slide,tl,base){
    $$('.h-xxl,.h-xl,.h-l,.h-m',slide).forEach(h=>{
      if(h.closest('.s-fomo')||h.dataset.own) return;
      const at=base+dIndex(h)*.1+(h.closest('.in')&&!h.classList.contains('in')?dIndex(h.closest('.in'))*.1:0);
      h.dataset.mown=1;
      const words=split(h,'words');
      G.set(h,{opacity:1,y:0});
      tl.fromTo(words,{yPercent:118,rotate:4},{yPercent:0,rotate:0,duration:.9,ease:'expo.out',stagger:.055},at);
      $$('.hl',h).forEach(hl=>tl.fromTo(hl,{'--hl':'0%'},{'--hl':'100%',duration:.7,ease:'power2.inOut'},at+.35+words.length*.04));
    });
  }
  function generic(slide,tl,base){
    $$('.in',slide).forEach(el=>{
      if(el.dataset.mown||el.dataset.own) return;
      tl.fromTo(el,{opacity:0,y:44},{opacity:1,y:0,duration:.85},base+dIndex(el)*.11);
    });
    $$('.kicker,.part,.motto,.ct',slide).forEach(k=>{
      if(k.dataset.own) return;
      const host=k.closest('.in');const at=base+(host?dIndex(host)*.11:0)+(k.classList.contains('in')?dIndex(k)*.11:0)+.05;
      scramble(tl,k,at,.8);
    });
    $$('.label',slide).forEach(l=>{
      l.dataset.mown=1;
      tl.fromTo(l,{opacity:0,scale:2.6,rotation:-14},{opacity:1,scale:1,rotation:-1.5,duration:.75,ease:'back.out(2.2)'},base+dIndex(l)*.1);
    });
    $$('.cover-img',slide).forEach(img=>{
      if(img.dataset.own) return;
      tl.fromTo(img,{scale:1.1,filter:'blur(6px)'},{scale:1,filter:'blur(0px)',duration:2.2,ease:'expo.out'},0);
      tl.to(img,{scale:1.035,duration:8,ease:'sine.inOut',yoyo:true,repeat:-1},2.2);
    });
  }

  /* ---------- scenes ---------- */
  const S={};

  S['פתיחה']=(s,tl,ctx)=>{
    const img=$('.cover-img',s);img.dataset.own=1;
    G.set(img,{transformOrigin:'28% 40%'});
    tl.fromTo(img,{scale:1.22,filter:'blur(10px)'},{scale:1,filter:'blur(0px)',duration:2.6,ease:'expo.out'},0);
    tl.to(img,{scale:1.03,x:-10,duration:9,ease:'sine.inOut',yoyo:true,repeat:-1},2.6);
    const model=$('.model',s);model.dataset.own=1;G.set(model,{opacity:1,y:0});
    $$('.model span',s).forEach((sp,i)=>scramble(tl,sp,.5+i*.25,.9));
    tl.fromTo($('.model i',s),{scale:0},{scale:1,duration:.5,ease:'back.out(3)'},.8);
    bubbles(s,ctx,{n:30,xMin:0,xMax:1000});
  };

  S['שוק העבודה']=(s,tl)=>{
    const fill=$('.fill',s),big=$$('.jc .big',s),mk=$('.mk',s);
    // beaker drains from last year's level while the count drops
    tl.fromTo(fill,{height:'88%'},{height:'63%',duration:2,ease:'power2.inOut'},1.2);
    tl.fromTo(mk,{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:.5},.9);
    const o={v:2640};big[0].textContent='2,640';
    tl.to(o,{v:1900,duration:2,ease:'power2.inOut',onUpdate:()=>{big[0].textContent=Math.round(o.v).toLocaleString('en-US')}},1.2);
    $$('.br .trk i',s).forEach((b,i)=>tl.fromTo(b,{width:'0%'},{width:b.style.getPropertyValue('--w'),duration:1.1,ease:'power3.out'},1.4+i*.5));
    tl.fromTo($$('.br em',s),{opacity:0},{opacity:1,duration:.4,stagger:.5},1.9);
    countUp(tl,big[1],1.9,1.2);
    $$('.rk',s).forEach((r,i)=>tl.fromTo(r,{opacity:0,x:-60},{opacity:1,x:0,duration:.6,ease:'expo.out'},1.6+i*.25));
    tl.fromTo($('.rk.off span',s),{'--sx':'0%'},{'--sx':'100%',duration:.45,ease:'power2.inOut'},2.6);
    tl.fromTo($('.rk.hot',s),{scale:1},{keyframes:[{scale:1.06,duration:.15},{scale:1,duration:.5,ease:'elastic.out(1,.4)'}]},2.9);
  };

  S['הכנס השמיני']=(s,tl,ctx)=>{
    const img=$('.cover-img',s);img.dataset.own=1;
    G.set(img,{transformOrigin:'18% 60%'});
    tl.fromTo(img,{scale:1.35,filter:'blur(14px)',opacity:0},{scale:1,filter:'blur(0px)',opacity:1,duration:2,ease:'expo.out'},0);
    tl.to(img,{y:-12,duration:3.2,ease:'sine.inOut',yoyo:true,repeat:-1},2);
    $$('.fact .n',s).forEach((n,i)=>countUp(tl,n,.9+i*.15,1.8));
    // client wall becomes a marquee
    const row=$('.clients .row',s);
    if(!row.dataset.loop){row.dataset.loop=1;row.innerHTML+=row.innerHTML;row.classList.add('loop')}
    tl.fromTo(row,{xPercent:0},{xPercent:-50,duration:34,ease:'none',repeat:-1},0);
  };

  S['מה יהיה היום']=(s,tl)=>{
    $$('.shelf .slot',s).forEach((slot,i)=>{
      slot.dataset.own=1;G.set(slot,{opacity:1,clearProps:'transform'});
      const img=$('img',slot),t=$('.t',slot),at=.45+i*.22;
      G.set(img,{transformOrigin:'50% 100%'});
      tl.fromTo(img,{y:-760,rotation:(i-1)*18},{y:0,rotation:0,duration:1.15,ease:'bounce.out'},at);
      tl.fromTo(img,{scaleY:1,scaleX:1},{keyframes:[{scaleY:.86,scaleX:1.08,duration:.09},{scaleY:1,scaleX:1,duration:.35,ease:'elastic.out(1,.4)'}]},at+.5);
      tl.fromTo(t,{opacity:0,y:40},{opacity:1,y:0,duration:.7},at+.75);
    });
    $$('.count b',s).forEach((b,i)=>countUp(tl,b,.6+i*.1,1.2));
  };

  const section=(s,tl,ctx)=>{
    const fig=$('.fig',s);fig.dataset.own=1;
    tl.fromTo(fig,{y:140,opacity:0,rotation:-3},{y:0,opacity:1,rotation:0,duration:1.4,ease:'expo.out'},.1);
    tl.to(fig,{y:-14,duration:3,ease:'sine.inOut',yoyo:true,repeat:-1},1.5);
    bubbles(s,ctx,{n:24,xMin:0,xMax:900});
  };
  S['מה זה סוכן']=section;
  S['חצי שנה במעבדה']=(s,tl,ctx)=>{
    const v=$('video.lab',s);v.dataset.own=1;
    try{v.currentTime=0;const pr=v.play();if(pr&&pr.catch)pr.catch(()=>{})}catch(e){}
    ctx.rafs.push(()=>{try{v.pause()}catch(e){}});
    G.set(v,{transformOrigin:'25% 50%'});
    tl.fromTo(v,{scale:1.18,filter:'blur(10px)'},{scale:1,filter:'blur(0px)',duration:2.2,ease:'expo.out'},0);
  };

  S['ציר זמן']=(s,tl,ctx)=>{
    const track=$('.track',s);
    let line=$('.tl-line',track);if(!line){line=document.createElement('i');line.className='tl-line';track.prepend(line)}
    let glint=$('.tl-glint',track);if(!glint){glint=document.createElement('i');glint.className='tl-glint';track.prepend(glint)}
    tl.fromTo(line,{scaleX:0},{scaleX:1,duration:1.7,ease:'power2.inOut'},.35);
    $$('.month',s).forEach((m,i)=>{
      m.dataset.own=1;G.set(m,{opacity:1,y:0});
      const at=.45+i*.26;
      tl.fromTo($('.m',m),{opacity:0,y:-16},{opacity:1,y:0,duration:.5},at);
      tl.fromTo($('.dot',m),{scale:0},{scale:1,duration:.55,ease:'back.out(4)'},at+.1);
      $$('.ev',m).forEach((ev,j)=>{
        const a=at+.25+j*.32;
        tl.fromTo($$('.co img',ev),{scale:0,rotation:-40},{scale:1,rotation:0,duration:.6,stagger:.08,ease:'back.out(2.6)'},a);
        tl.fromTo($$('h4,p',ev),{opacity:0,y:24},{opacity:1,y:0,duration:.6,stagger:.07},a+.1);
        tl.fromTo($('.tag',ev),{opacity:0,scale:.4},{opacity:1,scale:1,duration:.45,ease:'back.out(3)'},a+.3);
      });
    });
    tl.fromTo(glint,{x:0,opacity:1},{x:-(track.offsetWidth-70),duration:2.6,ease:'power1.inOut',repeat:-1,repeatDelay:1.2},2.6);
  };

  S['מה השתנה']=(s,tl)=>{
    const then=$('.row.then',s),now=$('.row.now',s);
    [then,now].forEach(r=>{r.dataset.own=1;G.set(r,{opacity:1,y:0})});
    const tw=split($('.h-l',then),'words');$('.h-l',then).dataset.own=1;
    const nw=split($('.h-l',now),'words');$('.h-l',now).dataset.own=1;
    const thenH=$('.h-l',then),strike=$('s',then);
    tl.fromTo($('.yr',then),{opacity:0,x:40},{opacity:1,x:0,duration:.6},.3);
    tl.fromTo(thenH,{color:'#101012'},{color:'#101012',duration:.01},.3);
    tl.fromTo(tw,{yPercent:118},{yPercent:0,duration:.85,ease:'expo.out',stagger:.06},.35);
    tl.fromTo(strike,{'--sx':'0%'},{'--sx':'100%',duration:.5,ease:'power2.inOut'},1.25);
    tl.to(thenH,{color:'#b9bbc2',duration:.5},1.5);
    tl.fromTo($('.yr',now),{opacity:0,x:40},{opacity:1,x:0,duration:.6},1.6);
    tl.fromTo(nw,{yPercent:118},{yPercent:0,duration:.85,ease:'expo.out',stagger:.07},1.65);
    tl.fromTo($('.hl',now),{'--hl':'0%'},{'--hl':'100%',duration:.6,ease:'power2.inOut'},2.15);
    // the two windows
    const chat=$('.ui.chat',s),agent=$('.ui.agent',s);[chat,agent].forEach(e=>e.dataset.own=1);
    tl.fromTo(chat,{opacity:0,y:-80,rotation:-10},{opacity:.55,y:0,rotation:-2,duration:1,ease:'back.out(1.6)'},.3);
    tl.fromTo(agent,{opacity:0,y:120,rotation:4},{opacity:1,y:0,rotation:0,duration:1,ease:'expo.out'},1.4);
    const task=$('.task',s),label=$('.task .mono',s);
    if(!task._txt){task._txt=[...task.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim()}
    const tnode=[...task.childNodes].find(n=>n.nodeType===3);
    const o={n:0};tnode.textContent='';
    tl.to(o,{n:task._txt.length,duration:1.3,ease:'none',onUpdate:()=>{tnode.textContent=task._txt.slice(0,Math.round(o.n))}},1.9);
    $$('.steps li',s).forEach((li,i)=>{
      const b=$('b',li),final=li.classList.contains('go')?'NOW':'DONE',at=3.25+i*.55;
      tl.fromTo(li,{opacity:0,x:30},{opacity:1,x:0,duration:.4},at);
      tl.call(()=>{b.textContent='RUN';b.classList.add('run')},null,at);
      tl.call(()=>{b.textContent=final;b.classList.remove('run')},null,at+.45);
      tl.fromTo(b,{scale:1},{keyframes:[{scale:1.35,duration:.1},{scale:1,duration:.3,ease:'back.out(3)'}]},at+.45);
    });
  };

  S['במספרים']=(s,tl)=>{
    $$('.stat',s).forEach((st,i)=>{
      const at=.5+i*.18,fill=$('.fill',st),big=$('.big',st);
      if(fill){
        const v=getComputedStyle(fill).getPropertyValue('--v').trim()||'0%';
        tl.fromTo(fill,{height:'0%'},{height:v,duration:1.8,ease:'power2.inOut'},at+.25);
        countUp(tl,big,at+.25,1.8);
        const mk=$('.mk',st);if(mk)tl.fromTo(mk,{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:.5},at+1.2);
      }
      const kit=$$('.kit img',st);
      if(kit.length){
        const node=[...big.childNodes].find(n=>n.nodeType===3);
        tl.call(()=>{node.textContent='0'},null,0);
        kit.forEach((k,j)=>{
          tl.fromTo(k,{scale:0,rotation:-90,y:-40},{scale:1,rotation:0,y:0,duration:.5,ease:'back.out(2.5)'},at+.3+j*.22);
          tl.call(()=>{node.textContent=String(j+1)},null,at+.42+j*.22);
          tl.fromTo(big,{scale:1},{keyframes:[{scale:1.12,duration:.08},{scale:1,duration:.2}]},at+.42+j*.22);
        });
      }
    });
  };

  S['אבל']=(s,tl)=>{
    const img=$('.cover-img',s);img.dataset.own=1;
    tl.fromTo(img,{x:420,opacity:0,filter:'blur(16px)'},{x:0,opacity:1,filter:'blur(0px)',duration:1.4,ease:'expo.out'},0);
    tl.to(img,{x:-14,duration:2.4,ease:'sine.inOut',yoyo:true,repeat:-1},1.4);
    $$('.note .n',s).forEach((n,i)=>countUp(tl,n,.9+i*.15,1.4));
    const p=$('.punch',s);p.dataset.own=1;
    tl.fromTo(p,{opacity:0,scale:1.25,rotation:3},{opacity:1,scale:1,rotation:0,duration:.6,ease:'back.out(2)'},2.1);
    tl.to(p,{keyframes:{x:[0,-9,8,-5,4,0]},duration:.45,ease:'none'},2.65);
  };

  S['האנטומיה של סוכן']=(s,tl)=>{
    const terms=$$('.term:not(.res)',s),res=$('.term.res',s),ops=$$('.op',s);
    [...terms,res,...ops].forEach(e=>{e.dataset.own=1});
    terms.forEach((t,i)=>tl.fromTo(t,{opacity:0,y:-260,rotation:(i%2?6:-6)},{opacity:1,y:0,rotation:0,duration:.9,ease:'bounce.out'},.4+i*.18));
    ops.forEach((o,i)=>tl.fromTo(o,{opacity:0,scale:0},{opacity:1,scale:1,duration:.4,ease:'back.out(3)'},.9+i*.15));
    G.set(res,{opacity:0});
    const r=local(res,s),content=$('.content',s);
    $$('.fly',s).forEach(f=>f.remove());
    terms.forEach((t,i)=>{
      const ico=$('.ico',t),a=local(ico,s),clone=ico.cloneNode(true);
      clone.className='ico fly';
      clone.style.cssText=`position:absolute;left:${a.x}px;top:${a.y}px;margin:0;z-index:9;opacity:0`;
      content.appendChild(clone);
      const dx=r.x+r.w/2-(a.x+a.w/2),dy=r.y+r.h/2-(a.y+a.h/2),at=2.2+i*.16;
      tl.set(clone,{opacity:1},at);
      tl.to(clone,{x:dx,duration:.75,ease:'power2.in'},at);
      tl.to(clone,{keyframes:{y:[0,-170,dy]},duration:.75,ease:'none'},at);
      tl.to(clone,{scale:.35,opacity:0,duration:.25,ease:'power1.in'},at+.55);
    });
    tl.fromTo(res,{opacity:0,scale:.3,rotation:-8},{opacity:1,scale:1,rotation:0,duration:.8,ease:'back.out(2.4)'},3.05);
    tl.fromTo($('.btl',s),{y:-500,rotation:-30},{y:0,rotation:6,duration:1,ease:'bounce.out'},3.4);
    tl.fromTo(res,{scale:1},{keyframes:[{scale:1.06,duration:.12},{scale:1,duration:.4,ease:'elastic.out(1,.4)'}]},3.95);
  };

  S['קובץ Skill']=(s,tl,ctx)=>{
    const pre=$('.win pre',s);
    const walker=document.createTreeWalker(pre,NodeFilter.SHOW_TEXT);const nodes=[];
    while(walker.nextNode())nodes.push(walker.currentNode);
    nodes.forEach(n=>{if(n._t==null)n._t=n.textContent;n.textContent=''});
    let cur=$('.cur',pre);if(!cur){cur=document.createElement('span');cur.className='cur'}
    const total=nodes.reduce((a,n)=>a+n._t.length,0),o={c:0};
    tl.to(o,{c:total,duration:4.2,ease:'none',onUpdate:()=>{
      let left=Math.round(o.c),last=null;
      nodes.forEach(n=>{const k=Math.max(0,Math.min(n._t.length,left));n.textContent=n._t.slice(0,k);left-=n._t.length;if(k>0)last=n});
      if(last&&cur.previousSibling!==last)last.parentNode.insertBefore(cur,last.nextSibling);
    }},1.1);
    const lg=$$('.works .lg',s);
    tl.fromTo(lg,{opacity:0,y:30,scale:.6},{opacity:1,y:0,scale:1,duration:.5,stagger:.1,ease:'back.out(2.4)'},2);
  };

  S['סוגי סוכנים']=(s,tl)=>{
    const rail=$('.rail',s);rail.dataset.own=1;G.set(rail,{opacity:1,y:0,transformOrigin:'100% 50%'});
    tl.fromTo(rail,{scaleX:0},{scaleX:1,duration:1.4,ease:'power2.inOut'},.4);
    const crew=$$('.cr img',s);
    crew.forEach((c,i)=>{
      const at=.5+i*.28;
      tl.fromTo(c,{y:-620,rotation:(i%2?14:-14),scaleY:1,scaleX:1},{y:0,rotation:0,duration:.9,ease:'power2.in'},at);
      tl.to(c,{keyframes:[{scaleY:.8,scaleX:1.14,duration:.1},{scaleY:1.06,scaleX:.96,duration:.16},{scaleY:1,scaleX:1,duration:.4,ease:'elastic.out(1,.4)'}]},at+.9);
      tl.to(c,{y:-10,rotation:(i%2?2.5:-2.5),duration:1.1+i*.13,ease:'sine.inOut',yoyo:true,repeat:-1},at+1.6);
    });
    $$('.stop',s).forEach((st,i)=>{
      st.dataset.own=1;G.set(st,{opacity:1,y:0});
      const at=1.3+i*.28;
      tl.fromTo($('.pin',st),{scale:0,rotation:-180},{scale:1,rotation:0,duration:.6,ease:'back.out(3)'},at);
      tl.fromTo($$('h4,p',st),{opacity:0,y:26},{opacity:1,y:0,duration:.55,stagger:.07},at+.15);
      tl.fromTo($$('.tools img',st),{opacity:0,scale:0},{opacity:1,scale:1,duration:.4,stagger:.07,ease:'back.out(3)'},at+.35);
      tl.fromTo($('.you',st),{opacity:0,scale:.5},{opacity:1,scale:1,duration:.45,ease:'back.out(2.6)'},at+.6);
    });
  };

  S['FOMO']=(s,tl)=>{
    const spans=$$('.cloud span',s);
    spans.forEach((sp,i)=>{
      const x=parseFloat(sp.style.left),y=parseFloat(sp.style.top);
      const rot=sp._rot!=null?sp._rot:(sp._rot=parseFloat((sp.style.transform.match(/-?[\d.]+/)||[0])[0]));
      sp.style.transform='';
      tl.fromTo(sp,{x:960-x-60,y:540-y,scale:.1,opacity:0,rotation:rot*8},
        {x:0,y:0,scale:1,opacity:sp.classList.contains('on')?1:(sp._op!=null?sp._op:(sp._op=parseFloat(sp.style.opacity)||.7)),rotation:rot,duration:1.1,ease:'expo.out'},.25+Math.random()*1.1);
      tl.to(sp,{y:'+='+(8+Math.random()*14)*(Math.random()<.5?-1:1),x:'+='+(Math.random()*16-8),duration:2+Math.random()*2.5,ease:'sine.inOut',yoyo:true,repeat:-1},1.6+Math.random());
    });
    const box=$('.box',s);box.dataset.own=1;
    const h=$('.box h2',s);
    if(!$('.n45',h)){h.innerHTML=h.innerHTML.replace('45','<span class="n45">45</span>')}
    countUp(tl,$('.n45',h),.25,1.35);
    tl.fromTo(box,{opacity:0,scale:2.2,rotation:-6},{opacity:1,scale:1,rotation:0,duration:.55,ease:'power4.in'},1.4);
    tl.to(box,{keyframes:{x:[0,-14,12,-8,6,0],y:[0,6,-5,3,0,0]},duration:.4,ease:'none'},1.95);
    tl.fromTo(spans,{scale:1},{keyframes:[{scale:1.12,duration:.12},{scale:1,duration:.4}],stagger:{each:.004,from:'center'}},1.95);
  };

  S['Go deep']=(s,tl)=>{
    const img=$('.cover-img',s);img.dataset.own=1;
    G.set(img,{transformOrigin:'21% 31%'});
    tl.fromTo(img,{scale:3.2,filter:'blur(18px)'},{scale:1,filter:'blur(0px)',duration:2.2,ease:'expo.inOut'},0);
    tl.to(img,{scale:1.03,duration:8,ease:'sine.inOut',yoyo:true,repeat:-1},2.2);
    const m=$('.motto',s);m.dataset.own=1;
    if(m._orig==null)m._orig=m.textContent;
    const o={n:0};m.textContent='';G.set(m,{opacity:1,y:0});
    tl.fromTo(m,{scaleX:0},{scaleX:1,duration:.4,ease:'power2.out',transformOrigin:'100% 50%'},1.5);
    tl.to(o,{n:m._orig.length,duration:.9,ease:'none',onUpdate:()=>{m.textContent=m._orig.slice(0,Math.round(o.n))}},1.75);
    $$('.step',s).forEach((st,i)=>{st.dataset.own=1;G.set(st,{opacity:1,y:0});
      const at=2+i*.3;
      tl.fromTo(st,{opacity:0,x:60},{opacity:1,x:0,duration:.7},at);
      scramble(tl,$('.k',st),at,.6);
    });
  };

  const agenda=(s,tl)=>{
    $$('.ag',s).forEach((row,i)=>{
      row.dataset.own=1;G.set(row,{opacity:1,y:0});
      const at=.35+i*.12,t=$('.t',row),img=$('img',row);
      tl.fromTo(row,{opacity:0,x:110},{opacity:1,x:0,duration:.75,ease:'expo.out'},at);
      if(img) tl.fromTo(img,{rotationY:90},{rotationY:0,duration:.7,ease:'back.out(2)'},at+.15);
      // split-flap clock
      if(t._orig==null)t._orig=t.textContent;
      const txt=t._orig,o={p:0};
      tl.to(o,{p:1,duration:.75,ease:'none',onUpdate:()=>{let r='';
        for(let k=0;k<txt.length;k++){const c=txt[k];r+=(c===':'||o.p>(k+1)/txt.length)?c:String((Math.random()*10)|0)}
        t.textContent=r},onComplete:()=>{t.textContent=txt}},at);
      if(row.classList.contains('me')) tl.fromTo(row,{'--rw':'0%'},{'--rw':'100%',duration:.7,ease:'power2.inOut'},at+.4);
    });
  };
  S['התוכנית · בוקר']=agenda; S['התוכנית · צהריים']=agenda;

  S['החזון']=(s,tl)=>{
    const h=$('.h-xl',s),hl=$('.hl',h);
    h.dataset.own=1;G.set(h,{opacity:1,y:0});
    const chars=split(hl,'chars'),words=split(h,'words').filter(w=>!w.closest('.hl'));
    tl.fromTo(words,{yPercent:118},{yPercent:0,duration:.9,ease:'expo.out',stagger:.06},.35);
    tl.fromTo(chars,{y:-560,rotation:()=>Math.random()*60-30,opacity:0},{y:0,rotation:0,opacity:1,duration:1,ease:'bounce.out',stagger:.07},.75);
    tl.fromTo(hl,{'--hl':'0%'},{'--hl':'100%',duration:.6,ease:'power2.inOut'},1.9);
    const old=$('.flow .r.old',s),nw=$('.flow .r.new',s);[old,nw].forEach(e=>{e.dataset.own=1});
    tl.fromTo(old,{opacity:0,x:50},{opacity:1,x:0,duration:.6},1.9);
    tl.fromTo($$('b',old),{'--sx':'0%'},{'--sx':'100%',duration:.35,stagger:.18,ease:'power2.inOut'},2.4);
    tl.fromTo(nw,{opacity:0,'--rw':'0%'},{opacity:1,'--rw':'100%',duration:.7,ease:'power2.inOut'},2.9);
    tl.fromTo($$('b,i',nw),{opacity:0,x:40},{opacity:1,x:0,duration:.4,stagger:.1},3.1);
  };

  S['מה נשאר אצלנו']=(s,tl)=>{
    $$('.keep',s).forEach((k,i)=>{k.dataset.own=1;G.set(k,{opacity:1,y:0});
      const at=1+i*.35;
      tl.fromTo(k,{opacity:0,x:80},{opacity:1,x:0,duration:.7,ease:'expo.out'},at);
      scramble(tl,$('.w',k),at,.6);
    });
  };

  S['ועכשיו']=(s,tl,ctx)=>{
    const img=$('.cover-img',s);img.dataset.own=1;
    G.set(img,{transformOrigin:'30% 50%'});
    tl.fromTo(img,{scale:1.25,filter:'blur(10px)',x:-80},{scale:1,filter:'blur(0px)',x:-80,duration:2.4,ease:'expo.out'},0);
    tl.to(img,{scale:1.03,duration:8,ease:'sine.inOut',yoyo:true,repeat:-1},2.4);
    const h=$('.h-xl',s);h.dataset.own=1;
    vapor(s,h,tl,.4,ctx);
    const go=$('.go',s);
    tl.fromTo(go,{scaleX:0},{scaleX:1,duration:.5,ease:'power2.out',transformOrigin:'0% 50%'},1.6);
    tl.to(go,{x:-10,duration:.5,ease:'sine.inOut',yoyo:true,repeat:-1},2.3);
    bubbles(s,ctx,{n:22,xMin:0,xMax:1000});
  };

  /* ---------- runtime ---------- */
  let ctx=null,trans=null;
  const wipe=document.createElement('div');wipe.className='wipe';stage.appendChild(wipe);

  function kill(){
    if(!ctx) return;
    ctx.tl.kill();ctx.rafs.forEach(f=>f());
    const s=ctx.slide;
    G.killTweensOf($$('*',s));
    ctx=null;
  }
  function enter(slide){
    kill();
    const tl=G.timeline();ctx={tl,rafs:[],slide};
    $$('[data-own],[data-mown]',slide).forEach(e=>{delete e.dataset.own;delete e.dataset.mown});
    const fn=S[slide.dataset.title];
    if(fn) fn(slide,tl,ctx);
    headings(slide,tl,.3);
    generic(slide,tl,.3);
  }

  window.addEventListener('deck:go',e=>{
    const {from,to,el,prevEl}=e.detail;
    if(trans){trans.progress(1);trans=null}
    slides.forEach(s=>{if(s!==el&&s!==prevEl)s.classList.remove('leaving')});
    enter(el);
    if(from===to||!prevEl){return}
    const dir=to>from?1:-1;
    prevEl.classList.add('leaving');
    trans=G.timeline({onComplete:()=>{prevEl.classList.remove('leaving');G.set([el,prevEl],{clearProps:'clipPath,x,scale'});G.set(wipe,{opacity:0});trans=null}});
    trans.fromTo(el,{clipPath:dir>0?'inset(0% 0% 0% 100%)':'inset(0% 100% 0% 0%)'},{clipPath:'inset(0% 0% 0% 0%)',duration:.8,ease:'expo.inOut'},0);
    trans.fromTo(prevEl,{x:0,scale:1},{x:dir*-180,scale:.96,duration:.8,ease:'expo.inOut'},0);
    trans.fromTo(wipe,{x:dir>0?1920:-60,opacity:1},{x:dir>0?-60:1920,duration:.8,ease:'expo.inOut'},0);
  });
  const first=document.querySelector('.slide.active');if(first)enter(first);
  window.__deckMotion={enter};
})();
