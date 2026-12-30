"""Long-form help for the image tool pages, in English and Hindi. Same format as guide_text_pdf.py."""

GUIDES = {}

GUIDES["compress-image"] = dict(tool="compress", en=[
    ("Why forms ask for small photos", [
        "Exam and job portals receive lakhs of applications, so they keep every upload small. A phone photo is usually 2–5 MB, while forms often want the photo under 50 KB and the signature under 20 KB. That is about a hundred times smaller. Compress Image gets you there while keeping your face and signature clear.",
        ["Passport photos and signatures for exam, job and scholarship forms",
         "Document photos for portals that accept JPG",
         "Photos for email or WhatsApp that should not use up data"],
    ]),
    ("Common problems and how to fix them", [
        [("The form says the file is too small.", "Some forms have a minimum, like 20–50 KB. Tick “Make smaller files bigger to reach this size”, or use Exam Photo & Signature, which takes a KB range."),
         ("The form also wants exact pixels.", "Compressing changes the file size, not the shape. Use Exam Photo & Signature or Resize Image to set pixels and KB together."),
         ("The photo looks blocky at the size I need.", "Crop away background first, so the file's space goes to your face. A plain, light background also compresses much better than a busy one."),
         ("The form says the format is wrong.", "Pick JPG under “Save as”. Most forms accept only JPG or JPEG, not PNG, WebP or HEIC.")],
    ]),
    ("Tips for the best result", [
        ["Choose “Max file size” and type the exact limit. SaralPDF finds the highest quality that fits.",
         "For signatures, use Clean Signature first. A pure white background can make a signature five times smaller.",
         "Don't compress a photo that is already compressed again and again. Start from the original each time for the cleanest result."],
    ]),
    ("How it works", [
        "With a size limit, SaralPDF tries different JPG qualities and picks the best one that fits. If even low quality is too big, it reduces the pixel size a little at a time, so the photo shrinks only as much as needed. With Quality mode, it saves every photo at the quality you set. Transparent areas of PNGs become white when saved as JPG.",
        "Your photos are compressed in your browser and never uploaded.",
    ]),
], hi=[
    ("फ़ॉर्म छोटी फ़ोटो क्यों माँगते हैं", [
        "परीक्षा और नौकरी पोर्टल पर लाखों आवेदन आते हैं, इसलिए वे हर अपलोड छोटा रखते हैं। फ़ोन की फ़ोटो आमतौर पर 2–5 MB की होती है, जबकि फ़ॉर्म अक्सर फ़ोटो 50 KB से कम और हस्ताक्षर 20 KB से कम माँगते हैं। यानी लगभग सौ गुना छोटा। “इमेज छोटी करें” आपका चेहरा और हस्ताक्षर साफ़ रखते हुए यह काम करता है।",
        ["परीक्षा, नौकरी और स्कॉलरशिप फ़ॉर्म के लिए पासपोर्ट फ़ोटो और हस्ताक्षर",
         "JPG लेने वाले पोर्टल के लिए दस्तावेज़ों की फ़ोटो",
         "ईमेल या WhatsApp के लिए फ़ोटो, जिनसे डेटा ज़्यादा खर्च न हो"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("फ़ॉर्म कहता है फ़ाइल बहुत छोटी है।", "कुछ फ़ॉर्म में न्यूनतम सीमा होती है, जैसे 20–50 KB। “छोटी फ़ाइलों का साइज़ बढ़ाकर इस साइज़ के पास लाएँ” चुनें, या “परीक्षा फ़ोटो और हस्ताक्षर” इस्तेमाल करें, जिसमें KB की रेंज दी जा सकती है।"),
         ("फ़ॉर्म ठीक पिक्सेल भी माँगता है।", "कंप्रेस करने से फ़ाइल का साइज़ बदलता है, आकार नहीं। पिक्सेल और KB एक साथ सेट करने के लिए “परीक्षा फ़ोटो और हस्ताक्षर” या “इमेज का साइज़ बदलें” इस्तेमाल करें।"),
         ("ज़रूरी साइज़ पर फ़ोटो में चौकोर धब्बे दिखते हैं।", "पहले बैकग्राउंड काट दें, ताकि फ़ाइल की जगह आपके चेहरे को मिले। सादा, हल्का बैकग्राउंड भी भरे-भरे बैकग्राउंड से बहुत बेहतर कंप्रेस होता है।"),
         ("फ़ॉर्म कहता है फ़ॉर्मेट गलत है।", "“इस रूप में सेव करें” में JPG चुनें। ज़्यादातर फ़ॉर्म सिर्फ़ JPG या JPEG लेते हैं, PNG, WebP या HEIC नहीं।")],
    ]),
    ("अच्छे नतीजे के लिए सुझाव", [
        ["“अधिकतम साइज़” चुनें और सीमा ठीक वैसी ही डालें। SaralPDF सीमा में आने वाली सबसे ऊँची क्वालिटी ढूँढता है।",
         "हस्ताक्षर के लिए पहले “हस्ताक्षर साफ़ करें” इस्तेमाल करें। पूरा सफ़ेद बैकग्राउंड हस्ताक्षर को पाँच गुना तक छोटा कर सकता है।",
         "पहले से कंप्रेस फ़ोटो को बार-बार कंप्रेस न करें। सबसे साफ़ नतीजे के लिए हर बार असली फ़ोटो से शुरू करें।"],
    ]),
    ("यह कैसे काम करता है", [
        "साइज़ सीमा देने पर SaralPDF अलग-अलग JPG क्वालिटी आज़माता है और सीमा में आने वाली सबसे अच्छी चुनता है। अगर कम क्वालिटी पर भी फ़ाइल बड़ी रहे, तो यह पिक्सेल साइज़ थोड़ा-थोड़ा घटाता है, ताकि फ़ोटो सिर्फ़ ज़रूरत भर ही छोटी हो। “क्वालिटी” मोड में हर फ़ोटो आपकी चुनी क्वालिटी पर सेव होती है। JPG में सेव करने पर PNG के पारदर्शी हिस्से सफ़ेद हो जाते हैं।",
        "आपकी फ़ोटो ब्राउज़र में ही कंप्रेस होती हैं और कभी अपलोड नहीं होतीं।",
    ]),
])

