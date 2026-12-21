// Motion from the original site, made reusable: serving ball in the hero, numbers that count up, sections that rise in.
{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const ballSrc=(document.querySelector('.brand img')||{}).src;

// 1. Serving ball: falls into the hero, bounces twice, rolls to a stop, fades out.
const hero=document.querySelector('.hero');
if(hero&&ballSrc&&!reduce&&hero.animate){
  const outer=document.createElement('div'),inner=document.createElement('div'),ball=document.createElement('img');
  ball.src=ballSrc;ball.alt='';outer.setAttribute('aria-hidden','true');
  outer.style.cssText='position:absolute;left:0;top:0;z-index:5;pointer-events:none';
  const size=hero.clientWidth<640?26:36;ball.style.cssText=`width:${size}px;height:${size}px;display:block;filter:drop-shadow(0 8px 6px rgba(0,0,0,.25))`;
  inner.append(ball);outer.append(inner);
  if(getComputedStyle(hero).position==='static')hero.style.position='relative';
  hero.append(outer);
  const w=hero.clientWidth,h=hero.clientHeight,strip=hero.querySelector('[data-ground]')||hero.querySelector('.strip-wrap,.hero-stats');
  const ground=(strip?strip.getBoundingClientRect().top-hero.getBoundingClientRect().top:h-60)-size-10;
  const x=f=>`translateX(${(w*f-size/2).toFixed(1)}px)`,y=v=>`translateY(${v.toFixed(1)}px)`,d=2300;
  outer.animate([{transform:`translateX(${-size*2}px)`},{transform:x(.32),offset:.42},{transform:x(.43),offset:.8},{transform:x(.48)}],{duration:d,fill:'forwards'});
  inner.animate([{transform:y(h*.04),easing:'cubic-bezier(.55,0,1,.45)'},{transform:y(ground),offset:.42,easing:'cubic-bezier(0,.55,.45,1)'},{transform:y(ground-h*.18),offset:.61,easing:'cubic-bezier(.55,0,1,.45)'},{transform:y(ground),offset:.8,easing:'cubic-bezier(0,.55,.45,1)'},{transform:y(ground-h*.05),offset:.89,easing:'cubic-bezier(.55,0,1,.45)'},{transform:y(ground),offset:.97},{transform:y(ground)}],{duration:d,fill:'forwards'});
  ball.animate([{transform:'rotate(0)'},{transform:'rotate(820deg)'}],{duration:d+300,fill:'forwards',easing:'cubic-bezier(.2,.6,.3,1)'});
  outer.animate([{opacity:1},{opacity:0}],{duration:600,delay:d+200,fill:'forwards'}).onfinish=()=>outer.remove();
}

// 2. Count-up numbers: any stat number counts from 0 the first time it scrolls into view.
const nums=$$('.num b,.kpi b,.hero-stats dd,.sticker b,.raised b,.fact dd,.giant');
if(!reduce&&'IntersectionObserver'in window){
  const io=new IntersectionObserver(es=>es.forEach(e=>{
    if(!e.isIntersecting)return;io.unobserve(e.target);
    const el=e.target,node=[...el.childNodes].find(n=>n.nodeType===3&&/\d/.test(n.textContent));if(!node)return;
    const m=node.textContent.match(/^(\D*)([\d,]+)(.*)$/s);if(!m)return;
    const to=+m[2].replace(/,/g,''),t0=performance.now(),dur=1500;
    const tick=t=>{const p=Math.min(1,(t-t0)/dur),v=p===1?to:to*(1-Math.pow(2,-10*p));node.textContent=m[1]+Math.round(v).toLocaleString('en-US')+m[3];if(p<1)requestAnimationFrame(tick)};
    node.textContent=m[1]+'0'+m[3];requestAnimationFrame(tick);
  }),{threshold:.5});
  nums.forEach(n=>io.observe(n));
}

// 3. Rise-in: blocks fade up as they reach the screen, staggered within a row.
if(!reduce&&'IntersectionObserver'in window){
  const items=$$('main .sec-head,main .num,main .kpi,main .step,main .role,main .places li,main .fcard,main .faq details,main .imp-head,main .pstep h3,main .problem-row,main .ph:not(.strip .ph),main .contact,main .fact,main .doc-col,main .mini-steps li');
  const st=document.createElement('style');st.textContent='.fx-in{opacity:0;transform:translateY(18px);transition:opacity .7s cubic-bezier(.22,.8,.2,1),transform .7s cubic-bezier(.22,.8,.2,1)}.fx-in.fx-on{opacity:1;transform:none}';document.head.append(st);
  items.forEach(el=>{const sib=[...el.parentNode.children].indexOf(el);el.style.transitionDelay=Math.min(sib,5)*60+'ms';el.classList.add('fx-in')});
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('fx-on');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
  items.forEach(el=>io.observe(el));
}

// 4. FAQ: opening one question closes the others.
$$('.faq details').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)$$('.faq details').forEach(o=>{if(o!==d)o.open=false})}));

// 5. Header gains a shadow once you scroll.
const band=document.querySelector('.hdr-band');
if(band){const on=()=>{band.style.boxShadow=scrollY>8?'0 6px 20px -12px rgba(15,26,20,.35)':'';band.classList.toggle('scrolled',scrollY>8)};addEventListener('scroll',on,{passive:true});on()}
}
/* mobile menu */
(()=>{const b=document.querySelector('.menu'),band=document.querySelector('.hdr-band');if(!b||!band)return;
b.addEventListener('click',()=>{const o=band.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu')});
band.querySelectorAll('.nav a').forEach(a=>a.addEventListener('click',()=>{band.classList.remove('open');b.setAttribute('aria-expanded','false')}));
addEventListener('keydown',e=>{if(e.key==='Escape'&&band.classList.contains('open')){band.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})})();
