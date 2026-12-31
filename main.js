const nav=document.querySelector('.nav'),b=document.querySelector('.burger'),n=document.querySelector('.nav nav');
const sc=()=>nav.classList.toggle('solid',scrollY>40);sc();addEventListener('scroll',sc,{passive:true});
b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.classList.toggle('on',o);nav.classList.toggle('menu',o);b.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const rows=[...document.querySelectorAll('.row')],imgs=[...document.querySelectorAll('.sticky img')];
const act=i=>{rows.forEach((r,k)=>r.classList.toggle('on',k===i));imgs.forEach((m,k)=>m.classList.toggle('on',k===i))};
rows.forEach((r,i)=>{r.addEventListener('mouseenter',()=>act(i));r.addEventListener('focusin',()=>act(i))});if(rows.length)act(0);
document.querySelectorAll('.ind a').forEach(a=>a.addEventListener('click',e=>{if(matchMedia('(hover:none)').matches&&!a.classList.contains('on')){e.preventDefault();document.querySelectorAll('.ind a').forEach(x=>x.classList.remove('on'));a.classList.add('on')}}));
const f=document.getElementById('enq');
if(f){const t0=Date.now(),btn=f.querySelector('button[type=submit]'),note=f.querySelector('.fmsg');
f.addEventListener('submit',async e=>{e.preventDefault();
if(f.querySelector('[name=_honey]').value||Date.now()-t0<3000){note.textContent='Thank you. We will reply by email.';return}
const d=new FormData(f);d.set('_subject','Website enquiry: '+d.get('area'));d.set('_template','table');d.set('_captcha','false');
btn.disabled=true;btn.textContent='Sending...';note.textContent='';
try{const r=await fetch('https://formsubmit.co/ajax/admin@kelanthenergyconsulting.com',{method:'POST',headers:{Accept:'application/json'},body:d});const j=await r.json();
if(r.ok&&String(j.success)==='true'){f.reset();note.textContent='Thank you. Your enquiry was sent and we will reply by email.';btn.textContent='Sent'}else throw 0}
catch(_){note.textContent='Sorry, that did not send. Please email admin@kelanthenergyconsulting.com directly.';btn.disabled=false;btn.textContent='Send enquiry'}})}
if(location.search.includes('static')){const s=document.createElement('style');s.textContent='.rv{opacity:1!important;transform:none!important;transition:none!important}.hero>img{animation:none!important;transform:none!important}.hero{min-height:860px!important}.ph2{min-height:480px!important}.cta{min-height:480px!important}@media(min-width:981px){.ind{height:560px!important}}';document.head.appendChild(s)}