GUIDES["resize-image"] = dict(tool="resize", en=[
    ("Pixels, cm and DPI, in plain words", [
        "A digital photo is a grid of dots called pixels. Forms describe the size you need in one of two ways: in pixels, like 200 × 230 px, or in centimetres, like 3.5 × 4.5 cm. Centimetres only turn into pixels once you say how many dots go into each inch. That number is the DPI. At 300 DPI, a 3.5 × 4.5 cm photo is 413 × 531 pixels; at 200 DPI it is 276 × 354.",
        "Resize Image lets you type the size in whichever unit your form uses and does this sum for you.",
    ]),
    ("When you need to resize", [
        ["A form gives an exact size in pixels or cm for a photo or signature",
         "A website asks for a profile picture or banner of a set size",
         "A large photo should be made smaller before sharing, by a percentage"],
    ]),
    ("Common problems and how to fix them", [
        [("My face looks stretched.", "Keep “Keep aspect ratio” ticked. If the form's shape is different from your photo's, crop to that shape first with Crop Image or Exam Photo & Signature, then resize."),
         ("The form gives cm but no DPI.", "Use 200 or 300 DPI, which most forms expect. Follow the DPI in the official notification if it gives one."),
         ("The size in KB is still wrong.", "Pixels and KB are different things. After resizing, use Compress Image for the KB limit, or use Exam Photo & Signature to do both at once."),
         ("The photo got blurry.", "Making a small photo bigger can't add detail. Start from the original, larger photo.")],
    ]),
    ("How it works", [
        "With aspect ratio kept, each image is scaled to fit inside the width and height you give, so nothing is cut off or stretched. Without it, the image becomes exactly that size. The DPI you choose is also written into JPG files, so a print shop prints them at the right size. Scaling down uses high-quality smoothing, so small text and edges stay clean.",
        "All resizing happens in your browser. Your photos are not uploaded.",
    ]),
], hi=[
    ("पिक्सेल, cm और DPI, आसान भाषा में", [
        "डिजिटल फ़ोटो बिंदुओं का एक जाल होती है, जिन्हें पिक्सेल कहते हैं। फ़ॉर्म ज़रूरी साइज़ दो में से एक तरह बताते हैं: पिक्सेल में, जैसे 200 × 230 px, या सेंटीमीटर में, जैसे 3.5 × 4.5 cm। सेंटीमीटर पिक्सेल में तभी बदलते हैं जब बताया जाए कि हर इंच में कितने बिंदु हैं। यही संख्या DPI है। 300 DPI पर 3.5 × 4.5 cm की फ़ोटो 413 × 531 पिक्सेल की होती है, और 200 DPI पर 276 × 354।",
        "“इमेज का साइज़ बदलें” में आप उसी इकाई में साइज़ डाल सकते हैं जो आपका फ़ॉर्म इस्तेमाल करता है, और यह हिसाब अपने-आप हो जाता है।",
    ]),
    ("साइज़ बदलने की ज़रूरत कब पड़ती है", [
        ["फ़ॉर्म फ़ोटो या हस्ताक्षर का ठीक साइज़ पिक्सेल या cm में देता है",
         "कोई वेबसाइट तय साइज़ की प्रोफ़ाइल फ़ोटो या बैनर माँगती है",
         "शेयर करने से पहले बड़ी फ़ोटो को प्रतिशत से छोटा करना है"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("मेरा चेहरा खिंचा हुआ दिखता है।", "“अनुपात बनाए रखें” चुना रहने दें। अगर फ़ॉर्म का आकार आपकी फ़ोटो से अलग है, तो पहले “इमेज क्रॉप करें” या “परीक्षा फ़ोटो और हस्ताक्षर” से उस आकार में काटें, फिर साइज़ बदलें।"),
         ("फ़ॉर्म cm देता है लेकिन DPI नहीं।", "200 या 300 DPI इस्तेमाल करें, जो ज़्यादातर फ़ॉर्म मानते हैं। अगर official notification में DPI दिया है तो वही अपनाएँ।"),
         ("KB में साइज़ अब भी गलत है।", "पिक्सेल और KB अलग चीज़ें हैं। साइज़ बदलने के बाद KB सीमा के लिए “इमेज छोटी करें” इस्तेमाल करें, या दोनों एक साथ करने के लिए “परीक्षा फ़ोटो और हस्ताक्षर”।"),
         ("फ़ोटो धुंधली हो गई।", "छोटी फ़ोटो को बड़ा करने से बारीकी नहीं आती। असली, बड़ी फ़ोटो से शुरू करें।")],
    ]),
    ("यह कैसे काम करता है", [
        "अनुपात बनाए रखने पर हर इमेज आपकी दी चौड़ाई और ऊँचाई के अंदर फ़िट होती है, ताकि कुछ न कटे और न खिंचे। इसके बिना इमेज ठीक उसी साइज़ की बनती है। आपका चुना DPI JPG फ़ाइलों में भी लिखा जाता है, ताकि प्रिंट की दुकान उन्हें सही साइज़ में छापे। छोटा करते समय ऊँची क्वालिटी की स्मूदिंग होती है, ताकि छोटा टेक्स्ट और किनारे साफ़ रहें।",
        "साइज़ बदलने का पूरा काम आपके ब्राउज़र में होता है। आपकी फ़ोटो अपलोड नहीं होतीं।",
    ]),
])

