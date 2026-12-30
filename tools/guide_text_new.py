"""Long-form help for Age Calculator, Sign PDF and Image to Text, in English and Hindi.
Same format as guide_text_pdf.py: (heading, [blocks]); a block is a paragraph or a list; a list item is
text or (bold lead, rest).
"""

GUIDES = {}

GUIDES["age-calculator"] = dict(tool="age", en=[
    ("Why the cut-off date matters", [
        "Government and private job forms almost never check your age on the day you apply. The notification names a fixed date, such as 1 January or 1 August of the exam year, and your age on that date decides whether you can apply. Two people born a day apart can fall on different sides of the limit, so it is worth checking exactly.",
    ]),
    ("How to read the limit in a notification", [
        [("“18 to 32 years”", "usually means you must have turned 18 and must not have turned 33 by the cut-off date. A completed age of 32 years and 11 months is still within the limit."),
         ("“Born between”", "many notifications also give the two dates of birth that are allowed. These dates are the final word: if they differ from what you calculate, follow them."),
         ("Relaxation", "reserved categories, persons with disabilities, ex-servicemen and some others get extra years above the maximum. Add them in the “Extra years” box. The exact number is in the notification.")],
    ]),
    ("Common mistakes", [
        ["Using today's date instead of the cut-off date.",
         "Counting your age in the current year (2026 minus 2000 = 26) instead of completed years. If your birthday comes after the cut-off date, you are a year younger on that date.",
         "Taking the date of birth from memory. Use the date on your Class 10 certificate, which most forms treat as the proof of age."],
    ]),
    ("How it counts", [
        "The calculator counts completed years, then completed months, then the remaining days, the same way you would on a calendar. Someone born on 29 February is counted as having a birthday on 28 February in other years. The total in days is the exact number of days between the two dates.",
    ]),
], hi=[
    ("कट-ऑफ़ तारीख क्यों ज़रूरी है", [
        "सरकारी और प्राइवेट नौकरी के फ़ॉर्म लगभग कभी भी आवेदन वाले दिन की उम्र नहीं देखते। notification में एक तय तारीख दी होती है, जैसे परीक्षा वर्ष की 1 जनवरी या 1 अगस्त, और उस तारीख पर आपकी उम्र से तय होता है कि आप आवेदन कर सकते हैं या नहीं। एक दिन के अंतर से पैदा हुए दो लोग सीमा के अलग-अलग तरफ़ हो सकते हैं, इसलिए ठीक-ठीक जाँचना ज़रूरी है।",
    ]),
    ("notification में उम्र सीमा कैसे पढ़ें", [
        [("“18 से 32 वर्ष”", "का आमतौर पर मतलब है कि कट-ऑफ़ तारीख तक आप 18 के हो चुके हों और 33 के न हुए हों। 32 साल 11 महीने की पूरी उम्र भी सीमा के अंदर है।"),
         ("“के बीच जन्म”", "कई notification जन्म की वे दो तारीखें भी देती हैं जो मान्य हैं। यही तारीखें अंतिम हैं: अगर ये आपकी गिनती से अलग हों, तो इन्हीं को मानें।"),
         ("छूट", "आरक्षित वर्ग, दिव्यांग, पूर्व सैनिक और कुछ अन्य लोगों को अधिकतम उम्र से ऊपर कुछ साल की छूट मिलती है। इन्हें “अतिरिक्त साल” वाले बॉक्स में जोड़ें। ठीक संख्या notification में होती है।")],
    ]),
    ("आम गलतियाँ", [
        ["कट-ऑफ़ तारीख की जगह आज की तारीख इस्तेमाल करना।",
         "पूरे सालों की जगह इस साल की उम्र गिनना (2026 में से 2000 = 26)। अगर आपका जन्मदिन कट-ऑफ़ तारीख के बाद आता है, तो उस तारीख पर आप एक साल छोटे हैं।",
         "जन्मतिथि याद से लिखना। 10वीं के प्रमाण पत्र वाली तारीख इस्तेमाल करें, जिसे ज़्यादातर फ़ॉर्म उम्र का प्रमाण मानते हैं।"],
    ]),
    ("यह कैसे गिनता है", [
        "कैलकुलेटर पहले पूरे साल, फिर पूरे महीने, फिर बचे हुए दिन गिनता है, ठीक वैसे जैसे आप कैलेंडर पर गिनेंगे। 29 फ़रवरी को जन्मे व्यक्ति का जन्मदिन बाकी सालों में 28 फ़रवरी माना जाता है। दिनों में कुल संख्या दोनों तारीखों के बीच के ठीक दिन हैं।",
    ]),
])

