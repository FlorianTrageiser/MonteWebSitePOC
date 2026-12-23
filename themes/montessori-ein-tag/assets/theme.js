{const b=document.querySelector('.burger'),n=document.getElementById('nav');document.documentElement.classList.add('js');
if(b)b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
document.querySelectorAll('.wp-block-navigation a').forEach(x=>{if(x.pathname===location.pathname)x.setAttribute('aria-current','page')})}
{const s=document.querySelector('.sky');if(s){const sun=s.querySelector('i'),l=[...s.querySelectorAll('a')],t=l.map(x=>document.querySelector(x.hash));
const f=()=>{const y=scrollY+innerHeight*.5;let k=0;t.forEach((x,i)=>{const a=x.getBoundingClientRect().top+scrollY;if(y>=a)k=i+Math.min(1,(y-a)/x.offsetHeight)});
const p=Math.min(1,k/5);sun.style.left=`calc(28px + ${p}*(100% - 56px))`;sun.style.top=(1-4*p*(1-p))*24+2+'px';l.forEach((x,i)=>i===Math.floor(Math.min(k,4.9))&&y>=t[0].offsetTop?x.setAttribute('aria-current','true'):x.removeAttribute('aria-current'));s.classList.toggle('night',k>=4)};
addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f()}}