GUIDES["crop-image"] = dict(tool="crop", en=[
    ("When you need to crop", [
        "Cropping cuts away the parts of a photo you don't want. For forms, it does two jobs: it gives the photo the shape the form asks for, and it makes your face or signature fill the frame, so it stays clear even at a small file size.",
        ["A passport-size photo cut from a full selfie or group photo",
         "A signature cut from a full sheet of paper, with no empty space around it",
         "A document photo with the table or floor around it removed",
         "A square profile picture"],
    ]),
    ("Which shape to pick", [
        [("Passport photo 3.5 × 4.5 cm", "the usual Indian passport-photo shape, used by most forms that ask for a passport-size photo."),
         ("Signature 2:1", "twice as wide as it is tall, a common signature shape on exam forms."),
         ("Square 1:1", "for profile pictures and forms that ask for equal width and height."),
         ("Free", "for documents, or when the form doesn't give a shape.")],
    ]),
    ("Tips for a good passport-style crop", [
        ["Leave a little space above your head, and let your face take up most of the height, about 70–80% of the frame is typical. Check your form's instructions for its exact rule.",
         "Keep your face in the centre and your shoulders level.",
         "For exact pixels and KB, use Exam Photo & Signature: it crops, resizes and compresses in one step."],
    ]),
    ("How it works", [
        "Drag the box, or its corners, over the part you want to keep. With several photos, tap each file in the list to set its own crop; every photo remembers its box. The cropped image keeps the full detail of the original inside the box, so it stays sharp.",
        "Cropping happens in your browser. Your photos are not uploaded.",
    ]),
], hi=[
    ("क्रॉप करने की ज़रूरत कब पड़ती है", [
        "क्रॉप करने से फ़ोटो के वे हिस्से कट जाते हैं जो आपको नहीं चाहिए। फ़ॉर्म के लिए यह दो काम करता है: फ़ोटो को फ़ॉर्म का माँगा आकार देता है, और आपके चेहरे या हस्ताक्षर को पूरे फ़्रेम में भर देता है, ताकि छोटे फ़ाइल साइज़ पर भी वह साफ़ रहे।",
        ["पूरी सेल्फ़ी या ग्रुप फ़ोटो से काटी गई पासपोर्ट साइज़ फ़ोटो",
         "पूरे कागज़ से काटा गया हस्ताक्षर, आसपास की खाली जगह के बिना",
         "दस्तावेज़ की फ़ोटो, आसपास की मेज़ या ज़मीन हटाकर",
         "स्क्वेयर प्रोफ़ाइल फ़ोटो"],
    ]),
    ("कौन-सा आकार चुनें", [
        [("पासपोर्ट फ़ोटो 3.5 × 4.5 cm", "भारत में पासपोर्ट फ़ोटो का आम आकार, जो पासपोर्ट साइज़ फ़ोटो माँगने वाले ज़्यादातर फ़ॉर्म में चलता है।"),
         ("हस्ताक्षर 2:1", "ऊँचाई से दोगुना चौड़ा, परीक्षा फ़ॉर्म में हस्ताक्षर का आम आकार।"),
         ("वर्गाकार 1:1", "प्रोफ़ाइल फ़ोटो और बराबर चौड़ाई-ऊँचाई माँगने वाले फ़ॉर्म के लिए।"),
         ("कोई भी", "दस्तावेज़ों के लिए, या जब फ़ॉर्म कोई आकार न बताए।")],
    ]),
    ("पासपोर्ट जैसी फ़ोटो काटने के सुझाव", [
        ["सिर के ऊपर थोड़ी जगह छोड़ें, और चेहरे को ऊँचाई का ज़्यादातर हिस्सा लेने दें, आमतौर पर फ़्रेम का लगभग 70–80%। ठीक नियम के लिए अपने फ़ॉर्म के निर्देश देखें।",
         "चेहरा बीच में और कंधे सीधे रखें।",
         "ठीक पिक्सेल और KB के लिए “परीक्षा फ़ोटो और हस्ताक्षर” इस्तेमाल करें: यह एक ही बार में क्रॉप, साइज़ और कंप्रेस करता है।"],
    ]),
    ("यह कैसे काम करता है", [
        "जो हिस्सा रखना है, उस पर बॉक्स या उसके कोने खींचें। कई फ़ोटो होने पर लिस्ट में हर फ़ाइल पर टैप करके उसका अपना क्रॉप सेट करें; हर फ़ोटो अपना बॉक्स याद रखती है। क्रॉप की गई इमेज बॉक्स के अंदर असली फ़ोटो की पूरी बारीकी रखती है, इसलिए साफ़ रहती है।",
        "क्रॉप आपके ब्राउज़र में होता है। आपकी फ़ोटो अपलोड नहीं होतीं।",
    ]),
])

GUIDES["convert-image"] = dict(tool="convert", en=[
    ("JPG, PNG, WebP and HEIC: what's the difference", [
        [("JPG", "the most common photo format. Small files, accepted by almost every form and website. It has no transparency."),
         ("PNG", "keeps every pixel exactly and supports transparent backgrounds. Good for logos, screenshots and signatures on transparent backgrounds, but files are larger."),
         ("WebP", "a newer format used by websites and WhatsApp stickers. Smaller than JPG, but many government forms don't accept it."),
         ("HEIC", "the format iPhones use for photos by default. Most Windows computers and upload forms can't open it.")],
    ]),
    ("When you need to convert", [
        ["A form says “only JPG/JPEG allowed” and your photo is HEIC, PNG or WebP",
         "An image saved from a website is WebP and won't open in an older app",
         "You need a PNG with a transparent background for a design"],
    ]),
    ("Common problems and how to fix them", [
        [("My iPhone photo won't upload.", "It is probably HEIC. Add it here and pick JPG; it converts automatically. You can also set the iPhone camera to “Most Compatible” in Settings → Camera → Formats."),
         ("The background turned white.", "JPG can't store transparency, so transparent areas become white. Pick PNG to keep them."),
         ("The JPG is too big for the form.", "Convert first, then use Compress Image with the form's KB limit."),
         ("The file extension is .jpeg, not .jpg.", "They are the same format. Forms that accept one accept the other.")],
    ]),
    ("How it works", [
        "SaralPDF opens the image in your browser and saves it again in the format you choose. For JPG and WebP you can set the quality: 92 keeps almost all detail, lower numbers make smaller files. HEIC photos are decoded with an open-source converter that also runs in your browser.",
        "Your images never leave your device.",
    ]),
], hi=[
    ("JPG, PNG, WebP और HEIC: क्या फ़र्क है", [
        [("JPG", "फ़ोटो का सबसे आम फ़ॉर्मेट। छोटी फ़ाइलें, लगभग हर फ़ॉर्म और वेबसाइट में चलती हैं। इसमें पारदर्शिता नहीं होती।"),
         ("PNG", "हर पिक्सेल को बिल्कुल वैसा रखता है और पारदर्शी बैकग्राउंड रख सकता है। लोगो, स्क्रीनशॉट और पारदर्शी बैकग्राउंड वाले हस्ताक्षर के लिए अच्छा, लेकिन फ़ाइलें बड़ी होती हैं।"),
         ("WebP", "नया फ़ॉर्मेट, जो वेबसाइट और WhatsApp स्टिकर में इस्तेमाल होता है। JPG से छोटा, लेकिन कई सरकारी फ़ॉर्म इसे नहीं लेते।"),
         ("HEIC", "वह फ़ॉर्मेट जिसमें iPhone फ़ोटो सेव करता है। ज़्यादातर Windows कंप्यूटर और अपलोड फ़ॉर्म इसे नहीं खोल पाते।")],
    ]),
    ("फ़ॉर्मेट बदलने की ज़रूरत कब पड़ती है", [
        ["फ़ॉर्म में लिखा है “सिर्फ़ JPG/JPEG” और आपकी फ़ोटो HEIC, PNG या WebP है",
         "वेबसाइट से सेव की गई इमेज WebP है और पुराने ऐप में नहीं खुलती",
         "डिज़ाइन के लिए पारदर्शी बैकग्राउंड वाली PNG चाहिए"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("मेरी iPhone फ़ोटो अपलोड नहीं हो रही।", "शायद वह HEIC है। उसे यहाँ जोड़ें और JPG चुनें; वह अपने-आप बदल जाती है। आप iPhone कैमरे को Settings → Camera → Formats में “Most Compatible” पर भी सेट कर सकते हैं।"),
         ("बैकग्राउंड सफ़ेद हो गया।", "JPG पारदर्शिता नहीं रख सकता, इसलिए पारदर्शी हिस्से सफ़ेद हो जाते हैं। उन्हें रखने के लिए PNG चुनें।"),
         ("JPG फ़ॉर्म के लिए बहुत बड़ी है।", "पहले फ़ॉर्मेट बदलें, फिर फ़ॉर्म की KB सीमा के साथ “इमेज छोटी करें” इस्तेमाल करें।"),
         ("फ़ाइल का एक्सटेंशन .jpg नहीं, .jpeg है।", "दोनों एक ही फ़ॉर्मेट हैं। जो फ़ॉर्म एक लेता है, वह दूसरा भी लेता है।")],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF इमेज को आपके ब्राउज़र में खोलता है और आपके चुने फ़ॉर्मेट में दोबारा सेव करता है। JPG और WebP के लिए क्वालिटी चुन सकते हैं: 92 लगभग पूरी बारीकी रखता है, कम संख्या से फ़ाइल छोटी होती है। HEIC फ़ोटो एक ओपन-सोर्स कन्वर्टर से बदलती हैं, जो आपके ब्राउज़र में ही चलता है।",
        "आपकी इमेज कभी आपके डिवाइस से बाहर नहीं जातीं।",
    ]),
])

