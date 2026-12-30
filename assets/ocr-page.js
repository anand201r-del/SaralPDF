/* Image to Text (/image-to-text/): reads Hindi and English text from images with Tesseract.js, in the browser.
   The engine and the language data come from jsDelivr the first time and stay in the browser's cache. */
(function(){
"use strict";
const $=s=>document.querySelector(s);
const I=window.SaralI18n||{t:s=>s,onChange(){}};
const t=(s,v)=>I.t(s,v);
if(!$("#oc-picker"))return;
const JS="https://cdn.jsdelivr.net/npm/";
const SRC=JS+"tesseract.js@5.1.1/dist/tesseract.min.js";
const OPT={workerPath:JS+"tesseract.js@5.1.1/dist/worker.min.js",corePath:JS+"tesseract.js-core@5.1.1"};
let libP=null,worker=null,workerLang="",busy=false,queue=[];
const out=$("#oc-out"),list=$("#oc-files"),prog=$("#oc-prog"),bar=$("#oc-bar"),status=$("#oc-status");

function lib(){
  return libP||(libP=new Promise((res,rej)=>{const el=document.createElement("script");el.src=SRC;el.onload=res;
    el.onerror=()=>{libP=null;rej(new Error(t("Couldn't load the text reader. Check your internet connection and try again.")));};document.head.appendChild(el);}));
}
const lang=()=>document.querySelector('input[name="oc-lang"]:checked').value;
let cur={i:0,n:1};
function show(p,txt){prog.hidden=false;bar.value=Math.round(p*100);status.textContent=txt;}
function logger(m){
  if(m.status==="recognizing text")show((cur.i+m.progress)/cur.n,t("Reading image {a} of {b}…",{a:cur.i+1,b:cur.n}));
  else if(/loading|initializ/.test(m.status||""))show(m.progress||0,t("Getting the text reader ready…"));
}
async function getWorker(){
  const l=lang();
  if(worker&&workerLang===l)return worker;
  await lib();
  if(worker){await worker.terminate();worker=null;}
  show(0,t("Getting the text reader ready…"));
  worker=await Tesseract.createWorker(l.split("+"),1,Object.assign({logger},OPT));
  workerLang=l;
  return worker;
}
/* Big phone photos are scaled down a little: faster, and accuracy stays the same. */
function prepare(file){
  return new Promise((res,rej)=>{const u=URL.createObjectURL(file),im=new Image();
    im.onload=()=>{const k=Math.min(1,3000/Math.max(im.naturalWidth,im.naturalHeight));
      const c=document.createElement("canvas");c.width=Math.round(im.naturalWidth*k);c.height=Math.round(im.naturalHeight*k);
      const x=c.getContext("2d");x.fillStyle="#fff";x.fillRect(0,0,c.width,c.height);x.drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(u);res(c);};
    im.onerror=()=>{URL.revokeObjectURL(u);rej(new Error(t("Couldn't read this image. Try a JPG or PNG.")));};
    im.src=u;});
}
function clean(s){return s.replace(/[ \t]+\n/g,"\n").replace(/\n{3,}/g,"\n\n").trim();}
function row(name){const li=document.createElement("li");li.innerHTML='<span class="oc-n"></span><span class="oc-s"></span>';li.firstChild.textContent=name;list.appendChild(li);return li;}
async function run(files){
  if(busy){queue.push(...files);return;}
  busy=true;$("#oc-res").hidden=false;
  const parts=[];
  try{
    const w=await getWorker();
    cur={i:0,n:files.length};
    for(const f of files){
      const li=row(f.name);li.lastChild.textContent=t("Reading…");
      try{
        const c=await prepare(f);
        const {data}=await w.recognize(c);
        const txt=clean(data.text||"");
        parts.push(files.length>1?"— "+f.name+" —\n"+txt:txt);
        li.lastChild.textContent=txt?t("Done"):t("No text found");li.classList.add(txt?"ok":"bad");
      }catch(e){li.lastChild.textContent=e.message||t("Something went wrong while processing.");li.classList.add("bad");}
      cur.i++;
    }
    const prev=out.value.trim();
    out.value=(prev?prev+"\n\n":"")+parts.filter(Boolean).join("\n\n");
    out.lang=lang()==="eng"?"en":"hi";
    prog.hidden=true;
    status.textContent="";
  }catch(e){
    show(0,e.message||t("Something went wrong while processing."));bar.value=0;
  }finally{
    busy=false;buttons();
    if(queue.length){const q=queue;queue=[];run(q);}
  }
}
function buttons(){const has=!!out.value.trim();$("#oc-copy").disabled=$("#oc-dl").disabled=!has;}
function toast(m){const el=$("#toast");if(!el)return;el.textContent=m;el.hidden=false;clearTimeout(el._t);el._t=setTimeout(()=>el.hidden=true,2500);}
function take(list){const files=[...list].filter(f=>/^image\//.test(f.type)&&!/svg|heic|heif/.test(f.type));
  if(!files.length){toast(t("Add a JPG, PNG or WebP image."));return;}run(files);}

$("#oc-picker").addEventListener("change",e=>{take(e.target.files);e.target.value="";});
const drop=$("#oc-drop");
["dragenter","dragover"].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.add("over");}));
["dragleave","drop"].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.remove("over");}));
drop.addEventListener("drop",e=>take(e.dataTransfer.files));
document.addEventListener("paste",e=>{const f=[...(e.clipboardData&&e.clipboardData.files||[])];if(f.length&&e.target!==out)take(f);});
$("#oc-copy").addEventListener("click",async()=>{try{await navigator.clipboard.writeText(out.value);}catch(_){out.select();document.execCommand("copy");}toast(t("Copied"));});
$("#oc-dl").addEventListener("click",()=>{const b=new Blob([out.value],{type:"text/plain;charset=utf-8"});const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="text.txt";document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),30000);});
$("#oc-clear").addEventListener("click",()=>{out.value="";list.innerHTML="";buttons();});
out.addEventListener("input",buttons);
/* example: a small image with Hindi and English text, drawn here */
$("#oc-example").addEventListener("click",()=>{
  const c=document.createElement("canvas");c.width=900;c.height=260;const x=c.getContext("2d");
  x.fillStyle="#fff";x.fillRect(0,0,900,260);x.fillStyle="#111";
  x.font="600 44px 'Noto Sans Devanagari','Mangal','Nirmala UI',sans-serif";x.fillText("आवेदन पत्र ध्यान से भरें",40,90);
  x.font="500 40px Arial,sans-serif";x.fillText("Fill the application form carefully.",40,180);
  c.toBlob(b=>{const f=new File([b],"example.png",{type:"image/png"});
    const hin=document.querySelector('input[name="oc-lang"][value="hin+eng"]');if(hin)hin.checked=true;run([f]);},"image/png");
});
buttons();
})();
