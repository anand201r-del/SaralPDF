const K=require("../assets/krutidev.js");
const cases=[["Hkkjr","भारत"],["fgUnh","हिन्दी"],["jke","राम"],["deZ","कर्म"],["fo|ky;","विद्यालय"],["iz/kkuea=h","प्रधानमंत्री"],
["Lora=rk","स्वतंत्रता"],["vkSj","और"],["dk;Z","कार्य"],["Jh","श्री"],["f'k{kk","शिक्षा"],["lw;Z","सूर्य"],["fLFkfr","स्थिति"],["/keZ","धर्म"],
["iwoZ","पूर्व"],["ljdkj","सरकार"],["jk\"Vª","राष्ट्र"],["fdlh","किसी"],["dhft,","कीजिए"],["eSa","मैं"],["gSa","हैं"],["Hkh","भी"],["D;k","क्या"],
["R;ksgkj","त्योहार"],["Kku","ज्ञान"],["dkWyst","कॉलेज"],["dhfrZ","कीर्ति"],["fiz;","प्रिय"],["vkSj ;g esjk uke gSA","और यह मेरा नाम है।"],
["mÙkj izns'k","उत्तर प्रदेश"],["ifj{kk","परिक्षा"],["ijh{kk","परीक्षा"],["vkosnu i=","आवेदन पत्र"],["fnYyh","दिल्ली"],["bZekunkj","ईमानदार"],
["foKku","विज्ञान"],["iqLrd","पुस्तक"],["Ñf\"k","कृषि"],["d`f\"k","कृषि"],["vk'khokZn","आशीर्वाद"],["Øe","क्रम"],["vkpk;Z","आचार्य"],["eqacbZ","मुंबई"],["2026","2026"],["fpUg","चिन्ह"],
// one key, three meanings: % is visarga, colon or per cent depending on what is around it
["ue%","नमः"],["nq%[k","दुःख"],["vr% ;g","अतः यह"],["fnukad% 12@10@2026","दिनांक: 12/10/2026"],["le; 10%30","समय 10:30"],["50% vad","50% अंक"],
["<ª","ढ्र"],["Mªkek","ड्रामा"],["Þm)j.kß vkSj ^,d*","“उद्धरण” और ‘एक’"],["uke% jke","नाम: राम"],["Lor%","स्वतः"],["iqu%","पुनः"]];
// signs Kruti Dev has no glyph for come out as the nearest sign, never as a wrong letter
const near=[["2–4 पेज","2-4 पेज"],["एक · दो","एक - दो"],["रुकिए…","रुकिए..."],["[क]","(क)"]];
for(const [u,want] of near){const got=K.toUnicode(K.fromUnicode(u));if(got!==want){bad++;console.log("near",u,"→",got,"| want",want);}}
let bad=0;
for(const [kd,uni] of cases){const a=K.toUnicode(kd),b=K.fromUnicode(uni),c=K.toUnicode(b);
 const ok1=a===uni,ok3=c===uni;if(!ok1||!ok3){bad++;console.log((ok1?"   ":"K→U")+(ok3?"   ":" RT"),JSON.stringify(kd),"→",a,"| want",uni,"| U→K",JSON.stringify(b),"→",c);}}
console.log(cases.length,"Kruti Dev cases,",bad,"bad");if(bad)process.exit(1);
