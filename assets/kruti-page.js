/* Kruti Dev ⇄ Unicode page (/krutidev-to-unicode/): converts as you type, entirely in the browser. */
(function(){
"use strict";
const $=s=>document.querySelector(s);
const I=window.SaralI18n||{t:s=>s,onChange(){}};
const t=(s,v)=>I.t(s,v);
const inp=$("#kd-in"),out=$("#kd-out");
if(!inp||!out||!window.KrutiDev)return;
const EX={kd:"Hkkjr ,d fo'kky ns'k gSA ;gk¡ dbZ Hkk\"kk,¡ cksyh tkrh gSaA vkosnu i= /;ku ls HkjsaA",
          uni:"भारत एक विशाल देश है। यहाँ कई भाषाएँ बोली जाती हैं। आवेदन पत्र ध्यान से भरें।"};
let dir="kd2u";
try{const q=new URLSearchParams(location.search).get("to");if(q==="kruti")dir="u2kd";}catch(_){}

function toast(m){const el=$("#toast");if(!el)return;el.textContent=m;el.hidden=false;clearTimeout(el._t);el._t=setTimeout(()=>el.hidden=true,2500);}
function labels(){
  const k2u=dir==="kd2u";
  $("#kd-in-l").textContent=t(k2u?"Kruti Dev text":"Unicode (Mangal) text");
  $("#kd-out-l").textContent=t(k2u?"Unicode (Mangal) text":"Kruti Dev text");
  inp.placeholder=t(k2u?"Paste Kruti Dev text here. It looks like English letters, for example Hkkjr":"Paste or type Hindi here, for example भारत");
  out.placeholder=t("The converted text appears here");
  $("#kd-tip").textContent=t(k2u?"Copy the result into any app: Word, WhatsApp, Gmail or an online form. It shows correctly everywhere.":
    "Paste the result into Word or PageMaker, select it and choose the Kruti Dev 010 font. Without that font it looks like English letters.");
  inp.lang=k2u?"en":"hi";out.lang=k2u?"hi":"en";
  document.querySelectorAll('input[name="kd-dir"]').forEach(r=>r.checked=r.value===dir);
}
function run(){
  const s=inp.value;
  out.value=s?(dir==="kd2u"?KrutiDev.toUnicode(s):KrutiDev.fromUnicode(s)):"";
  const n=s.length;$("#kd-count").textContent=n?t("{n} characters",{n:n.toLocaleString("en-IN")}):"";
  $("#kd-copy").disabled=$("#kd-dl").disabled=!out.value;
}
function setDir(d,carry){
  if(d===dir)return;
  if(carry&&out.value)inp.value=out.value; // swap: the result becomes the new input
  dir=d;labels();run();
}
let timer=0;
inp.addEventListener("input",()=>{clearTimeout(timer);timer=setTimeout(run,inp.value.length>20000?250:0);});
document.querySelectorAll('input[name="kd-dir"]').forEach(r=>r.addEventListener("change",()=>{if(r.checked)setDir(r.value,false);}));
$("#kd-swap").addEventListener("click",()=>setDir(dir==="kd2u"?"u2kd":"kd2u",true));
$("#kd-example").addEventListener("click",()=>{inp.value=dir==="kd2u"?EX.kd:EX.uni;run();inp.focus();});
$("#kd-clear").addEventListener("click",()=>{inp.value="";run();inp.focus();});
$("#kd-copy").addEventListener("click",async()=>{
  if(!out.value)return;
  try{await navigator.clipboard.writeText(out.value);toast(t("Copied"));}
  catch(_){out.focus();out.select();try{document.execCommand("copy");toast(t("Copied"));}catch(e){toast(t("Press Ctrl + C to copy"));}}
});
$("#kd-dl").addEventListener("click",()=>{
  if(!out.value)return;
  // a BOM so Notepad and Word open the file as UTF-8
  const b=new Blob(["\ufeff"+out.value.replace(/\r?\n/g,"\r\n")],{type:"text/plain;charset=utf-8"});
  const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=dir==="kd2u"?"unicode-hindi.txt":"krutidev.txt";
  document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000);
});
I.onChange(()=>{labels();run();});
labels();run();
})();