GUIDES["remove-background"] = dict(tool="bgremove", en=[
    ("When you need a plain background", [
        "Many forms ask for a passport photo “on a white or light background”. Taking that photo at home is hard: walls are coloured, there is furniture behind you, or the light is uneven. Remove Background cuts you out of the photo and puts you on white, a colour, or a transparent background.",
        ["Exam and job form photos that must have a white or light background",
         "Photos for ID cards, office badges and resumes",
         "Product photos or cut-outs for a design, saved as transparent PNG"],
    ]),
    ("Common problems and how to fix them", [
        [("Some hair or the edge of my shoulder is cut off.", "Choose the Best model. It is slower and downloads more the first time, but handles hair and fine edges better."),
         ("Part of the background is left behind.", "Take the photo again standing a step away from the wall, with light falling on your face. A clear gap between you and the background helps a lot."),
         ("The form says the file is too big.", "Choose White, which saves as JPG, then run it through Compress Image or Exam Photo & Signature for the KB limit."),
         ("It takes a long time the first time.", "The AI model downloads once, about 40 MB for Fast or 80 MB for Best. After that your browser keeps it, so it starts much faster.")],
    ]),
    ("Tips for the best result", [
        ["Use a photo where your face is evenly lit, without strong shadows.",
         "Transparent saves as PNG. White or a colour saves as JPG, which most forms want.",
         "Check the official notification for the background colour your form asks for."],
    ]),
    ("How it works", [
        "An AI model trained to find people and objects runs inside your browser. It works out, pixel by pixel, what is you and what is background, then replaces the background with your choice. Because the model runs on your own device, your photo is never sent to a server, unlike most background-removal websites.",
    ]),
], hi=[
    ("सादे बैकग्राउंड की ज़रूरत कब पड़ती है", [
        "कई फ़ॉर्म पासपोर्ट फ़ोटो “सफ़ेद या हल्के बैकग्राउंड पर” माँगते हैं। घर पर ऐसी फ़ोटो लेना मुश्किल है: दीवारें रंगीन होती हैं, पीछे फ़र्नीचर होता है, या रोशनी बराबर नहीं होती। “बैकग्राउंड हटाएँ” आपको फ़ोटो से अलग करके सफ़ेद, किसी रंग, या पारदर्शी बैकग्राउंड पर रखता है।",
        ["परीक्षा और नौकरी फ़ॉर्म की फ़ोटो, जिनका बैकग्राउंड सफ़ेद या हल्का होना ज़रूरी है",
         "ID कार्ड, ऑफ़िस बैज और रिज़्यूमे के लिए फ़ोटो",
         "डिज़ाइन के लिए प्रोडक्ट फ़ोटो या कट-आउट, पारदर्शी PNG में"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("कुछ बाल या कंधे का किनारा कट गया।", "“सबसे अच्छा” मॉडल चुनें। यह धीमा है और पहली बार ज़्यादा डाउनलोड करता है, लेकिन बाल और बारीक किनारे बेहतर संभालता है।"),
         ("बैकग्राउंड का कुछ हिस्सा बचा रह गया।", "दीवार से एक कदम आगे खड़े होकर, चेहरे पर रोशनी के साथ फ़ोटो दोबारा लें। आपके और बैकग्राउंड के बीच साफ़ दूरी से बहुत मदद मिलती है।"),
         ("फ़ॉर्म कहता है फ़ाइल बहुत बड़ी है।", "“सफ़ेद” चुनें, जो JPG में सेव होता है, फिर KB सीमा के लिए उसे “इमेज छोटी करें” या “परीक्षा फ़ोटो और हस्ताक्षर” में डालें।"),
         ("पहली बार बहुत समय लगता है।", "AI मॉडल एक बार डाउनलोड होता है, “तेज़” के लिए लगभग 40 MB और “सबसे अच्छा” के लिए 80 MB। उसके बाद ब्राउज़र उसे रख लेता है, इसलिए यह बहुत जल्दी शुरू होता है।")],
    ]),
    ("अच्छे नतीजे के लिए सुझाव", [
        ["ऐसी फ़ोटो लें जिसमें चेहरे पर रोशनी बराबर हो, बिना गहरी छाया के।",
         "“पारदर्शी” PNG में सेव होता है। “सफ़ेद” या कोई रंग JPG में सेव होता है, जो ज़्यादातर फ़ॉर्म माँगते हैं।",
         "आपका फ़ॉर्म कौन-सा बैकग्राउंड रंग माँगता है, यह official notification में देखें।"],
    ]),
    ("यह कैसे काम करता है", [
        "लोगों और चीज़ों को पहचानने के लिए सिखाया गया एक AI मॉडल आपके ब्राउज़र के अंदर चलता है। यह हर पिक्सेल के लिए तय करता है कि वह आप हैं या बैकग्राउंड, फिर बैकग्राउंड को आपकी पसंद से बदल देता है। मॉडल आपके अपने डिवाइस पर चलता है, इसलिए आपकी फ़ोटो कभी किसी सर्वर पर नहीं जाती, जबकि बैकग्राउंड हटाने वाली ज़्यादातर वेबसाइट फ़ोटो अपलोड करवाती हैं।",
    ]),
])

