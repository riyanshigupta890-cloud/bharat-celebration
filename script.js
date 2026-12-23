(function(){
var m=document.querySelector('.menu'),n=document.querySelector('nav');
if(m){m.addEventListener('click',function(){var o=n.classList.toggle('open');m.setAttribute('aria-expanded',o)})}
var d=document.getElementById('lb');
if(d){
document.querySelectorAll('.gal figure').forEach(function(f){
var i=f.querySelector('img');
i.addEventListener('error',function(){f.classList.add('empty')});
f.addEventListener('click',function(){
if(f.classList.contains('empty'))return;
var b=d.querySelector('img');b.src=i.currentSrc||i.src;b.alt=i.alt;d.showModal()})});
d.addEventListener('click',function(e){if(e.target===d||e.target.tagName==='BUTTON')d.close()})
}
})();
(function(){
var sel='.page-head h1,.page-head p,main section:not(.hero) h2,main section:not(.hero) .orn,.box,.framed,.gal figure,article.post,.center>p,.split>div>p,main section:not(.hero) .btn';
var els=[].slice.call(document.querySelectorAll(sel)).filter(function(e){return !e.closest('.hero')});
els.forEach(function(e){
if(e.parentElement.closest('.rv'))return;
var p=e.parentElement;p._n=(p._n||0)+1;
e.style.setProperty('--d',((p._n-1)%4)*0.12+'s');
e.classList.add('rv')});
var t=document.querySelectorAll('.rv');
if(!('IntersectionObserver' in window)){t.forEach(function(e){e.classList.add('in')});return}
var io=new IntersectionObserver(function(r){r.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.15,rootMargin:'0px 0px -6% 0px'});
t.forEach(function(e){io.observe(e)});
})();