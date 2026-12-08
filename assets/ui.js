/* SaralPDF shared page UI: tools menu, tool search (home), feedback dialog. */
(function(){
"use strict";
const $=s=>document.querySelector(s);
const t=(s,v)=>window.SaralI18n?window.SaralI18n.t(s,v):s;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

/* tools menu */
const btn=$("#menu-btn"),menu=$("#tools");
if(btn&&menu){
  const open=v=>{menu.hidden=!v;btn.setAttribute("aria-expanded",String(v));};
  btn.addEventListener("click",e=>{e.stopPropagation();open(menu.hidden);});
  document.addEventListener("click",e=>{if(!menu.hidden&&!menu.contains(e.target)&&e.target!==btn)open(false);});
  document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!menu.hidden){open(false);btn.focus();}});
  menu.addEventListener("click",e=>{if(e.target.closest("a.tool"))setTimeout(()=>open(false),0);});
}

/* search on the home page */
const q=$("#tool-search");
if(q){
  const norm=s=>s.toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g,"");
  const items=[...document.querySelectorAll(".directory a.tool")];
  const filter=()=>{
    const words=norm(q.value).split(/\s+/).filter(Boolean);let shown=0;
    items.forEach(a=>{
      const hay=norm(a.textContent+" "+(a.dataset.k||""));
      const ok=words.every(w=>hay.includes(w));a.parentElement.hidden=!ok;if(ok)shown++;
    });
    document.querySelectorAll(".dgroup").forEach(g=>g.hidden=![...g.querySelectorAll("li")].some(li=>!li.hidden));
    $("#no-match").hidden=shown>0;
  };
  /* matches appear right under the box, so you see them without scrolling */
  const pop=document.createElement("div");pop.className="search-pop";pop.id="search-pop";pop.setAttribute("role","listbox");pop.hidden=true;
  document.body.appendChild(pop); // at page level, so the cards below the banner can't cover it
  const box=q.closest(".search");
  const place=()=>{if(pop.hidden)return;const r=box.getBoundingClientRect();pop.style.left=(r.left+scrollX)+"px";pop.style.top=(r.bottom+scrollY+8)+"px";pop.style.width=r.width+"px";};
  addEventListener("resize",place);
  /* the page can move under the box (fonts, banners, images loading): keep the list attached */
  if("ResizeObserver" in window)new ResizeObserver(place).observe(document.body);
  q.setAttribute("role","combobox");q.setAttribute("aria-controls","search-pop");q.setAttribute("aria-autocomplete","list");q.setAttribute("aria-expanded","false");
  let active=-1;
  const hide=()=>{pop.hidden=true;active=-1;q.setAttribute("aria-expanded","false");q.removeAttribute("aria-activedescendant");};
  const matches=()=>items.filter(a=>!a.parentElement.hidden);
  const show=()=>{
    if(!q.value.trim()){hide();return;}
    const m=matches().slice(0,6);active=-1;q.removeAttribute("aria-activedescendant");
    pop.innerHTML=m.length?m.map((a,i)=>'<a class="sp-item" role="option" id="sp-'+i+'" href="'+a.getAttribute("href")+'" data-tool="'+(a.dataset.tool||"")+'">'+
      a.querySelector(".t-ico").outerHTML+'<span><span class="sp-name">'+esc(a.querySelector(".t-name").textContent)+'</span><span class="sp-desc">'+esc(a.querySelector(".t-desc").textContent)+'</span></span></a>').join("")
      :'<p class="sp-none">'+esc(t("No tool matches. Try “photo”, “PDF” or a size like “50 KB”."))+'</p>';
    pop.hidden=false;q.setAttribute("aria-expanded","true");place();
  };
  const mark=i=>{const opts=[...pop.querySelectorAll(".sp-item")];if(!opts.length)return;active=(i+opts.length)%opts.length;
    opts.forEach((o,k)=>o.classList.toggle("on",k===active));q.setAttribute("aria-activedescendant","sp-"+active);};
  q.addEventListener("input",()=>{filter();show();});
  q.addEventListener("focus",show);
  q.addEventListener("keydown",e=>{
    if(e.key==="ArrowDown"){e.preventDefault();mark(active+1);}
    else if(e.key==="ArrowUp"){e.preventDefault();mark(active-1);}
    else if(e.key==="Escape"){hide();}
    else if(e.key==="Enter"&&!pop.hidden){const o=pop.querySelectorAll(".sp-item")[Math.max(active,0)];if(o){e.preventDefault();location.href=o.href;}}
  });
  document.addEventListener("click",e=>{if(!e.target.closest(".search")&&!e.target.closest(".search-pop"))hide();});
  /* tabbing away closes the list too (but moving into the list keeps it open) */
  pop.addEventListener("mousedown",e=>e.preventDefault()); // pressing an item keeps focus in the box, so the click still lands
  [box,pop].forEach(el=>el.addEventListener("focusout",e=>{const to=e.relatedTarget;if(!to||!(box.contains(to)||pop.contains(to)))hide();}));
  /* the list follows the language switch */
  if(window.SaralI18n)window.SaralI18n.onChange(()=>{if(!pop.hidden)show();});
  const go=$(".search-go");
  if(go)go.addEventListener("click",e=>{const first=matches()[0];if(q.value.trim()&&first){e.preventDefault();location.href=first.href;}});
  document.querySelectorAll("[data-q]").forEach(b=>b.addEventListener("click",()=>{q.value=b.dataset.q;filter();q.focus();}));
}