GUIDES["exam-photo-signature"] = dict(tool="exam", en=[
    ("Why exam photos get rejected", [
        "Online application forms check every upload automatically. A photo is rejected if it is even slightly off: one pixel too wide, 2 KB over the limit, a PNG instead of a JPG, or a signature that is too faint to read. Exam Photo & Signature makes the file match all the rules at once, so you don't have to juggle three different tools.",
        [("Wrong size in pixels or cm.", "The tool crops to the exact shape and resizes to the exact pixels."),
         ("File too big or too small.", "It compresses to land inside the form's KB range, both the minimum and the maximum."),
         ("Wrong format.", "It always saves a JPG, which these forms ask for."),
         ("Unclear signature.", "Tick “Clean up the signature” to make the paper white and the ink dark.")],
    ]),
    ("How to take a photo that passes", [
        ["Stand facing a window or a bright light, so your face is evenly lit and there are no shadows behind you.",
         "Use a plain, light wall behind you. If you can't, Remove Background can make it white.",
         "Look straight at the camera with a neutral face, and keep the phone at eye level.",
         "For the signature, sign with a black or dark blue pen on plain white paper, then photograph it in daylight without flash."],
    ]),
    ("If your exam isn't in the list", [
        "Choose Custom size and type the width, height and KB range from your form. Many forms give the size in cm: at 200 DPI, multiply cm by 78.7 to get pixels, or use Resize Image to convert. If the form gives only KB and no size, a 3.5 × 4.5 cm shape works for most photo boxes.",
        "The presets were checked against official notifications in October 2026. Exam bodies sometimes change their rules, so always compare with the latest official notification before you submit.",
    ]),
    ("How it works", [
        "You place a box over your face or signature. SaralPDF cuts that area out, scales it to the exact pixels, then tries JPG qualities until the file falls inside the KB range. If the file would be under the minimum, it is made bigger to reach it. With “Make photo and signature together”, both files are made in one go. Everything happens in your browser, so your photo and signature are never uploaded.",
    ]),
], hi=[
    ("परीक्षा की फ़ोटो रिजेक्ट क्यों होती है", [
        "ऑनलाइन आवेदन फ़ॉर्म हर अपलोड को अपने-आप जाँचते हैं। फ़ोटो ज़रा-सी भी गलत हो तो रिजेक्ट हो जाती है: एक पिक्सेल ज़्यादा चौड़ी, सीमा से 2 KB बड़ी, JPG की जगह PNG, या इतना हल्का हस्ताक्षर कि पढ़ा न जाए। “परीक्षा फ़ोटो और हस्ताक्षर” फ़ाइल को एक साथ सारे नियमों के हिसाब से बना देता है, ताकि आपको तीन अलग-अलग टूल न चलाने पड़ें।",
        [("पिक्सेल या cm में गलत साइज़।", "टूल ठीक आकार में क्रॉप करता है और ठीक पिक्सेल में साइज़ बदलता है।"),
         ("फ़ाइल बहुत बड़ी या बहुत छोटी।", "यह फ़ॉर्म की KB रेंज के अंदर, न्यूनतम और अधिकतम दोनों के बीच कंप्रेस करता है।"),
         ("गलत फ़ॉर्मेट।", "यह हमेशा JPG सेव करता है, जो ये फ़ॉर्म माँगते हैं।"),
         ("अस्पष्ट हस्ताक्षर।", "कागज़ को सफ़ेद और स्याही को गहरा करने के लिए “हस्ताक्षर साफ़ करें” चुनें।")],
    ]),
    ("ऐसी फ़ोटो कैसे लें जो पास हो जाए", [
        ["खिड़की या तेज़ रोशनी की ओर मुँह करके खड़े हों, ताकि चेहरे पर रोशनी बराबर हो और पीछे छाया न हो।",
         "पीछे सादी, हल्के रंग की दीवार रखें। अगर ऐसा न हो सके, तो “बैकग्राउंड हटाएँ” उसे सफ़ेद कर सकता है।",
         "कैमरे की ओर सीधे, सामान्य चेहरे के साथ देखें, और फ़ोन आँखों की ऊँचाई पर रखें।",
         "हस्ताक्षर के लिए सादे सफ़ेद कागज़ पर काले या गहरे नीले पेन से साइन करें, फिर दिन की रोशनी में बिना फ़्लैश के फ़ोटो लें।"],
    ]),
    ("अगर आपकी परीक्षा लिस्ट में नहीं है", [
        "“अपना साइज़” चुनें और अपने फ़ॉर्म से चौड़ाई, ऊँचाई और KB रेंज डालें। कई फ़ॉर्म साइज़ cm में देते हैं: 200 DPI पर cm को 78.7 से गुणा करने पर पिक्सेल मिलते हैं, या बदलने के लिए “इमेज का साइज़ बदलें” इस्तेमाल करें। अगर फ़ॉर्म सिर्फ़ KB देता है और साइज़ नहीं, तो ज़्यादातर फ़ोटो बॉक्स के लिए 3.5 × 4.5 cm का आकार ठीक रहता है।",
        "प्रीसेट अक्टूबर 2026 में official notification से मिलाए गए थे। परीक्षा संस्थाएँ कभी-कभी नियम बदलती हैं, इसलिए जमा करने से पहले हमेशा नई official notification से मिलान करें।",
    ]),
    ("यह कैसे काम करता है", [
        "आप अपने चेहरे या हस्ताक्षर पर एक बॉक्स रखते हैं। SaralPDF वह हिस्सा काटता है, उसे ठीक पिक्सेल में बदलता है, फिर अलग-अलग JPG क्वालिटी आज़माता है जब तक फ़ाइल KB रेंज के अंदर न आ जाए। अगर फ़ाइल न्यूनतम से छोटी बन रही हो, तो उसे बढ़ाकर सीमा तक लाया जाता है। “फ़ोटो और हस्ताक्षर एक साथ बनाएँ” से दोनों फ़ाइलें एक ही बार में बनती हैं। सब कुछ आपके ब्राउज़र में होता है, इसलिए आपकी फ़ोटो और हस्ताक्षर कभी अपलोड नहीं होते।",
    ]),
])

