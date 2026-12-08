/* SaralPDF language switch: English ⇄ Hindi. English text is the key; hi.js holds the Hindi.
   hi.js loads only for people who use Hindi: before the page's other scripts when Hindi is already chosen
   (so the page never flashes English), or on demand when someone taps the Hindi button. */
(function(){
"use strict";
const HI_SRC=((document.currentScript&&document.currentScript.src)||"/assets/i18n-core.js").replace("i18n-core.js","hi.js");
const dict=()=>window.SARAL_HI||{};
let hiP=null;
function loadHi(){
  if(window.SARAL_HI)return Promise.resolve();
  if(!hiP)hiP=new Promise((res,rej)=>{const el=document.createElement("script");el.src=HI_SRC;el.onload=res;el.onerror=()=>{hiP=null;rej(new Error("hi"));};document.head.appendChild(el);});
  return hiP;
}
const KEY="saral-lang";
let lang="en";
try{const s=localStorage.getItem(KEY);if(s==="hi"||s==="en")lang=s;else if((navigator.language||"").toLowerCase().startsWith("hi"))lang="hi";}catch(_){}
/* ?lang=hi (links from the Hindi guides) opens the page in that language and remembers it */
try{const q=new URLSearchParams(location.search).get("lang");if(q==="hi"||q==="en"){lang=q;localStorage.setItem(KEY,q);}}catch(_){}
/* a Hindi page (/hi/...) is always Hindi */
const HI_PAGE=document.documentElement.lang==="hi";
if(HI_PAGE){lang="hi";try{localStorage.setItem(KEY,"hi");}catch(_){}}
/* Hindi already chosen: load the dictionary now, ahead of ui.js and app.js, which follow this script */
if(lang==="hi"&&!window.SARAL_HI&&document.readyState==="loading")document.write('<script src="'+HI_SRC+'"><\/script>');
const listeners=[];
function t(s,vars){
  const HI=dict();let out=(lang==="hi"&&HI[s])?HI[s]:s;
  if(vars)out=out.replace(/\{(\w+)\}/g,(m,k)=>k in vars?vars[k]:m);
  return out;
}
/* translate static page text: text nodes whose trimmed text is a dictionary key */
const orig=new WeakMap();
const SKIP="script,style,[data-noi18n],#files,#res-list,#summary,#res-foot,#lede,#errors,#toast,#ptxt,#ed-name,.crop-dims,#ex-summary,#ex-note,#drop-title,#run,#pc-help,#en-mode-help,#rs-help,#fb-email,.wordmark,#lang-btn,#ex-preset,#pick-label,#mrun,#chain,#file-count,#pp-help,#pp-grid,#pp-count";
function walk(root){
  const tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode(n){
    const p=n.parentElement;if(!p||p.closest(SKIP))return NodeFilter.FILTER_REJECT;
    return n.nodeValue.trim()?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT;}});
  const nodes=[];while(tw.nextNode())nodes.push(tw.currentNode);const HI=dict();
  for(const n of nodes){
    const en=orig.has(n)?orig.get(n):n.nodeValue;const k=en.trim();
    if(lang==="hi"&&HI[k]){orig.set(n,en);n.nodeValue=en.replace(k,HI[k]);}
    else if(orig.has(n)){n.nodeValue=en;}
  }
  root.querySelectorAll("[placeholder],[aria-label]").forEach(el=>{
    ["placeholder","aria-label"].forEach(a=>{
      if(!el.hasAttribute(a)||el.closest(SKIP))return;const store="en"+a.replace(/-./g,m=>m[1].toUpperCase()).replace(/^./,m=>m.toUpperCase());
      if(el.dataset[store]===undefined)el.dataset[store]=el.getAttribute(a);
      const en=el.dataset[store];el.setAttribute(a,lang==="hi"&&HI[en]?HI[en]:en);
    });
  });
}
function apply(){
  document.documentElement.lang=lang==="hi"?"hi":"en";
  walk(document.body);
  const b=document.getElementById("lang-btn");
  if(b&&!b.dataset.href){b.querySelector("span").textContent=lang==="hi"?"English":"हिंदी";b.setAttribute("aria-label",lang==="hi"?"Switch to English":"हिंदी में देखें");b.lang=lang==="hi"?"en":"hi";}
}
function set(l){
  const done=()=>{lang=l;try{localStorage.setItem(KEY,l);}catch(_){}
    apply();listeners.forEach(fn=>{try{fn(l);}catch(e){console.error(e);}});};
  if(l==="hi"&&!window.SARAL_HI)loadHi().then(done).catch(()=>{});else done();
}
window.SaralI18n={t,get lang(){return lang;},set,onChange(fn){listeners.push(fn);},apply};
document.addEventListener("click",e=>{const b=e.target.closest("#lang-btn");if(!b)return;
  /* on a Hindi page the button opens the English page */
  if(b.dataset.href){try{localStorage.setItem(KEY,"en");}catch(_){}location.href=location.pathname.startsWith("/hi/")?location.pathname.slice(3)+location.hash:b.dataset.href;return;}
  set(lang==="hi"?"en":"hi");});
const start=()=>{if(lang==="hi"&&!window.SARAL_HI)loadHi().then(()=>{apply();listeners.forEach(fn=>{try{fn(lang);}catch(e){}});}).catch(()=>{});else apply();};
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();
