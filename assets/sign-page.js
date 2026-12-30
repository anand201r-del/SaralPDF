/* Sign PDF (/sign-pdf/): place a signature image on a PDF page, in the browser. PDF.js shows the page, pdf-lib writes the file. */
(function(){
"use strict";
const $=s=>document.querySelector(s);
const I=window.SaralI18n||{t:s=>s,onChange(){}};
const t=(s,v)=>I.t(s,v);
if(!$("#sg-pdf"))return;
const CDN="https://cdnjs.cloudflare.com/ajax/libs/";
const LIBS={pdflib:CDN+"pdf-lib/1.17.1/pdf-lib.min.js",pdfjs:CDN+"pdf.js/3.11.174/pdf.min.js"};
const libP={};
function need(n){
  return libP[n]||(libP[n]=new Promise((res,rej)=>{const el=document.createElement("script");el.src=LIBS[n];el.onload=res;el.onerror=()=>{delete libP[n];rej(new Error(t("Couldn't load the PDF tools. Check your internet connection and try again.")));};document.head.appendChild(el);})
    .then(()=>{if(n==="pdfjs")pdfjsLib.GlobalWorkerOptions.workerSrc=CDN+"pdf.js/3.11.174/pdf.worker.min.js";}));
}
const st={bytes:null,name:"",doc:null,page:1,pages:0,sig:null,sigRaw:null,fx:.7,fy:.85,fw:.24,W:1,H:1,busy:false};
const stage=$("#sg-stage"),cv=$("#sg-canvas"),img=$("#sg-sig"),msg=$("#sg-msg");
const say=(m,bad)=>{msg.textContent=m||"";msg.classList.toggle("bad",!!bad);};

/* Remove the paper: brightness above the paper level becomes transparent, darker ink stays. Then trim the empty edges. */
function clearPaper(im,clear){
  const max=1600,k=Math.min(1,max/Math.max(im.naturalWidth||im.width,im.naturalHeight||im.height));
  const w=Math.max(1,Math.round((im.naturalWidth||im.width)*k)),h=Math.max(1,Math.round((im.naturalHeight||im.height)*k));
  const c=document.createElement("canvas");c.width=w;c.height=h;const x=c.getContext("2d",{willReadFrequently:true});
  x.drawImage(im,0,0,w,h);
  if(!clear)return c;
  const d=x.getImageData(0,0,w,h),p=d.data,L=new Uint8Array(w*h),hist=new Uint32Array(256);
  for(let i=0;i<w*h;i++){const l=(.299*p[i*4]+.587*p[i*4+1]+.114*p[i*4+2])|0;L[i]=l;hist[l]++;}
  let acc=0,paper=255;for(let v=255;v>=0;v--){acc+=hist[v];if(acc>=w*h*.4){paper=v;break;}}
  const hi=paper-18,lo=Math.max(0,paper*.55);
  let x0=w,y0=h,x1=-1,y1=-1;
  for(let y=0;y<h;y++)for(let xx=0;xx<w;xx++){const i=y*w+xx,l=L[i];
    let a=l>=hi?0:l<=lo?1:(hi-l)/(hi-lo);a*=p[i*4+3]/255;
    const dark=.6; p[i*4]*=dark;p[i*4+1]*=dark;p[i*4+2]*=dark; p[i*4+3]=Math.round(a*255);
    if(a>.15){if(xx<x0)x0=xx;if(xx>x1)x1=xx;if(y<y0)y0=y;if(y>y1)y1=y;}}
  x.putImageData(d,0,0);
  if(x1<0)return c;
  const pad=Math.round(Math.max(w,h)*.02);x0=Math.max(0,x0-pad);y0=Math.max(0,y0-pad);x1=Math.min(w-1,x1+pad);y1=Math.min(h-1,y1+pad);
  const o=document.createElement("canvas");o.width=x1-x0+1;o.height=y1-y0+1;o.getContext("2d").drawImage(c,x0,y0,o.width,o.height,0,0,o.width,o.height);
  return o;
}
async function render(){
  const p=await st.doc.getPage(st.page);
  const v0=p.getViewport({scale:1});st.W=v0.width;st.H=v0.height;
  const cssW=Math.max(200,Math.min(stage.parentElement.clientWidth,760)),dpr=Math.min(2,window.devicePixelRatio||1);
  const v=p.getViewport({scale:cssW/v0.width*dpr});
  cv.width=Math.round(v.width);cv.height=Math.round(v.height);
  cv.style.width=cssW+"px";cv.style.height=Math.round(cssW*v0.height/v0.width)+"px";stage.style.width=cssW+"px";
  await p.render({canvasContext:cv.getContext("2d"),viewport:v}).promise;
  $("#sg-page").textContent=t("Page {a} of {b}",{a:st.page,b:st.pages});
  $("#sg-prev").disabled=st.page<=1;$("#sg-next").disabled=st.page>=st.pages;
  place();
}
function sigH(fw){return st.sig?fw*st.W*st.sig.height/st.sig.width/st.H:0;}
function place(){
  if(!st.sig){img.hidden=true;return;}
  const fh=sigH(st.fw);
  st.fx=Math.min(1-st.fw/2,Math.max(st.fw/2,st.fx));st.fy=Math.min(1-fh/2,Math.max(fh/2,st.fy));
  Object.assign(img.style,{left:(st.fx-st.fw/2)*100+"%",top:(st.fy-fh/2)*100+"%",width:st.fw*100+"%"});
  img.hidden=false;
}
function ready(){
  $("#sg-work").hidden=!st.doc;
  $("#sg-save").disabled=!(st.doc&&st.sig)||st.busy;
  $("#sg-tip").hidden=!st.sig;
}
async function loadPdf(f){
  say("");
  try{
    await need("pdfjs");
    st.bytes=new Uint8Array(await f.arrayBuffer());st.name=f.name.replace(/\.pdf$/i,"");
    st.doc=await pdfjsLib.getDocument({data:st.bytes.slice()}).promise;
    st.pages=st.doc.numPages;st.page=1;
    $("#sg-pdf-name").textContent=f.name;
    ready();await render();
  }catch(e){
    st.doc=null;ready();
    say(/password/i.test(e&&e.name||e&&e.message||"")?t("This PDF is password-protected. Remove the password first."):t("Couldn't open this PDF. It may be damaged."),true);
  }
}
function loadSig(f){
  const url=URL.createObjectURL(f);const im=new Image();
  im.onload=()=>{st.sigRaw=im;makeSig();$("#sg-img-name").textContent=f.name;URL.revokeObjectURL(url);};
  im.onerror=()=>{say(t("Couldn't read this image. Try a JPG or PNG."),true);URL.revokeObjectURL(url);};
  im.src=url;
}
function makeSig(){
  if(!st.sigRaw)return;
  st.sig=clearPaper(st.sigRaw,$("#sg-clear").checked);
  img.src=st.sig.toDataURL("image/png");
  ready();place();
}
/* A point on the page as shown (top-left origin, rotation applied) → PDF user space of the unrotated page. */
function toPdf(u,v,r,box){
  const W=box.width,H=box.height;let x,y;
  if(r===90){x=v;y=u;}else if(r===180){x=W-u;y=v;}else if(r===270){x=W-v;y=H-u;}else{x=u;y=H-v;}
  return {x:box.x+x,y:box.y+y};
}
async function save(){
  if(!st.doc||!st.sig||st.busy)return;
  st.busy=true;ready();say(t("Working…"));
  try{
    await need("pdflib");
    const {PDFDocument,degrees}=PDFLib;
    const pdf=await PDFDocument.load(st.bytes,{ignoreEncryption:false});
    const png=await pdf.embedPng(await new Promise(r=>st.sig.toBlob(b=>b.arrayBuffer().then(r),"image/png")));
    const all=document.querySelector('input[name="sg-where"]:checked').value==="all";
    const targets=all?pdf.getPages():[pdf.getPage(st.page-1)];
    for(const pg of targets){
      const r=((pg.getRotation().angle%360)+360)%360,box=pg.getCropBox();
      const VW=r%180?box.height:box.width,VH=r%180?box.width:box.height;
      const w=st.fw*VW,h=w*st.sig.height/st.sig.width;
      const a=toPdf(st.fx*VW-w/2,st.fy*VH+h/2,r,box); // the signature's bottom-left corner as seen
      pg.drawImage(png,{x:a.x,y:a.y,width:w,height:h,rotate:degrees(r)});
    }
    const out=await pdf.save();
    const blob=new Blob([out],{type:"application/pdf"});
    const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=(st.name||"document")+"-signed.pdf";
    document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000);
    say(t("Done. Your signed PDF is downloading."));
  }catch(e){
    say(/encrypt/i.test(e&&e.message||"")?t("This PDF is password-protected. Remove the password first."):(e&&e.message)||t("Something went wrong while processing."),true);
  }finally{st.busy=false;ready();}
}

/* dragging */
let drag=null;
img.addEventListener("pointerdown",e=>{e.preventDefault();img.setPointerCapture(e.pointerId);const r=stage.getBoundingClientRect();drag={x:e.clientX,y:e.clientY,fx:st.fx,fy:st.fy,w:r.width,h:r.height};});
img.addEventListener("pointermove",e=>{if(!drag)return;st.fx=drag.fx+(e.clientX-drag.x)/drag.w;st.fy=drag.fy+(e.clientY-drag.y)/drag.h;place();});
const end=()=>{drag=null;};img.addEventListener("pointerup",end);img.addEventListener("pointercancel",end);
stage.addEventListener("click",e=>{if(e.target===img||!st.sig)return;const r=stage.getBoundingClientRect();st.fx=(e.clientX-r.left)/r.width;st.fy=(e.clientY-r.top)/r.height;place();});
img.addEventListener("keydown",e=>{const k={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(!k)return;e.preventDefault();st.fx+=k[0]*.01;st.fy+=k[1]*.01;place();});
img.tabIndex=0;

$("#sg-pdf").addEventListener("change",e=>{const f=e.target.files[0];if(f)loadPdf(f);e.target.value="";});
$("#sg-img").addEventListener("change",e=>{const f=e.target.files[0];if(f)loadSig(f);e.target.value="";});
$("#sg-clear").addEventListener("change",makeSig);
$("#sg-size").addEventListener("input",e=>{st.fw=+e.target.value/100;place();});
$("#sg-prev").addEventListener("click",()=>{if(st.page>1){st.page--;render();}});
$("#sg-next").addEventListener("click",()=>{if(st.page<st.pages){st.page++;render();}});
$("#sg-save").addEventListener("click",save);
let rt=0;window.addEventListener("resize",()=>{clearTimeout(rt);rt=setTimeout(()=>{if(st.doc)render();},200);});
I.onChange(()=>{if(st.doc)render();});
})();