GUIDES["photo-checker"] = dict(tool="check", en=[
    ("What the checker looks at", [
        "Before you pay a form fee and submit, it is worth knowing if your photo will pass. Photo Checker reads your file the way an upload form does, and also looks at things a form can't measure but a human checker will notice.",
        [("Format", "is it a JPG, which most forms ask for?"),
         ("File size", "is it inside the form's KB range, not just under the maximum?"),
         ("Pixels and shape", "is it the exact size, or at least the right shape so resizing fixes it?"),
         ("Background", "is it light and plain, as forms usually require?"),
         ("Brightness and focus", "is the photo too dark, washed out or blurry?"),
         ("Signature ink", "for signatures, is the paper white and the ink dark enough to read?")],
    ]),
    ("Reading the result", [
        [("Looks ready to upload", "every check passed."),
         ("Probably fine, check the notes", "the file meets the hard rules, but something like brightness could be better."),
         ("Needs fixing", "the form would likely reject it. Tap “Fix it for me”: the photo opens in Exam Photo & Signature with the same exam already chosen.")],
    ]),
    ("What it can't check", [
        "No tool can tell if the photo is recent, if your face matches your ID, or if you are wearing glasses or a cap when the form forbids it. Read the photo instructions in your official notification and make sure the photo follows them. Many forms want a photo taken within the last few months, with your face clearly visible.",
    ]),
    ("How it works", [
        "The checker measures the file itself and then analyses its pixels in your browser: the brightness of the edges tells it about the background, the spread of light and dark tells it about exposure, and the amount of fine detail tells it about focus. The exam rules come from the same presets the exam tool uses. Your photo is never uploaded.",
    ]),
], hi=[
    ("चेकर क्या-क्या जाँचता है", [
        "फ़ॉर्म की फ़ीस भरने और जमा करने से पहले यह जानना अच्छा है कि आपकी फ़ोटो पास होगी या नहीं। “फ़ोटो चेकर” आपकी फ़ाइल को वैसे ही पढ़ता है जैसे अपलोड फ़ॉर्म पढ़ता है, और वे चीज़ें भी देखता है जो फ़ॉर्म नहीं माप सकता लेकिन जाँचने वाला व्यक्ति देख लेगा।",
        [("फ़ॉर्मेट", "क्या यह JPG है, जो ज़्यादातर फ़ॉर्म माँगते हैं?"),
         ("फ़ाइल साइज़", "क्या यह फ़ॉर्म की KB रेंज के अंदर है, सिर्फ़ अधिकतम से कम ही नहीं?"),
         ("पिक्सेल और आकार", "क्या यह ठीक साइज़ की है, या कम से कम सही आकार की, ताकि साइज़ बदलने से ठीक हो जाए?"),
         ("बैकग्राउंड", "क्या यह हल्का और सादा है, जैसा फ़ॉर्म आमतौर पर माँगते हैं?"),
         ("रोशनी और फ़ोकस", "क्या फ़ोटो बहुत अंधेरी, बहुत चमकीली या धुंधली है?"),
         ("हस्ताक्षर की स्याही", "हस्ताक्षर में, क्या कागज़ सफ़ेद और स्याही पढ़ने लायक गहरी है?")],
    ]),
    ("नतीजा कैसे पढ़ें", [
        [("अपलोड के लिए तैयार लगती है", "हर जाँच पास हुई।"),
         ("शायद ठीक है, नोट देख लें", "फ़ाइल ज़रूरी नियम पूरे करती है, लेकिन रोशनी जैसी कोई चीज़ बेहतर हो सकती है।"),
         ("ठीक करना ज़रूरी है", "फ़ॉर्म शायद इसे रिजेक्ट कर देगा। “मेरे लिए ठीक करें” दबाएँ: फ़ोटो उसी परीक्षा के साथ “परीक्षा फ़ोटो और हस्ताक्षर” में खुल जाती है।")],
    ]),
    ("यह क्या नहीं जाँच सकता", [
        "कोई भी टूल यह नहीं बता सकता कि फ़ोटो हाल की है या नहीं, आपका चेहरा ID से मिलता है या नहीं, या फ़ॉर्म के मना करने पर भी आपने चश्मा या टोपी पहनी है। अपनी official notification में फ़ोटो के निर्देश पढ़ें और पक्का करें कि फ़ोटो उनके हिसाब से है। कई फ़ॉर्म पिछले कुछ महीनों में ली गई फ़ोटो माँगते हैं, जिसमें चेहरा साफ़ दिखे।",
    ]),
    ("यह कैसे काम करता है", [
        "चेकर पहले फ़ाइल को मापता है, फिर आपके ब्राउज़र में उसके पिक्सेल जाँचता है: किनारों की रोशनी से बैकग्राउंड का पता चलता है, हल्के और गहरे हिस्सों के फैलाव से रोशनी का, और बारीक डिटेल की मात्रा से फ़ोकस का। परीक्षा के नियम उन्हीं प्रीसेट से आते हैं जो परीक्षा टूल इस्तेमाल करता है। आपकी फ़ोटो कभी अपलोड नहीं होती।",
    ]),
])