GUIDES["sign-pdf"] = dict(tool="signpdf", en=[
    ("When you need it", [
        ["An affidavit, undertaking or declaration that a college or office wants back as a signed PDF.",
         "A joining form, NOC or offer letter that HR asks you to sign and email.",
         "A rent agreement draft or a form you would otherwise print, sign, scan and send."],
        "Placing a picture of your signature is like signing a printout. It is accepted in many everyday cases, but not everywhere: some documents need a certified digital signature (DSC), Aadhaar e-sign, or a signature in ink. When in doubt, ask the person who will receive the file.",
    ]),
    ("Getting a good signature image", [
        [("Paper and pen", "sign on plain white paper with a dark blue or black pen, a little larger than usual."),
         ("Photo", "take it in daylight, straight from above, without the flash or a shadow."),
         ("Cleaning", "the white paper is removed here automatically. For a very grey or shadowy photo, run it through Clean Signature first and add the cleaned file.")],
    ]),
    ("Placing it neatly", [
        ["Drag the signature to the line where you would sign by hand, or tap that spot on the page.",
         "Use the size slider so the signature is about as big as a real one, usually a quarter of the page width or less.",
         "Use the arrows to go to the page that needs signing. Choose Every page if each page must be signed in the same place, as some offices ask for."],
    ]),
    ("Problems and fixes", [
        [("A grey box around the signature", "the paper was too dark to remove. Retake the photo in better light, or use Clean Signature first."),
         ("The PDF won't open", "it may be password-protected. Remove the password with the app that made it, then try again."),
         ("The signed file is too big for the portal", "run it through Compress PDF afterwards.")],
    ]),
    ("Your privacy", [
        "The PDF and your signature are opened in your browser and the signed file is made there. Nothing is uploaded, which matters for a signature: no copy of it is left on any server.",
    ]),
], hi=[
    ("कब काम आता है", [
        ["शपथ पत्र, वचन पत्र या घोषणा पत्र जो कॉलेज या दफ़्तर हस्ताक्षर की हुई PDF में वापस माँगता है।",
         "जॉइनिंग फ़ॉर्म, NOC या ऑफ़र लेटर जिस पर HR हस्ताक्षर करके ईमेल करने को कहता है।",
         "किराया समझौते का ड्राफ़्ट या कोई फ़ॉर्म, जिसे वरना आप प्रिंट करते, साइन करते, स्कैन करते और भेजते।"],
        "हस्ताक्षर की तस्वीर लगाना प्रिंटआउट पर साइन करने जैसा है। यह रोज़ के कई कामों में स्वीकार होता है, लेकिन हर जगह नहीं: कुछ दस्तावेज़ों के लिए प्रमाणित डिजिटल हस्ताक्षर (DSC), आधार ई-साइन या स्याही से हस्ताक्षर चाहिए। शक हो तो फ़ाइल पाने वाले व्यक्ति से पूछ लें।",
    ]),
    ("अच्छी हस्ताक्षर इमेज कैसे पाएँ", [
        [("कागज़ और पेन", "सादे सफ़ेद कागज़ पर गहरे नीले या काले पेन से, सामान्य से थोड़ा बड़ा साइन करें।"),
         ("फ़ोटो", "दिन की रोशनी में, ठीक ऊपर से, बिना फ़्लैश और छाया के लें।"),
         ("सफ़ाई", "यहाँ सफ़ेद कागज़ अपने आप हट जाता है। बहुत धूसर या छाया वाली फ़ोटो को पहले हस्ताक्षर साफ़ करें टूल से साफ़ करें और साफ़ फ़ाइल जोड़ें।")],
    ]),
    ("साफ़-सुथरा कैसे लगाएँ", [
        ["हस्ताक्षर को उस लाइन पर खींचें जहाँ आप हाथ से साइन करते, या पेज पर उस जगह टैप करें।",
         "साइज़ स्लाइडर से हस्ताक्षर को असली जितना बड़ा रखें, आमतौर पर पेज की चौड़ाई का एक-चौथाई या उससे कम।",
         "तीर से उस पेज पर जाएँ जिस पर साइन करना है। अगर हर पेज पर एक ही जगह साइन चाहिए, जैसा कुछ दफ़्तर माँगते हैं, तो हर पेज चुनें।"],
    ]),
    ("समस्याएँ और उपाय", [
        [("हस्ताक्षर के चारों ओर धूसर डिब्बा", "कागज़ इतना गहरा था कि हट नहीं सका। बेहतर रोशनी में दोबारा फ़ोटो लें, या पहले हस्ताक्षर साफ़ करें इस्तेमाल करें।"),
         ("PDF नहीं खुलती", "उसमें पासवर्ड हो सकता है। जिस ऐप ने उसे बनाया उससे पासवर्ड हटाएँ, फिर दोबारा कोशिश करें।"),
         ("साइन की हुई फ़ाइल पोर्टल के लिए बड़ी है", "बाद में उसे PDF छोटा करें टूल से छोटा करें।")],
    ]),
    ("आपकी गोपनीयता", [
        "PDF और आपके हस्ताक्षर आपके ब्राउज़र में खुलते हैं और साइन की हुई फ़ाइल वहीं बनती है। कुछ भी अपलोड नहीं होता, जो हस्ताक्षर के लिए ज़रूरी है: किसी सर्वर पर उसकी कोई कॉपी नहीं रहती।",
    ]),
])

