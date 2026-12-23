{const b=document.querySelector('.burger'),n=document.getElementById('nav');document.documentElement.classList.add('js');
if(b)b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
document.querySelectorAll('.wp-block-navigation a').forEach(x=>{if(x.pathname===location.pathname)x.setAttribute('aria-current','page')})}