GUIDES["clean-signature"] = dict(tool="signclean", en=[
    ("Why signatures need cleaning", [
        "A photo of a signature taken on a phone rarely looks like clean ink on white paper. The paper comes out grey or yellow, there is a shadow from your hand, and the ink looks faint. Forms may reject a signature that is hard to read, and a grey background also makes the file several times bigger, which matters when the limit is 10–20 KB.",
    ]),
    ("What Clean Signature does", [
        [("White paper.", "It removes shadows and the grey or yellow tint, so the background is pure white."),
         ("Dark, even ink.", "It makes the strokes dark and solid. You can keep the colour as written, or make it black or blue."),
         ("Trimmed edges.", "It cuts away the empty paper around your signature, so the signature fills the image."),
         ("Transparent option.", "Save as PNG with no background, to place your signature on a document.")],
    ]),
    ("Tips for a signature photo that cleans well", [
        ["Sign with a black or dark blue ball pen or gel pen on plain white paper. Avoid lined or coloured paper.",
         "Make the signature a little bigger than usual, about 6–8 cm wide, so the strokes stay clear after resizing.",
         "Take the photo in daylight, holding the phone straight above the paper, without flash.",
         "Check your form's rules: some ask for black ink only, or for the signature in a box of a set size."],
    ]),
    ("How it works", [
        "SaralPDF estimates the light across the paper and divides it out, which removes shadows. It then finds the best cut-off between ink and paper and smooths the edges of the strokes. The result is saved as a JPG on white, or a PNG with a transparent background. For an exact exam size, use Exam Photo & Signature, which cleans signatures the same way. Nothing is uploaded.",
    ]),
], hi=[
    ("हस्ताक्षर को साफ़ करने की ज़रूरत क्यों", [
        "फ़ोन से खींची हस्ताक्षर की फ़ोटो शायद ही कभी सफ़ेद कागज़ पर साफ़ स्याही जैसी दिखती है। कागज़ धूसर या पीला आता है, हाथ की छाया पड़ती है, और स्याही फीकी दिखती है। फ़ॉर्म मुश्किल से पढ़े जाने वाले हस्ताक्षर रिजेक्ट कर सकते हैं, और धूसर बैकग्राउंड फ़ाइल को कई गुना बड़ा भी बनाता है, जो 10–20 KB की सीमा में बहुत मायने रखता है।",
    ]),
    ("“हस्ताक्षर साफ़ करें” क्या करता है", [
        [("सफ़ेद कागज़।", "यह छाया और धूसर या पीला रंग हटाता है, ताकि बैकग्राउंड पूरा सफ़ेद हो।"),
         ("गहरी, एक जैसी स्याही।", "यह लकीरों को गहरा और ठोस बनाता है। रंग लिखे जैसा रख सकते हैं, या काला या नीला कर सकते हैं।"),
         ("कटे हुए किनारे।", "यह हस्ताक्षर के आसपास का खाली कागज़ काट देता है, ताकि हस्ताक्षर पूरी इमेज में भरा रहे।"),
         ("पारदर्शी विकल्प।", "बिना बैकग्राउंड के PNG में सेव करें, ताकि हस्ताक्षर किसी दस्तावेज़ पर लगाया जा सके।")],
    ]),
    ("ऐसी फ़ोटो के सुझाव जो अच्छे से साफ़ हो", [
        ["सादे सफ़ेद कागज़ पर काले या गहरे नीले बॉल पेन या जेल पेन से साइन करें। लाइन वाले या रंगीन कागज़ से बचें।",
         "हस्ताक्षर सामान्य से थोड़ा बड़ा करें, लगभग 6–8 cm चौड़ा, ताकि साइज़ बदलने के बाद भी लकीरें साफ़ रहें।",
         "फ़ोन को कागज़ के ठीक ऊपर सीधा पकड़कर, दिन की रोशनी में, बिना फ़्लैश के फ़ोटो लें।",
         "अपने फ़ॉर्म के नियम देखें: कुछ सिर्फ़ काली स्याही माँगते हैं, या तय साइज़ के बॉक्स में हस्ताक्षर।"],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF कागज़ पर पड़ रही रोशनी का अंदाज़ा लगाकर उसे हटाता है, जिससे छाया चली जाती है। फिर स्याही और कागज़ के बीच की सबसे सही सीमा ढूँढता है और लकीरों के किनारे चिकने करता है। नतीजा सफ़ेद पर JPG, या पारदर्शी बैकग्राउंड वाली PNG के रूप में सेव होता है। परीक्षा के ठीक साइज़ के लिए “परीक्षा फ़ोटो और हस्ताक्षर” इस्तेमाल करें, जो हस्ताक्षर को इसी तरह साफ़ करता है। कुछ भी अपलोड नहीं होता।",
    ]),
])

GUIDES["photo-name-date"] = dict(tool="namedate", en=[
    ("Which forms ask for a name and date on the photo", [
        "Some recruitment and admission forms ask for a photo with your name and the date the photo was taken printed on it. Studios used to add this strip by hand. The rule exists to show that the photo is recent and belongs to you. Name & Date on Photo adds a neat white strip with your name and date, or writes them on the photo itself.",
        "Not every form wants this. Add a name and date only when your official notification asks for it, since some forms reject photos with any text on them.",
    ]),
    ("Getting it right", [
        [("Name", "write it exactly as on your form and ID, in capital letters if the form asks."),
         ("Date", "use the day the photo was taken, not today's date if the photo is older. Pick the date format your form shows, like DD-MM-YYYY."),
         ("Position", "“White strip below” keeps your face fully visible and is what most forms show in their sample. “On the photo” writes over the bottom of the picture."),
         ("Size", "set “Keep under” to the form's KB limit, so you don't need another tool.")],
    ]),
    ("Common problems and how to fix them", [
        [("The text is too small to read.", "Crop the photo closer first, then add the strip. The text is sized to the photo's width."),
         ("The form also wants exact pixels.", "Add the name and date first, then use Exam Photo & Signature or Resize Image for the pixel size."),
         ("The name is long and wraps.", "Use the name as the form spells it; long names shrink to fit on one line.")],
    ]),
    ("How it works", [
        "SaralPDF draws your photo onto a canvas, adds the strip and the text in a clear font, and saves it as a JPG, compressing it to your KB limit if you set one. It all happens in your browser; your photo and name are never uploaded.",
    ]),
], hi=[
    ("कौन-से फ़ॉर्म फ़ोटो पर नाम और तारीख माँगते हैं", [
        "कुछ भर्ती और एडमिशन फ़ॉर्म ऐसी फ़ोटो माँगते हैं जिस पर आपका नाम और फ़ोटो खींचने की तारीख छपी हो। पहले स्टूडियो यह पट्टी हाथ से जोड़ते थे। इस नियम का मकसद यह दिखाना है कि फ़ोटो हाल की है और आपकी ही है। “फ़ोटो पर नाम और तारीख” आपके नाम और तारीख के साथ एक साफ़ सफ़ेद पट्टी जोड़ता है, या उन्हें फ़ोटो पर ही लिख देता है।",
        "हर फ़ॉर्म यह नहीं माँगता। नाम और तारीख तभी जोड़ें जब official notification में कहा गया हो, क्योंकि कुछ फ़ॉर्म किसी भी टेक्स्ट वाली फ़ोटो रिजेक्ट कर देते हैं।",
    ]),
    ("इसे सही कैसे करें", [
        [("नाम", "बिल्कुल वैसा लिखें जैसा फ़ॉर्म और ID में है, और फ़ॉर्म माँगे तो कैपिटल अक्षरों में।"),
         ("तारीख", "फ़ोटो खींचने वाले दिन की तारीख डालें, अगर फ़ोटो पुरानी है तो आज की नहीं। वही फ़ॉर्मेट चुनें जो आपका फ़ॉर्म दिखाता है, जैसे DD-MM-YYYY।"),
         ("जगह", "“नीचे सफ़ेद पट्टी” से चेहरा पूरा दिखता है, और ज़्यादातर फ़ॉर्म अपने नमूने में यही दिखाते हैं। “फ़ोटो के ऊपर” तस्वीर के निचले हिस्से पर लिखता है।"),
         ("साइज़", "“इससे कम रखें” में फ़ॉर्म की KB सीमा डालें, ताकि दूसरे टूल की ज़रूरत न पड़े।")],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("टेक्स्ट पढ़ने के लिए बहुत छोटा है।", "पहले फ़ोटो को पास से क्रॉप करें, फिर पट्टी जोड़ें। टेक्स्ट फ़ोटो की चौड़ाई के हिसाब से बनता है।"),
         ("फ़ॉर्म ठीक पिक्सेल भी माँगता है।", "पहले नाम और तारीख जोड़ें, फिर पिक्सेल साइज़ के लिए “परीक्षा फ़ोटो और हस्ताक्षर” या “इमेज का साइज़ बदलें” इस्तेमाल करें।"),
         ("नाम लंबा है और दो लाइन में जा रहा है।", "नाम वैसा ही लिखें जैसा फ़ॉर्म में है; लंबे नाम एक लाइन में आने के लिए छोटे हो जाते हैं।")],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF आपकी फ़ोटो को कैनवास पर बनाता है, पट्टी और साफ़ फ़ॉन्ट में टेक्स्ट जोड़ता है, और JPG के रूप में सेव करता है। KB सीमा दी हो तो उसी के अंदर कंप्रेस करता है। सब कुछ आपके ब्राउज़र में होता है; आपकी फ़ोटो और नाम कभी अपलोड नहीं होते।",
    ]),
])

