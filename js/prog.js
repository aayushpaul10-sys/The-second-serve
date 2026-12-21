// Scroll progression for How it works: swaps the sticky photo and fills the rail as each step reaches mid-screen.
{
const steps=[...document.querySelectorAll('.pstep')],imgs=[...document.querySelectorAll('[data-step-img]')],fill=document.querySelector('[data-fill]');
const set=i=>{steps.forEach((s,k)=>s.classList.toggle('is-active',k===i));imgs.forEach((m,k)=>m.classList.toggle('is-active',k===i));if(fill)fill.style.transform=`scaleY(${(i+1)/steps.length})`};
if(steps.length&&'IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)set(steps.indexOf(e.target))}),{rootMargin:'-45% 0px -45% 0px'});steps.forEach(s=>io.observe(s));set(0)}
}
