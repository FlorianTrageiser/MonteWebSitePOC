{const b=document.querySelector('.burger'),n=document.getElementById('nav');document.documentElement.classList.add('js');
if(b)b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
document.querySelectorAll('.wp-block-navigation a').forEach(x=>{if(x.pathname===location.pathname)x.setAttribute('aria-current','page')})}
{const r=document.querySelector('.room');if(r){const it=[...r.querySelectorAll('.it')],m=[...r.querySelectorAll('.mat')];r.classList.add('on');r.querySelector('.rug').setAttribute('aria-live','polite');
const pick=(id,go)=>{it.forEach(x=>x.hash==='#'+id?x.setAttribute('aria-current','true'):x.removeAttribute('aria-current'));m.forEach(x=>x.hidden=x.id!==id);
if(go&&matchMedia('(max-width:900px)').matches)r.querySelector('.rug').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})};
it.forEach(x=>x.onclick=v=>{v.preventDefault();history.replaceState(null,'',x.hash);pick(x.hash.slice(1),true)});
const h=location.hash.slice(1);pick(m.some(x=>x.id===h)?h:'m-kinderhaus')}}
