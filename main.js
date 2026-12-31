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
if(f){f.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(f);
const body=`Name: ${d.get('name')}\nOrganization: ${d.get('org')}\nEmail: ${d.get('email')}\nArea of interest: ${d.get('area')}\n\n${d.get('msg')}`;
location.href='mailto:admin@kelanthenergyconsulting.com?subject='+encodeURIComponent('Enquiry: '+d.get('area'))+'&body='+encodeURIComponent(body)})}
if(location.search.includes('static')){const s=document.createElement('style');s.textContent='.rv{opacity:1!important;transform:none!important;transition:none!important}.hero>img{animation:none!important;transform:none!important}.hero{min-height:860px!important}.ph2{min-height:480px!important}.cta{min-height:480px!important}@media(min-width:981px){.ind{height:560px!important}}';document.head.appendChild(s)}