GUIDES["join-photo-signature"] = dict(tool="joinps", en=[
    ("When you need photo and signature in one image", [
        "Most forms have separate boxes for the photo and the signature. Some, like certain state recruitment, university and bank forms, have a single box and ask for both in one image, usually the photo on top and the signature below it. Join Photo & Signature puts the two together neatly, on a white background, at the size your form allows.",
    ]),
    ("Getting it right", [
        [("Order", "add your photo first, then your signature. Drag the rows if they are the wrong way round."),
         ("Layout", "“One above the other” matches most forms. “Side by side” suits forms that show a wide box."),
         ("Space between", "a small gap keeps the two parts clearly separate, which helps the person checking it."),
         ("Size", "set “Keep under” to the form's KB limit.")],
    ]),
    ("Prepare the two parts first", [
        ["Crop the photo to a passport shape with Crop Image, and clean the signature with Clean Signature, before joining. Clean parts give a much clearer result.",
         "The signature is scaled to the photo's width, so empty paper around it makes the result needlessly tall. Clean Signature trims it.",
         "If the form gives exact pixels for the combined image, resize the result with Resize Image, keeping the aspect ratio."],
    ]),
    ("How it works", [
        "SaralPDF scales the second image to the width of the first (or to its height, side by side), places them one above the other or side by side on a white canvas, and saves a JPG, compressed to your limit if you set one. It runs in your browser, so neither your photo nor your signature is uploaded.",
    ]),
], hi=[
    ("फ़ोटो और हस्ताक्षर एक इमेज में कब चाहिए", [
        "ज़्यादातर फ़ॉर्म में फ़ोटो और हस्ताक्षर के अलग बॉक्स होते हैं। कुछ, जैसे कुछ राज्य भर्ती, यूनिवर्सिटी और बैंक फ़ॉर्म, में एक ही बॉक्स होता है और दोनों एक इमेज में माँगे जाते हैं, आमतौर पर ऊपर फ़ोटो और नीचे हस्ताक्षर। “फ़ोटो और हस्ताक्षर जोड़ें” दोनों को सफ़ेद बैकग्राउंड पर, फ़ॉर्म की अनुमति वाले साइज़ में, साफ़-सुथरे ढंग से जोड़ता है।",
    ]),
    ("इसे सही कैसे करें", [
        [("क्रम", "पहले फ़ोटो जोड़ें, फिर हस्ताक्षर। अगर उल्टे हों तो लाइनें खींचकर बदलें।"),
         ("लेआउट", "“ऊपर-नीचे” ज़्यादातर फ़ॉर्म से मेल खाता है। “अगल-बगल” उन फ़ॉर्म के लिए है जिनमें चौड़ा बॉक्स होता है।"),
         ("बीच की जगह", "थोड़ी जगह दोनों हिस्सों को साफ़ अलग रखती है, जिससे जाँचने वाले को आसानी होती है।"),
         ("साइज़", "“इससे कम रखें” में फ़ॉर्म की KB सीमा डालें।")],
    ]),
    ("पहले दोनों हिस्से तैयार करें", [
        ["जोड़ने से पहले “इमेज क्रॉप करें” से फ़ोटो को पासपोर्ट आकार में काटें, और “हस्ताक्षर साफ़ करें” से हस्ताक्षर साफ़ करें। साफ़ हिस्सों से नतीजा बहुत ज़्यादा साफ़ आता है।",
         "हस्ताक्षर को फ़ोटो की चौड़ाई तक बढ़ाया जाता है, इसलिए उसके आसपास का खाली कागज़ नतीजे को बेवजह लंबा कर देता है। “हस्ताक्षर साफ़ करें” उसे काट देता है।",
         "अगर फ़ॉर्म जुड़ी इमेज के ठीक पिक्सेल देता है, तो अनुपात बनाए रखते हुए “इमेज का साइज़ बदलें” से नतीजे का साइज़ बदलें।"],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF दूसरी इमेज को पहली की चौड़ाई (अगल-बगल में ऊँचाई) तक लाता है, दोनों को सफ़ेद कैनवास पर एक के ऊपर एक या अगल-बगल रखता है, और JPG सेव करता है, सीमा दी हो तो उसके अंदर कंप्रेस करके। यह आपके ब्राउज़र में चलता है, इसलिए न आपकी फ़ोटो अपलोड होती है, न हस्ताक्षर।",
    ]),
])
