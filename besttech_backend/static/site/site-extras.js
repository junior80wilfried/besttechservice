(function(){
document.querySelectorAll(".sub-toggle").forEach(function(b){b.addEventListener("click",function(){var li=b.closest(".has-sub"),o=li.classList.toggle("is-open");b.setAttribute("aria-expanded",o)})});
var nav=document.querySelector(".nav-links"),navToggle=document.querySelector(".nav-toggle");
function closeMenu(){
 if(!nav||!navToggle)return;
 nav.classList.remove("is-open");
 navToggle.setAttribute("aria-expanded","false");
 navToggle.setAttribute("aria-label","Ouvrir le menu");
 document.querySelectorAll(".has-sub.is-open").forEach(function(li){li.classList.remove("is-open")});
}
document.addEventListener("keydown",function(event){
 if(event.key==="Escape")closeMenu();
});
var skip=document.createElement("a");
skip.href="#contenu";
skip.className="skip-link";
skip.textContent="Aller au contenu";
document.body.insertBefore(skip,document.body.firstChild);
if(!document.getElementById("contenu")){
 var main=document.querySelector("main");
 if(main&&!main.id)main.id="contenu";
}
var topButton=document.createElement("button");
topButton.type="button";
topButton.className="back-to-top";
topButton.setAttribute("aria-label","Retour en haut de page");
topButton.textContent="↑";
document.body.appendChild(topButton);
topButton.addEventListener("click",function(){window.scrollTo({top:0,behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})});
window.addEventListener("scroll",function(){topButton.classList.toggle("is-visible",window.scrollY>500)}, {passive:true});
var detailMenus=document.querySelectorAll(".detail-menu");
detailMenus.forEach(function(menu){
 var links=[].slice.call(menu.querySelectorAll('a[href^="#"]'));
 var sections=links.map(function(link){return document.querySelector(link.getAttribute("href"))}).filter(Boolean);
 if(!("IntersectionObserver" in window)||!sections.length)return;
 var observer=new IntersectionObserver(function(entries){
  entries.forEach(function(entry){
   if(!entry.isIntersecting)return;
   links.forEach(function(link){
    link.classList.toggle("is-active",link.getAttribute("href")==="#"+entry.target.id);
   });
  });
 },{rootMargin:"-25% 0px -65% 0px",threshold:0});
 sections.forEach(function(section){observer.observe(section)});
});
var KEY="besttech_cookies",box;
function get(){try{return JSON.parse(localStorage.getItem(KEY))}catch(e){return null}}
function save(v){try{localStorage.setItem(KEY,JSON.stringify(v))}catch(e){}}
function close(){if(box){box.remove();box=null}}
function open(){
 close();box=document.createElement("div");box.className="cookie-banner";box.setAttribute("role","dialog");box.setAttribute("aria-label","Gestion des cookies");
 var c=get()||{analytics:false,marketing:false,perso:false};
 box.innerHTML='<h2>Nous utilisons des cookies</h2><p>Ils servent au bon fonctionnement du site et, avec votre accord, à mesurer l’audience et personnaliser le contenu.</p><div class="cookie-opts"><label><input type="checkbox" checked disabled> Nécessaires</label><label><input type="checkbox" id="ck-a"'+(c.analytics?' checked':'')+'> Analytiques</label><label><input type="checkbox" id="ck-m"'+(c.marketing?' checked':'')+'> Marketing</label><label><input type="checkbox" id="ck-p"'+(c.perso?' checked':'')+'> Personnalisation</label></div><div class="cookie-actions"><button type="button" class="button" data-a="all">Tout accepter</button><button type="button" class="button button--outline" data-a="none">Tout refuser</button><button type="button" class="button button--outline" data-a="custom">Personnaliser</button></div>';
 document.body.appendChild(box);
 box.addEventListener("click",function(e){var a=e.target.getAttribute&&e.target.getAttribute("data-a");if(!a)return;
  if(a==="all"){save({analytics:true,marketing:true,perso:true});close()}
  else if(a==="none"){save({analytics:false,marketing:false,perso:false});close()}
  else if(!box.classList.contains("is-detail")){box.classList.add("is-detail");e.target.textContent="Enregistrer mes choix"}
  else{save({analytics:box.querySelector("#ck-a").checked,marketing:box.querySelector("#ck-m").checked,perso:box.querySelector("#ck-p").checked});close()}});
}
if(!get())open();
var legal=document.querySelector(".footer-legal");
if(legal){var b=document.createElement("button");b.type="button";b.className="cookie-link";b.textContent="Gérer les cookies";b.addEventListener("click",open);legal.appendChild(b)}
})();
