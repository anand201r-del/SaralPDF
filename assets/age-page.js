/* Age Calculator (/age-calculator/): exact age on a chosen date, and an age-limit check. Runs in the browser. */
(function(){
"use strict";
const $=s=>document.querySelector(s);
const I=window.SaralI18n||{t:s=>s,onChange(){}};
const t=(s,v)=>I.t(s,v);
const dob=$("#ag-dob"),on=$("#ag-on");
if(!dob||!on)return;

const iso=d=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
const parse=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s||"");return m?new Date(+m[1],m[2]-1,+m[3]):null;};
const dim=(y,m)=>new Date(y,m+1,0).getDate();
const n=x=>x.toLocaleString("en-IN");

const addM=(a,k)=>{const y=a.getFullYear()+Math.floor((a.getMonth()+k)/12),m=(a.getMonth()+k)%12;return new Date(y,m,Math.min(a.getDate(),dim(y,m)));};
const days=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/864e5);
/* Completed years, months and days from a to b (a <= b). A 29 February birthday counts as 28 February in other years. */
function diff(a,b){
  let k=(b.getFullYear()-a.getFullYear())*12+b.getMonth()-a.getMonth();
  if(addM(a,k)>b)k--;
  return {y:Math.floor(k/12),m:k%12,d:days(addM(a,k),b)};
}
/* The date someone born on a turns `years` old. */
const turns=(a,years)=>addM(a,years*12);
const fmt=d=>d.toLocaleDateString(I.lang==="hi"?"hi-IN":"en-IN",{day:"numeric",month:"long",year:"numeric"});
const plural=(k,one,many)=>t(k===1?one:many,{n:n(k)});
function ymd(r){return [plural(r.y,"{n} year","{n} years"),plural(r.m,"{n} month","{n} months"),plural(r.d,"{n} day","{n} days")].join(", ");}

function run(){
  const a=parse(dob.value),b=parse(on.value);
  const out=$("#ag-out"),err=$("#ag-err"),ver=$("#ag-verdict");
  out.hidden=err.hidden=ver.hidden=true;
  if(!a||!b)return;
  if(b<a){err.textContent=t("The “Age on” date is before the date of birth.");err.hidden=false;return;}
  const r=diff(a,b);
  $("#ag-age").textContent=ymd(r);
  $("#ag-months").textContent=plural(r.y*12+r.m,"{n} month","{n} months");
  $("#ag-days").textContent=plural(days(a,b),"{n} day","{n} days");
  const nb=turns(a,r.y+1);
  $("#ag-next").textContent=fmt(nb)+" ("+t("{n} years old",{n:r.y+1})+")";
  out.hidden=false;
  const mn=parseFloat($("#ag-min").value),mx=parseFloat($("#ag-max").value),rel=parseFloat($("#ag-rel").value)||0;
  if(isNaN(mn)&&isNaN(mx))return;
  const top=isNaN(mx)?NaN:mx+rel;
  let ok=true,msg;
  if(!isNaN(mn)&&r.y<mn){ok=false;msg=t("Below the minimum age. You turn {a} on {d}.",{a:mn,d:fmt(turns(a,mn))});}
  else if(!isNaN(top)&&r.y>top){ok=false;msg=t("Above the maximum age. You turned {a} on {d}.",{a:top+1,d:fmt(turns(a,top+1))});}
  else msg=!isNaN(top)?t("Within the age limit on this date. Maximum {a} years; you turn {b} on {d}.",{a:top,b:top+1,d:fmt(turns(a,top+1))}):t("You meet the minimum age.");
  ver.textContent=(ok?"✓ ":"✗ ")+msg;
  ver.className="ag-verdict "+(ok?"ok":"bad");ver.hidden=false;
}
function setOn(k){
  const now=new Date();
  if(k==="today")on.value=iso(now);
  else{const [mm,dd]=k.split("-").map(Number);on.value=iso(new Date(now.getFullYear(),mm-1,dd));}
  run();
}
on.value=iso(new Date());
dob.max=iso(new Date());
["input","change"].forEach(ev=>{[dob,on,$("#ag-min"),$("#ag-max"),$("#ag-rel")].forEach(el=>el.addEventListener(ev,run));});
document.querySelectorAll(".ag-chips [data-on]").forEach(b=>b.addEventListener("click",()=>setOn(b.dataset.on)));
I.onChange(run);
window.SaralAge={diff,turns};
run();
})();