GUIDES["image-to-text"] = dict(tool="ocr", en=[
    ("When you need it", [
        ["Copying a paragraph from a notice, notification or book page instead of typing it again.",
         "Getting the text of an old typed letter or certificate into Word, to edit or reuse it.",
         "Taking a phone number, address or roll number out of a screenshot.",
         "Turning a Hindi printout into Unicode text you can paste into WhatsApp or a form."],
    ]),
    ("For the best result", [
        [("Choose the right language", "Hindi + English for mixed text, or only one of them when the image has one language. A single language is a little faster and more accurate."),
         ("Straight and sharp", "photograph the page straight from above, in good light, filling the frame. Crop away the table and your fingers with Crop Image."),
         ("Dark or shadowy pages", "run the photo through Enhance Quality first, so the letters stand out from the paper."),
         ("One column at a time", "for newspapers and two-column pages, crop each column and read them one by one.")],
    ]),
    ("What it can and can't read", [
        "Printed text in common fonts is read well. Handwriting, decorative fonts, very small print, text over photos and old Kruti Dev printouts with unusual letter shapes give more mistakes. The result is plain text: tables, bold and the page layout are not kept. Always read through the result and correct names and numbers before you use it.",
    ]),
    ("PDFs", [
        "This tool reads images. For a scanned PDF, turn the pages into JPG images with PDF to Image, then add those images here. If your PDF was made from Word, its text can usually be copied directly, without any of this.",
    ]),
    ("How it works", [
        "The text is read by Tesseract, an open-source reading engine, running inside your browser. The first time, the engine and the Hindi and English reading data, about 8 MB in all, download from jsDelivr; your browser keeps them, so later visits start faster. Your images are never uploaded.",
    ]),
], hi=[
    ("कब काम आता है", [
        ["नोटिस, notification या किताब के पेज से पैराग्राफ़ दोबारा टाइप करने की जगह कॉपी करना।",
         "किसी पुराने टाइप किए पत्र या सर्टिफ़िकेट का टेक्स्ट Word में लाना, ताकि उसे बदल या दोबारा इस्तेमाल कर सकें।",
         "स्क्रीनशॉट से फ़ोन नंबर, पता या रोल नंबर निकालना।",
         "हिंदी प्रिंटआउट को यूनिकोड टेक्स्ट में बदलना, जिसे WhatsApp या फ़ॉर्म में चिपका सकें।"],
    ]),
    ("सबसे अच्छे नतीजे के लिए", [
        [("सही भाषा चुनें", "मिले-जुले टेक्स्ट के लिए हिंदी + अंग्रेज़ी, या इमेज में एक ही भाषा हो तो सिर्फ़ वही। एक भाषा थोड़ी तेज़ और ज़्यादा सही होती है।"),
         ("सीधी और साफ़", "पेज की फ़ोटो ठीक ऊपर से, अच्छी रोशनी में, पूरा फ़्रेम भरकर लें। मेज़ और उंगलियाँ इमेज क्रॉप करें से काट दें।"),
         ("अंधेरे या छाया वाले पेज", "पहले फ़ोटो को क्वालिटी सुधारें से गुज़ारें, ताकि अक्षर कागज़ से अलग दिखें।"),
         ("एक बार में एक कॉलम", "अख़बार और दो कॉलम वाले पेज के लिए हर कॉलम अलग काटें और एक-एक करके पढ़ें।")],
    ]),
    ("यह क्या पढ़ सकता है और क्या नहीं", [
        "आम फ़ॉन्ट में छपा टेक्स्ट अच्छे से पढ़ा जाता है। हाथ की लिखावट, सजावटी फ़ॉन्ट, बहुत छोटे अक्षर, फ़ोटो के ऊपर लिखा टेक्स्ट और अजीब अक्षरों वाले पुराने कृतिदेव प्रिंटआउट में ज़्यादा गलतियाँ आती हैं। नतीजा सादा टेक्स्ट होता है: टेबल, बोल्ड और पेज का लेआउट नहीं रहता। इस्तेमाल से पहले हमेशा नतीजा पढ़ें और नाम व नंबर ठीक करें।",
    ]),
    ("PDF", [
        "यह टूल इमेज पढ़ता है। स्कैन की हुई PDF के लिए, पहले PDF से इमेज से पेजों को JPG इमेज में बदलें, फिर वे इमेज यहाँ जोड़ें। अगर आपकी PDF Word से बनी है, तो उसका टेक्स्ट आमतौर पर सीधे कॉपी हो जाता है, इस सबकी ज़रूरत नहीं।",
    ]),
    ("यह कैसे काम करता है", [
        "टेक्स्ट Tesseract पढ़ता है, जो एक ओपन-सोर्स पढ़ने वाला इंजन है और आपके ब्राउज़र के अंदर चलता है। पहली बार इंजन और हिंदी-अंग्रेज़ी का पढ़ने वाला डेटा, कुल लगभग 8 MB, jsDelivr से डाउनलोड होता है; आपका ब्राउज़र उसे रख लेता है, इसलिए अगली बार जल्दी शुरू होता है। आपकी इमेज कभी अपलोड नहीं होतीं।",
    ]),
])