/* installable app: offline after the first visit, and an Install button where the browser offers it */
if("serviceWorker" in navigator&&(location.protocol==="https:"||location.hostname==="localhost"))addEventListener("load",()=>navigator.serviceWorker.register("/sw.js").catch(()=>{}));
let installEvt=null;const ib=$("#install-btn");
addEventListener("beforeinstallprompt",e=>{e.preventDefault();installEvt=e;if(ib)ib.hidden=false;});
if(ib)ib.addEventListener("click",async()=>{if(!installEvt)return;installEvt.prompt();try{await installEvt.userChoice;}catch(_){}installEvt=null;ib.hidden=true;});
addEventListener("appinstalled",()=>{if(ib)ib.hidden=true;});

/* feedback dialog */
const modal=$("#fb-modal");
if(modal){
  const MAIL=["anandd201r","gmail.com"].join("@");const sub=encodeURIComponent("SaralPDF feedback");
  $("#fb-email").textContent=MAIL;
  $("#fb-gmail").href="https://mail.google.com/mail/?view=cm&fs=1&to="+MAIL+"&su="+sub;
  $("#fb-mailto").href="mailto:"+MAIL+"?subject="+sub;
  let last=null;
  const openFb=()=>{last=document.activeElement;modal.hidden=false;$("#fb-copy").focus();};
  const closeFb=()=>{modal.hidden=true;if(last&&last.focus)last.focus();};
  document.addEventListener("click",e=>{if(e.target.closest("[data-feedback]")){e.preventDefault();openFb();}});
  $("#fb-close").addEventListener("click",closeFb);
  modal.addEventListener("click",e=>{if(e.target===modal)closeFb();});
  document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!modal.hidden)closeFb();});
  $("#fb-copy").addEventListener("click",async()=>{
    const toast=m=>{const el=$("#toast");if(!el)return;el.textContent=m;el.hidden=false;clearTimeout(el._t);el._t=setTimeout(()=>el.hidden=true,3000);};
    try{await navigator.clipboard.writeText(MAIL);toast(t("Email address copied"));}
    catch(_){const r=document.createRange();r.selectNodeContents($("#fb-email"));const s=getSelection();s.removeAllRanges();s.addRange(r);toast(t("Press Ctrl + C to copy"));}
  });
}
})();
