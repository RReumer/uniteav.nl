(function(){
var c=document.getElementById('collage'),m=document.querySelector('.dj-meer button');
if(m&&c){m.addEventListener('click',function(){var o=c.classList.toggle('open');m.setAttribute('aria-expanded',o);m.textContent=o?'Toon minder foto\'s':m.dataset.t;if(!o)c.scrollIntoView({block:'start'});});m.dataset.t=m.textContent;}
var d=document.querySelector('.dj-lb');if(!d||!d.showModal)return;
var i=d.querySelector('img'),p=d.querySelector('figcaption'),t=[].slice.call(document.querySelectorAll('.dj-tegel[data-full]')),k=0;
function toon(n){k=(n+t.length)%t.length;var b=t[k];i.src=b.dataset.full;i.alt=b.querySelector('img').alt;p.textContent=b.dataset.cap+'  ·  '+(k+1)+' / '+t.length;}
t.forEach(function(b,n){b.addEventListener('click',function(){toon(n);d.showModal();});});
d.querySelector('.prev').addEventListener('click',function(){toon(k-1);});
d.querySelector('.next').addEventListener('click',function(){toon(k+1);});
d.querySelector('.dj-lb-x').addEventListener('click',function(){d.close();});
d.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')toon(k-1);if(e.key==='ArrowRight')toon(k+1);});
var x0=null;d.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
d.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)toon(k+(dx<0?1:-1));x0=null;});
d.addEventListener('click',function(e){if(e.target===d)d.close();});
})();
