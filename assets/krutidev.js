/* Kruti Dev 010 <-> Unicode (Mangal) converter for SaralPDF. Runs in the browser; nothing is uploaded.
 *
 * The Kruti Dev -> Unicode character table (KD/UN below) is from
 * @bharattype/hindi-transliteration v1.0.1, MIT License, Copyright (c) 2026 BharatType
 * (https://github.com/bharattype/bharattype-hindi-transliteration).
 * Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
 * associated documentation files (the "Software"), to deal in the Software without restriction, including
 * without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 * copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the
 * following conditions: The above copyright notice and this permission notice shall be included in all
 * copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
 * KIND, EXPRESS OR IMPLIED.
 *
 * Changed here: the short-i (f) and reph (Z) reordering are cluster-aware regular expressions, and the
 * Unicode -> Kruti Dev direction is new code. */
(function(root){"use strict";
var KD=["ñ", "Q+Z", "sas", "aa", ")Z", "ZZ", "‘", "’", "“", "”", "å", "ƒ", "„", "…", "†", "‡", "ˆ", "‰", "Š", "‹", "¶+", "d+", "[+k", "[+", "x+", "T+", "t+", "M+", "<+", "Q+", ";+", "j+", "u+", "Ùk", "Ù", "ä", "–", "—", "é", "™", "=kk", "f=k", "à", "á", "â", "ã", "ºz", "º", "í", "{k", "{", "=", "«", "Nî", "Vî", "Bî", "Mî", "<î", "|", "K", "}", "J", "Vª", "Mª", "<ªª", "<ª", "Nª", "ª", "Ø", "Ý", "nzZ", "æ", "ç", "Á", "xz", "#", ":", "v‚", "vks", "vkS", "vk", "v", "b±", "Ã", "bZ", "b", "m", "Å", ",s", ",", "_", "ô", "d", "Dk", "D", "[k", "[", "x", "Xk", "X", "Ä", "?k", "?", "³", "pkS", "p", "Pk", "P", "N", "t", "Tk", "T", ">", "÷", "¥", "ê", "ë", "V", "B", "ì", "ï", "M+", "<+", "M", "<", ".k", ".", "r", "Rk", "R", "Fk", "F", ")", "n", "/k", "èk", "/", "Ë", "è", "u", "Uk", "U", "i", "Ik", "I", "Q", "¶", "c", "Ck", "C", "Hk", "H", "e", "Ek", "E", ";", "¸", "j", "y", "Yk", "Y", "G", "o", "Ok", "O", "'k", "'", "\"k", "\"", "l", "Lk", "L", "g", "È", "z", "Ì", "Í", "Î", "Ï", "Ñ", "Ò", "Ó", "Ô", "Ö", "Ø", "Ù", "Ük", "Ü", "‚", "ks", "kS", "k", "h", "q", "w", "`", "s", "S", "a", "¡", "%", "W", "•", "·", "∙", "~j", "~", "\\", "+", " ः", "^", "*", "Þ", "ß", "(", "¼", "½", "¿", "À", "¾", "A", "-", "&", "Œ", "]", "~ ", "@"];
var UN=["॰", "QZ+", "sa", "a", "र्द्ध", "Z", "\"", "\"", "'", "'", "०", "१", "२", "३", "४", "५", "६", "७", "८", "९", "फ़्", "क़", "ख़", "ख़्", "ग़", "ज़्", "ज़", "ड़", "ढ़", "फ़", "य़", "ऱ", "ऩ", "त्त", "त्त्", "क्त", "दृ", "कृ", "न्न", "न्न्", "=k", "f=", "ह्न", "ह्य", "हृ", "ह्म", "ह्र", "ह्", "द्द", "क्ष", "क्ष्", "त्र", "त्र्", "छ्य", "ट्य", "ठ्य", "ड्य", "ढ्य", "द्य", "ज्ञ", "द्व", "श्र", "ट्र", "ड्र", "ढ्र", "ढ्र", "छ्र", "्र", "क्र", "फ्र", "र्द्र", "द्र", "प्र", "प्र", "ग्र", "रु", "रू", "ऑ", "ओ", "औ", "आ", "अ", "ईं", "ई", "ई", "इ", "उ", "ऊ", "ऐ", "ए", "ऋ", "क्क", "क", "क", "क्", "ख", "ख्", "ग", "ग", "ग्", "घ", "घ", "घ्", "ङ", "चौ", "च", "च", "च्", "छ", "ज", "ज", "ज्", "झ", "झ्", "ञ", "ट्ट", "ट्ठ", "ट", "ठ", "ड्ड", "ड्ढ", "ड़", "ढ़", "ड", "ढ", "ण", "ण्", "त", "त", "त्", "थ", "थ्", "द्ध", "द", "ध", "ध", "ध्", "ध्", "ध्", "न", "न", "न्", "प", "प", "प्", "फ", "फ्", "ब", "ब", "ब्", "भ", "भ्", "म", "म", "म्", "य", "य्", "र", "ल", "ल", "ल्", "ळ", "व", "व", "व्", "श", "श्", "ष", "ष्", "स", "स", "स्", "ह", "ीं", "्र", "द्द", "ट्ट", "ट्ठ", "ड्ड", "कृ", "भ", "्य", "ड्ढ", "झ्", "क्र", "त्त्", "श", "श्", "ॉ", "ो", "ौ", "ा", "ी", "ु", "ू", "ृ", "े", "ै", "ं", "ँ", "ः", "ॅ", "ऽ", "ऽ", "ऽ", "्र", "्", "?", "़", ":", "‘", "’", "“", "”", ";", "(", ")", "{", "}", "=", "।", ".", "-", "॰", ",", "् ", "/"];

/* Devanagari building blocks */
var CONS="[\u0915-\u0939\u0958-\u095F]";                 // consonants, incl. precomposed nukta letters
var CN=CONS+"\u093C?";                                    // consonant + optional nukta
var CLUSTER="(?:"+CN+"\u094D)*"+CN;                       // half consonants + a full one: स्थ, क्ष
var MARKS="[\u0900-\u0903\u093E-\u094C\u0962\u0963]";     // matras and signs that sit on a syllable

/* ---------- Kruti Dev 010 -> Unicode ---------- */
function toUnicode(s){
  if(!s)return "";
  var i;
  // Kruti Dev types visarga, colon and per cent with the same key (%): after a digit it is per cent (50%),
  // between digits or before a number it is a colon (10%30, fnukad% 12), inside a word it is visarga (nq%[k = दुःख),
  // and at the end of a word it is decided below, once the word is in Unicode
  s=s.replace(/(\d)%(?=\d)/g,"$1\u0006").replace(/(\d)%/g,"$1\u0005").replace(/%(?=[ \t]*\d)/g,"\u0006")
     .replace(/%(?=$|[\s,.;!?)\]}'"\-&\]AñŒ])/g,"\u0007");
  for(i=0;i<KD.length;i++)if(s.indexOf(KD[i])>-1)s=s.split(KD[i]).join(UN[i]);
  s=s.split("\u093E\u0945").join("\u0949");   // ा + ॅ typed as two glyphs = ॉ
  // glyphs that combine short i (f) or reph (Z) with something else
  s=s.split("\u00B1").join("Z\u0902")          // ± : reph + anusvara
     .split("\u00C6").join("\u0930\u094Df")    // Æ
     .split("\u00C7").join("f\u0001")          // Ç : short i + anusvara
     .split("\u00C9").join("\u0930\u094Df\u0001")
     .split("\u00CA").join("\u0940Z");         // Ê : long i + reph
  // short i is typed before its consonant cluster; Unicode puts it after
  s=s.replace(new RegExp("f(\u0001?)("+CLUSTER+")","g"),function(_,a,c){return c+"\u093F"+(a?"\u0902":"");});
  // reph (Z) is typed after its syllable; Unicode puts र् before it
  s=s.replace(new RegExp("("+CLUSTER+")("+MARKS+"*)Z","g"),"\u0930\u094D$1$2");
  s=s.replace(/\u0005/g,"%").replace(/\u0006/g,":");
  // end of a word: visarga for the few words that end in it (अतः, स्वतः, नमः, पुनः ...), otherwise a colon (नाम: )
  s=s.replace(/([\u0900-\u097F]*)\u0007/g,function(_,w){return w+(/त$|^(नम|पुन|प्राय|क्रमश|छ|शनै|मन|अन्त|उच्च)$/.test(w)?"\u0903":":");});
  s=s.replace(/[Z\u0001]/g,"").replace(/[\u200B-\u200D\uFEFF]/g,"");
  return s.normalize?s.normalize("NFC"):s;
}

/* ---------- Unicode -> Kruti Dev 010 ---------- */
var REV=[
  // conjuncts that Kruti Dev has as one glyph
  ["\u0915\u094D\u0937\u094D","{"],["\u0915\u094D\u0937","{k"],["\u0924\u094D\u0930\u094D","\u00AB"],["\u0924\u094D\u0930","="],
  ["\u091C\u094D\u091E","K"],["\u0936\u094D\u0930","J"],["\u0926\u094D\u092F","|"],["\u0926\u094D\u0935","}"],["\u0926\u094D\u0927","\u0029"],
  ["\u0926\u094D\u0926","\u00ED"],["\u0924\u094D\u0924\u094D","\u00D9"],["\u0924\u094D\u0924","\u00D9k"],["\u0915\u094D\u0924","\u00E4"],
  ["\u0928\u094D\u0928\u094D","\u2122"],["\u0928\u094D\u0928","\u00E9"],["\u0939\u094D\u0928","\u00E0"],["\u0939\u094D\u092F","\u00E1"],
  ["\u0939\u0943","\u00E2"],["\u0939\u094D\u092E","\u00E3"],["\u0939\u094D\u0930","\u00BAz"],["\u0926\u0943","\u2013"],["\u0915\u0943","\u2014"],
  ["\u091F\u094D\u0930","V\u00AA"],["\u0921\u094D\u0930","M\u00AA"],["\u091B\u094D\u0930","N\u00AA"],["\u0922\u094D\u0930","<\u00AA"],
  ["\u0915\u094D\u0930","\u00D8"],["\u092B\u094D\u0930","\u00DD"],["\u0926\u094D\u0930","\u00E6"],["\u091F\u094D\u091F","\u00EA"],["\u091F\u094D\u0920","\u00EB"],
  ["\u0921\u094D\u0921","\u00EC"],["\u0921\u094D\u0922","\u00EF"],["\u0930\u0941","#"],["\u0930\u0942",":"],["\u0915\u094D\u0915","\u00F4"],
  // nukta letters (decomposed, as NFC leaves them)
  ["\u0915\u093C","d+"],["\u0916\u093C","[+k"],["\u0917\u093C","x+"],["\u091C\u093C","t+"],["\u0921\u093C","M+"],["\u0922\u093C","<+"],
  ["\u092B\u093C","Q+"],["\u092F\u093C",";+"],["\u0931","j+"],["\u0929","u+"],
  // independent vowels
  ["\u0911","v\u201A"],["\u0913","vks"],["\u0914","vkS"],["\u0906","vk"],["\u0905","v"],["\u0908","bZ"],["\u0907","b"],["\u0909","m"],
  ["\u090A","\u00C5"],["\u0910",",s"],["\u090F",","],["\u090B","_"],
  // consonants: half form first (consonant + virama), then full
  ["\u0915\u094D","D"],["\u0915","d"],["\u0916\u094D","["],["\u0916","[k"],["\u0917\u094D","X"],["\u0917","x"],["\u0918\u094D","?"],["\u0918","?k"],
  ["\u0919","\u00B3"],["\u091A\u094D","P"],["\u091A","p"],["\u091B","N"],["\u091C\u094D","T"],["\u091C","t"],["\u091D\u094D","\u00F7"],["\u091D",">"],
  ["\u091E","\u00A5"],["\u091F","V"],["\u0920","B"],["\u0921","M"],["\u0922","<"],["\u0923\u094D","."],["\u0923",".k"],
  ["\u0924\u094D","R"],["\u0924","r"],["\u0925\u094D","F"],["\u0925","Fk"],["\u0926","n"],["\u0927\u094D","/"],["\u0927","/k"],
  ["\u0928\u094D","U"],["\u0928","u"],["\u092A\u094D","I"],["\u092A","i"],["\u092B\u094D","\u00B6"],["\u092B","Q"],["\u092C\u094D","C"],["\u092C","c"],
  ["\u092D\u094D","H"],["\u092D","Hk"],["\u092E\u094D","E"],["\u092E","e"],["\u092F\u094D","\u00B8"],["\u092F",";"],["\u0930","j"],
  ["\u0932\u094D","Y"],["\u0932","y"],["\u0933","G"],["\u0935\u094D","O"],["\u0935","o"],["\u0936\u094D","'"],["\u0936","'k"],
  ["\u0937\u094D","\""],["\u0937","\"k"],["\u0938\u094D","L"],["\u0938","l"],["\u0939\u094D","\u00BA"],["\u0939","g"],
  // matras and signs
  ["\u094D\u0930","z"],["\u0940\u0902","\u00C8"],["\u094B","ks"],["\u094C","kS"],["\u0949","\u201A"],["\u093E","k"],["\u0940","h"],
  ["\u0941","q"],["\u0942","w"],["\u0943","`"],["\u0947","s"],["\u0948","S"],["\u0902","a"],["\u0901","\u00A1"],["\u0903","%"],
  ["\u0945","W"],["\u093D","\u00B7"],["\u093C","+"],["\u094D","~"],
  // digits and punctuation that sit in other slots
  ["\u0966","\u00E5"],["\u0967","\u0192"],["\u0968","\u201E"],["\u0969","\u2026"],["\u096A","\u2020"],["\u096B","\u2021"],["\u096C","\u02C6"],
  ["\u096D","\u2030"],["\u096E","\u0160"],["\u096F","\u2039"],["\u0964","A"],["\u0970","\u0152"],
  [".","-"],[",","]"],["-","&"],["/","@"],[";","("],["(","\u00BC"],[")","\u00BD"],["{","\u00BF"],["}","\u00C0"],["=","\u00BE"],["?","\\"],
  [":","%"],["\u2018","^"],["\u2019","*"],["\u201C","\u00DE"],["\u201D","\u00DF"],["[","\u00BC"],["]","\u00BD"],["\u00B7","&"],["\u2022","&"],["\u2026","---"],["\u2013","&"],["\u2014","&"]
];
var REVMAP={},REVMAX=1;
for(var r=0;r<REV.length;r++){if(!(REV[r][0] in REVMAP))REVMAP[REV[r][0]]=REV[r][1];REVMAX=Math.max(REVMAX,REV[r][0].length);}

function fromUnicode(s){
  if(!s)return "";
  if(s.normalize)s=s.normalize("NFD").normalize("NFC");
  // straight quotes: opening at the start of a word, closing after it
  s=s.replace(/(^|[\s(\[{\u2013\u2014-])"/g,"$1\u201C").replace(/"/g,"\u201D")
     .replace(/(^|[\s(\[{\u2013\u2014-])'/g,"$1\u2018").replace(/'/g,"\u2019");
  s=s.replace(/[\u0958-\u095F]/g,function(c){return c.normalize?c.normalize("NFD"):c;});
  // reph: र् at the start of a cluster is written after its syllable as Z
  s=s.replace(new RegExp("(^|[^\u094D])\u0930\u094D("+CLUSTER+")("+MARKS+"*)","g"),"$1$2$3\u0002");
  // short i is written before its whole cluster as f
  s=s.replace(new RegExp("("+CLUSTER+")\u093F","g"),"\u0003$1");
  var out="",i=0,n=s.length;
  while(i<n){
    var c=s.charAt(i);
    if(c==="\u0002"){out+="Z";i++;continue;}
    if(c==="\u0003"){out+="f";i++;continue;}
    // consonant + ्र with no glyph of its own: full consonant + z (प्र = iz)
    if(/[\u0915-\u0939]/.test(c)&&s.charAt(i+1)==="\u094D"&&s.charAt(i+2)==="\u0930"&&!(s.substr(i,3) in REVMAP)&&REVMAP[c]){out+=REVMAP[c]+"z";i+=3;continue;}
    var hit=null,len=0;
    for(var L=Math.min(REVMAX,n-i);L>0;L--){var k=s.substr(i,L);if(k in REVMAP){hit=REVMAP[k];len=L;break;}}
    if(hit!==null){out+=hit;i+=len;}else{out+=c;i++;}
  }
  return out;
}

var api={toUnicode:toUnicode,fromUnicode:fromUnicode};
if(typeof module==="object"&&module.exports)module.exports=api;else root.KrutiDev=api;
})(this);
