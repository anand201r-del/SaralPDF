"""Long-form help for the PDF tool pages, in English and Hindi. Rendered by tools/gen_tool_guides.py.

Each page is a list of sections: (heading, [blocks]). A block is a paragraph (str) or a list (list of
items). An item is a str, or (bold lead, rest) for a "problem: fix" line.
"""

GUIDES = {}

GUIDES["compress-pdf"] = dict(tool="pdfcompress", en=[
    ("When you need to compress a PDF", [
        "Most upload forms put a limit on file size. A government job portal may ask for certificates under 300 KB, a university for a mark sheet under 1 MB, and many email services stop at 20–25 MB. A PDF made from phone photos or a scanner is often 5–20 MB, because every page is stored as a large, detailed picture. Compressing makes that picture smaller while keeping the page readable.",
        ["Uploading mark sheets, caste or income certificates and ID proofs to online forms",
         "Sending a scanned agreement or report by email or WhatsApp",
         "Saving space when you keep many scanned documents on your phone"],
    ]),
    ("Common problems and how to fix them", [
        [("The file is still too big.", "Tick “Convert to black and white”. Grey or colour scans shrink a lot more in black and white, and text often looks cleaner. You can also remove pages the form doesn't need with Split PDF before compressing."),
         ("The text looks blurry.", "Your limit is too small for the number of pages. Use the biggest size the form allows, or split a long PDF into two uploads if the form accepts that."),
         ("The file got bigger, or did not change.", "Some PDFs are already well compressed, like files made in Word. SaralPDF keeps your original when its version would not be smaller, so you never lose quality for nothing."),
         ("It says the PDF is password-protected.", "Open it in the app that made it, save a copy without the password, and add that copy.")],
    ]),
    ("Tips for the best result", [
        ["Pick “Target size” and type the exact limit from the form. If a form says 1 MB and still rejects the file, try 1000 KB: some sites count 1 MB as 1,000,000 bytes.",
         "Scan or photograph pages in daylight, flat on a table. Shadows and grey paper take up space. Enhance Quality can clean them first.",
         "Check the new size shown in the results before you upload, and open the file once to make sure every page is readable."],
    ]),
    ("How it works", [
        "SaralPDF draws each page as an image and saves it again as a JPG at a sensible resolution. With a target size, it starts at high quality and steps down only as far as needed to fit, so you get the sharpest file under your limit. Because pages become images, text can no longer be selected or searched afterwards. That is fine for uploads, but keep your original if you need to copy text later.",
        "Everything happens in your browser. Your PDF is not uploaded to any server, which matters for documents like Aadhaar, PAN or bank statements.",
    ]),
], hi=[
    ("PDF कंप्रेस करने की ज़रूरत कब पड़ती है", [
        "ज़्यादातर अपलोड फ़ॉर्म फ़ाइल साइज़ की सीमा रखते हैं। सरकारी नौकरी का पोर्टल सर्टिफ़िकेट 300 KB से कम माँग सकता है, यूनिवर्सिटी मार्कशीट 1 MB से कम, और कई ईमेल सेवाएँ 20–25 MB पर रुक जाती हैं। फ़ोन की फ़ोटो या स्कैनर से बनी PDF अक्सर 5–20 MB की होती है, क्योंकि हर पेज एक बड़ी, बारीक तस्वीर की तरह सेव होता है। कंप्रेस करने से यह तस्वीर छोटी हो जाती है और पेज पढ़ने लायक बना रहता है।",
        ["ऑनलाइन फ़ॉर्म में मार्कशीट, जाति या आय प्रमाण पत्र और ID प्रूफ़ अपलोड करना",
         "स्कैन किया एग्रीमेंट या रिपोर्ट ईमेल या WhatsApp से भेजना",
         "फ़ोन में बहुत सारे स्कैन दस्तावेज़ रखते समय जगह बचाना"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("फ़ाइल अब भी बहुत बड़ी है।", "“ब्लैक एंड व्हाइट करें” चुनें। धूसर या रंगीन स्कैन ब्लैक एंड व्हाइट में बहुत ज़्यादा छोटे होते हैं, और टेक्स्ट अक्सर ज़्यादा साफ़ दिखता है। कंप्रेस करने से पहले “PDF के पेज अलग करें” से वे पेज भी हटा सकते हैं जिनकी फ़ॉर्म को ज़रूरत नहीं।"),
         ("टेक्स्ट धुंधला दिखता है।", "पेजों की संख्या के हिसाब से आपकी सीमा बहुत छोटी है। फ़ॉर्म जितना बड़ा साइज़ अनुमति दे, वही चुनें, या फ़ॉर्म अनुमति दे तो लंबी PDF को दो हिस्सों में अपलोड करें।"),
         ("फ़ाइल बड़ी हो गई, या नहीं बदली।", "कुछ PDF पहले से अच्छी तरह कंप्रेस होती हैं, जैसे Word से बनी फ़ाइलें। ऐसे में SaralPDF आपकी असली फ़ाइल ही रखता है, ताकि बेवजह क्वालिटी न घटे।"),
         ("लिखा आता है कि PDF पर पासवर्ड है।", "PDF को उसी ऐप में खोलें जिससे वह बनी थी, बिना पासवर्ड की कॉपी सेव करें, और वह कॉपी जोड़ें।")],
    ]),
    ("अच्छे नतीजे के लिए सुझाव", [
        ["“टारगेट साइज़” चुनें और फ़ॉर्म में लिखी सीमा ठीक वैसी ही डालें। अगर फ़ॉर्म में 1 MB लिखा है और फिर भी फ़ाइल नहीं लेता, तो 1000 KB आज़माएँ: कुछ साइट 1 MB को 10,00,000 बाइट गिनती हैं।",
         "पेज को दिन की रोशनी में, मेज़ पर सीधा रखकर स्कैन करें या फ़ोटो लें। छाया और धूसर कागज़ जगह घेरते हैं। “क्वालिटी सुधारें” पहले इन्हें साफ़ कर सकता है।",
         "अपलोड से पहले नतीजों में नया साइज़ देखें, और फ़ाइल एक बार खोलकर जाँच लें कि हर पेज पढ़ा जा रहा है।"],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF हर पेज को इमेज की तरह बनाता है और उसे सही रेज़ोल्यूशन पर JPG के रूप में दोबारा सेव करता है। टारगेट साइज़ देने पर यह ऊँची क्वालिटी से शुरू करता है और सिर्फ़ उतना ही घटाता है जितना सीमा में आने के लिए ज़रूरी हो, ताकि आपको सीमा के अंदर सबसे साफ़ फ़ाइल मिले। पेज इमेज बन जाते हैं, इसलिए बाद में टेक्स्ट चुना या खोजा नहीं जा सकता। अपलोड के लिए यह ठीक है, लेकिन अगर बाद में टेक्स्ट कॉपी करना हो तो असली फ़ाइल संभालकर रखें।",
        "सब कुछ आपके ब्राउज़र में होता है। आपकी PDF किसी सर्वर पर अपलोड नहीं होती, जो आधार, PAN या बैंक स्टेटमेंट जैसे दस्तावेज़ों के लिए ज़रूरी है।",
    ]),
])

GUIDES["merge-pdf"] = dict(tool="merge", en=[
    ("When you need to merge PDFs", [
        "Many forms have one upload box but ask for several documents: all your mark sheets, or an application form with its supporting papers. Merging puts them into one PDF, in the order the form asks for, so the person checking your application sees everything in one place.",
        ["Class 10 and 12 mark sheets and a degree certificate as one “educational qualifications” file",
         "An application form followed by ID proof, address proof and photos",
         "Several pages scanned one at a time, joined back into a single document"],
    ]),
    ("Common problems and how to fix them", [
        [("The pages are in the wrong order.", "Drag the files in the list, or use the arrows, before you tap Merge PDFs. Pages are joined top to bottom, in exactly the order shown."),
         ("The merged file is too big for the form.", "Run the merged PDF through Compress PDF and set the form's limit. Merging first and compressing once gives a better result than compressing every file separately."),
         ("One of my documents is a photo, not a PDF.", "Turn photos into a PDF with Image to PDF first, then merge it with the others."),
         ("A file was skipped as password-protected.", "Save a copy without the password from the app that made it, then add the copy.")],
    ]),
    ("Tips for the best result", [
        ["Name the output clearly, like “Ravi-Kumar-certificates.pdf”, so it is easy to find later and looks tidy to the person receiving it.",
         "Put the most important document first. Reviewers often look at the first page and skim the rest.",
         "If a page is upside down or has blank pages, fix it with Split PDF before merging: it can rotate and delete pages."],
    ]),
    ("How it works", [
        "SaralPDF copies the pages of each PDF into a new file as they are. Nothing is redrawn or compressed, so text stays sharp and searchable, and the file size is about the total of the files you added.",
        "The whole merge runs in your browser, so your documents never leave your phone or computer. It works offline too, once the page has loaded.",
    ]),
], hi=[
    ("PDF जोड़ने की ज़रूरत कब पड़ती है", [
        "कई फ़ॉर्म में अपलोड का एक ही बॉक्स होता है, लेकिन कई दस्तावेज़ माँगे जाते हैं: आपकी सारी मार्कशीट, या आवेदन पत्र और उसके साथ के कागज़। जोड़ने से ये सब फ़ॉर्म के माँगे क्रम में एक PDF में आ जाते हैं, ताकि आवेदन जाँचने वाले को सब कुछ एक जगह दिखे।",
        ["10वीं और 12वीं की मार्कशीट और डिग्री सर्टिफ़िकेट को “शैक्षिक योग्यता” की एक फ़ाइल में",
         "आवेदन पत्र, उसके बाद ID प्रूफ़, पते का प्रूफ़ और फ़ोटो",
         "एक-एक करके स्कैन किए पेजों को वापस एक दस्तावेज़ में"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("पेज गलत क्रम में हैं।", "“PDF जोड़ें” दबाने से पहले लिस्ट में फ़ाइलों को खींचकर या तीर से ऊपर-नीचे करें। पेज ऊपर से नीचे, ठीक दिखाए गए क्रम में जुड़ते हैं।"),
         ("जुड़ी हुई फ़ाइल फ़ॉर्म के लिए बहुत बड़ी है।", "जुड़ी PDF को “PDF छोटा करें” में डालें और फ़ॉर्म की सीमा सेट करें। हर फ़ाइल को अलग-अलग कंप्रेस करने के बजाय पहले जोड़कर एक बार कंप्रेस करने से बेहतर नतीजा मिलता है।"),
         ("मेरा एक दस्तावेज़ PDF नहीं, फ़ोटो है।", "पहले “इमेज से PDF” से फ़ोटो की PDF बनाएँ, फिर उसे बाकी फ़ाइलों के साथ जोड़ें।"),
         ("एक फ़ाइल पासवर्ड की वजह से छूट गई।", "जिस ऐप से फ़ाइल बनी थी, उससे बिना पासवर्ड की कॉपी सेव करें और वह कॉपी जोड़ें।")],
    ]),
    ("अच्छे नतीजे के लिए सुझाव", [
        ["फ़ाइल का नाम साफ़ रखें, जैसे “Ravi-Kumar-certificates.pdf”, ताकि बाद में ढूँढना आसान हो और पाने वाले को फ़ाइल व्यवस्थित लगे।",
         "सबसे ज़रूरी दस्तावेज़ सबसे पहले रखें। जाँचने वाले अक्सर पहला पेज ध्यान से देखते हैं और बाकी जल्दी से।",
         "अगर कोई पेज उल्टा है या खाली पेज हैं, तो जोड़ने से पहले “PDF के पेज अलग करें” से ठीक करें: उसमें पेज घुमाए और हटाए जा सकते हैं।"],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF हर PDF के पेज जैसे हैं वैसे ही नई फ़ाइल में कॉपी करता है। कुछ भी दोबारा नहीं बनता या कंप्रेस नहीं होता, इसलिए टेक्स्ट साफ़ और खोजने लायक रहता है, और फ़ाइल का साइज़ लगभग जोड़ी गई फ़ाइलों के कुल साइज़ जितना होता है।",
        "पूरा काम आपके ब्राउज़र में होता है, इसलिए आपके दस्तावेज़ फ़ोन या कंप्यूटर से बाहर नहीं जाते। पेज एक बार खुलने के बाद यह बिना इंटरनेट के भी चलता है।",
    ]),
])

GUIDES["image-to-pdf"] = dict(tool="img2pdf", en=[
    ("When you need to turn images into a PDF", [
        "Forms often ask for documents “in PDF format only”, but most of us have them as photos on the phone. Image to PDF puts one or more photos into a proper PDF, one photo per page, sized like a real A4 sheet so it prints and reads well.",
        ["Photos of a certificate, marksheet or ID card that a form wants as a PDF",
         "Several pages of a document photographed one by one, joined into one file",
         "Screenshots or receipts you want to share as a single document"],
    ]),
    ("Common problems and how to fix them", [
        [("The PDF is too big to upload.", "Type the form's limit in “Max PDF size”. SaralPDF then compresses the images until the PDF fits, keeping them as sharp as possible."),
         ("The pages look dark or have shadows.", "Run the photos through Enhance Quality first, choosing Document. It brightens the paper and removes shadows, and the PDF also gets smaller."),
         ("Pages are in the wrong order.", "Drag the files in the list before you tap Create PDF. The first file becomes page 1."),
         ("An iPhone photo won't open.", "HEIC photos from iPhones are converted automatically. If one still fails, open it and take a screenshot, or use Convert Image first.")],
    ]),
    ("Tips for the best result", [
        ["Photograph each page from straight above, in daylight, with the whole page in view. Crop Image can trim the table or floor around it.",
         "Use “A4” for documents and “Same as image” for photos you want to keep at their own shape.",
         "Choose a small margin if the document will be printed, so nothing is cut off at the edges."],
    ]),
    ("How it works", [
        "Each image is placed on its own page, scaled to fit inside the margin without stretching. With Auto orientation, wide images get landscape pages and tall ones portrait. When you set a maximum size, SaralPDF lowers the JPG quality step by step, and the pixel size only if needed, until the whole PDF fits.",
        "Your photos are processed in your browser and never uploaded, so it is safe for ID cards and certificates.",
    ]),
], hi=[
    ("फ़ोटो से PDF बनाने की ज़रूरत कब पड़ती है", [
        "फ़ॉर्म अक्सर दस्तावेज़ “सिर्फ़ PDF में” माँगते हैं, लेकिन हम में से ज़्यादातर के पास वे फ़ोन में फ़ोटो के रूप में होते हैं। “इमेज से PDF” एक या कई फ़ोटो को सही PDF में डालता है, हर पेज पर एक फ़ोटो, असली A4 शीट के साइज़ में, ताकि प्रिंट और पढ़ना दोनों ठीक रहें।",
        ["सर्टिफ़िकेट, मार्कशीट या ID कार्ड की फ़ोटो, जो फ़ॉर्म PDF में माँगता है",
         "किसी दस्तावेज़ के एक-एक करके खींचे गए पेज, एक फ़ाइल में",
         "स्क्रीनशॉट या रसीदें, जिन्हें एक दस्तावेज़ की तरह भेजना है"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("PDF अपलोड के लिए बहुत बड़ी है।", "“PDF का अधिकतम साइज़” में फ़ॉर्म की सीमा डालें। तब SaralPDF इमेज को तब तक कंप्रेस करता है जब तक PDF सीमा में न आ जाए, और उन्हें जितना हो सके साफ़ रखता है।"),
         ("पेज अंधेरे हैं या उन पर छाया है।", "पहले फ़ोटो को “क्वालिटी सुधारें” में “डॉक्यूमेंट” चुनकर डालें। इससे कागज़ चमकदार होता है, छाया हटती है, और PDF भी छोटी बनती है।"),
         ("पेज गलत क्रम में हैं।", "“PDF बनाएँ” दबाने से पहले लिस्ट में फ़ाइलें खींचकर क्रम बदलें। पहली फ़ाइल पेज 1 बनती है।"),
         ("iPhone की फ़ोटो नहीं खुल रही।", "iPhone की HEIC फ़ोटो अपने-आप बदल जाती हैं। अगर फिर भी कोई न खुले, तो उसे खोलकर स्क्रीनशॉट लें, या पहले “इमेज फ़ॉर्मेट बदलें” इस्तेमाल करें।")],
    ]),
    ("अच्छे नतीजे के लिए सुझाव", [
        ["हर पेज की फ़ोटो ठीक ऊपर से, दिन की रोशनी में, पूरा पेज दिखाते हुए लें। “इमेज क्रॉप करें” आसपास की मेज़ या ज़मीन काट सकता है।",
         "दस्तावेज़ों के लिए “A4” चुनें, और जिन फ़ोटो को उनके अपने आकार में रखना है उनके लिए “इमेज जितना”।",
         "अगर दस्तावेज़ प्रिंट होगा तो छोटा मार्जिन चुनें, ताकि किनारों पर कुछ न कटे।"],
    ]),
    ("यह कैसे काम करता है", [
        "हर इमेज अपने अलग पेज पर रखी जाती है, मार्जिन के अंदर फ़िट, बिना खिंचे। “ऑटो” दिशा में चौड़ी इमेज को आड़ा पेज और लंबी इमेज को खड़ा पेज मिलता है। अधिकतम साइज़ देने पर SaralPDF पहले JPG क्वालिटी धीरे-धीरे घटाता है, और ज़रूरत हो तभी पिक्सेल साइज़, जब तक पूरी PDF सीमा में न आ जाए।",
        "आपकी फ़ोटो ब्राउज़र में ही बदलती हैं और कभी अपलोड नहीं होतीं, इसलिए यह ID कार्ड और सर्टिफ़िकेट के लिए सुरक्षित है।",
    ]),
])

GUIDES["pdf-to-image"] = dict(tool="pdf2img", en=[
    ("When you need to turn a PDF into images", [
        "Some forms accept only JPG uploads, even for documents that you have as a PDF, like an admit card, a caste certificate or a bank passbook page. Others need a single page of a longer PDF as a picture. PDF to Image saves each page as its own JPG or PNG file.",
        ["A form that asks for a certificate “in JPG format” when you have it as a PDF",
         "Sharing one page of a document on WhatsApp, where images open faster than PDFs",
         "Using a page of a PDF in a presentation or a poster"],
    ]),
    ("Common problems and how to fix them", [
        [("The JPG is too big for the form.", "Choose 150 DPI instead of 300, then run the image through Compress Image with the form's KB limit."),
         ("The text looks fuzzy.", "Choose 300 DPI. It makes larger images with sharper text, which suits printing or zooming in."),
         ("I only need one page.", "Type the page number in Pages, like 2, or a range like 1-3. Leave it empty to convert every page."),
         ("How do I save all the pages at once?", "Tap “Download all (ZIP)”. Every image comes in one ZIP file, so you don't have to save them one by one. On a phone, open the ZIP from your Downloads folder to see the images.")],
    ]),
    ("Choosing between JPG and PNG", [
        ["JPG gives small files and suits almost every upload form. Pick it for scans and photos.",
         "PNG keeps every pixel exactly, which suits pages with thin lines, tables or small text, but the files are larger.",
         "72 DPI is for viewing on a screen, 150 DPI is a good middle, and 300 DPI is print quality."],
    ]),
    ("How it works", [
        "SaralPDF draws each page in your browser using the same engine Firefox uses to show PDFs, at the resolution you choose, and saves it as an image. A 300 DPI A4 page becomes about 2480 × 3508 pixels.",
        "Your PDF is never uploaded. That is important for documents with your name, roll number or bank details.",
    ]),
], hi=[
    ("PDF को इमेज में बदलने की ज़रूरत कब पड़ती है", [
        "कुछ फ़ॉर्म सिर्फ़ JPG अपलोड लेते हैं, उन दस्तावेज़ों के लिए भी जो आपके पास PDF में हैं, जैसे एडमिट कार्ड, जाति प्रमाण पत्र या बैंक पासबुक का पेज। कुछ को लंबी PDF का एक ही पेज तस्वीर के रूप में चाहिए। “PDF से इमेज” हर पेज को उसकी अपनी JPG या PNG फ़ाइल में सेव करता है।",
        ["ऐसा फ़ॉर्म जो सर्टिफ़िकेट “JPG फ़ॉर्मेट में” माँगता है, जबकि आपके पास वह PDF में है",
         "दस्तावेज़ का एक पेज WhatsApp पर भेजना, जहाँ इमेज PDF से जल्दी खुलती है",
         "PDF के किसी पेज को प्रेज़ेंटेशन या पोस्टर में इस्तेमाल करना"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("JPG फ़ॉर्म के लिए बहुत बड़ी है।", "300 की जगह 150 DPI चुनें, फिर इमेज को “इमेज छोटी करें” में फ़ॉर्म की KB सीमा के साथ डालें।"),
         ("टेक्स्ट धुंधला दिखता है।", "300 DPI चुनें। इससे बड़ी इमेज और ज़्यादा साफ़ टेक्स्ट मिलता है, जो प्रिंट या ज़ूम के लिए ठीक है।"),
         ("मुझे सिर्फ़ एक पेज चाहिए।", "“पेज” में पेज नंबर डालें, जैसे 2, या रेंज जैसे 1-3। हर पेज बदलने के लिए इसे खाली छोड़ दें।"),
         ("सारे पेज एक साथ कैसे सेव करें?", "“सभी डाउनलोड करें (ZIP)” दबाएँ। सारी इमेज एक ZIP फ़ाइल में आती हैं, ताकि आपको एक-एक करके सेव न करना पड़े। फ़ोन पर इमेज देखने के लिए ZIP को Downloads फ़ोल्डर से खोलें।")],
    ]),
    ("JPG और PNG में से क्या चुनें", [
        ["JPG छोटी फ़ाइल देता है और लगभग हर अपलोड फ़ॉर्म में चलता है। स्कैन और फ़ोटो के लिए यही चुनें।",
         "PNG हर पिक्सेल को बिल्कुल वैसा रखता है, जो पतली लाइनों, टेबल या छोटे टेक्स्ट वाले पेजों के लिए ठीक है, लेकिन फ़ाइलें बड़ी होती हैं।",
         "72 DPI स्क्रीन पर देखने के लिए है, 150 DPI बीच का अच्छा विकल्प है, और 300 DPI प्रिंट क्वालिटी है।"],
    ]),
    ("यह कैसे काम करता है", [
        "SaralPDF हर पेज को आपके ब्राउज़र में, उसी इंजन से बनाता है जिससे Firefox PDF दिखाता है, आपके चुने रेज़ोल्यूशन पर, और उसे इमेज के रूप में सेव करता है। 300 DPI पर A4 पेज लगभग 2480 × 3508 पिक्सेल का बनता है।",
        "आपकी PDF कभी अपलोड नहीं होती। नाम, रोल नंबर या बैंक की जानकारी वाले दस्तावेज़ों के लिए यह ज़रूरी है।",
    ]),
])

GUIDES["split-pdf"] = dict(tool="pdfpages", en=[
    ("What you can do with Split PDF", [
        "A scanned PDF often has more than the form needs: blank backs of pages, a cover sheet, or pages scanned sideways. Split PDF lets you see every page and decide what to keep, delete or turn the right way up, then save a clean copy.",
        ["Keep only the pages a form asks for, like the first page of a certificate",
         "Delete blank or duplicate pages from a scan",
         "Rotate pages that were scanned sideways or upside down",
         "Save every page as its own PDF, for forms with a separate box per document"],
    ]),
    ("Common problems and how to fix them", [
        [("I can't tell which page is which.", "Every page is shown as a thumbnail. Tap the pages to select them, or type numbers like 1, 3-5."),
         ("Only some pages are upside down.", "Choose Rotate and select just those pages. The others stay as they are."),
         ("The new file is still too big.", "Removing pages already makes it smaller. If it still doesn't fit, run it through Compress PDF with the form's limit."),
         ("I need the pages in a different order.", "Save each page as a separate PDF, then join them in the order you want with Merge PDF.")],
    ]),
    ("Tips", [
        ["Use the Odd and Even buttons to pick every other page, which is handy when a scanner added a blank back to each sheet.",
         "Check the page count in the result before uploading, so no required page is missing.",
         "Keep the original file until the form is submitted, in case you need a page back."],
    ]),
    ("How it works", [
        "Pages are copied into the new PDF exactly as they are, so text stays sharp and searchable and nothing is compressed. Rotation is saved as a page setting, which every PDF reader understands, so quality never drops.",
        "It all happens in your browser. Your PDF is not uploaded anywhere.",
    ]),
], hi=[
    ("“PDF के पेज अलग करें” से क्या-क्या कर सकते हैं", [
        "स्कैन की गई PDF में अक्सर फ़ॉर्म की ज़रूरत से ज़्यादा होता है: पेजों का खाली पिछला हिस्सा, कवर पेज, या आड़े स्कैन हुए पेज। “PDF के पेज अलग करें” से आप हर पेज देखकर तय कर सकते हैं कि क्या रखना है, क्या हटाना है और किसे सीधा घुमाना है, फिर साफ़ कॉपी सेव करें।",
        ["सिर्फ़ वे पेज रखें जो फ़ॉर्म माँगता है, जैसे सर्टिफ़िकेट का पहला पेज",
         "स्कैन से खाली या दोहराए गए पेज हटाएँ",
         "आड़े या उल्टे स्कैन हुए पेज घुमाएँ",
         "हर पेज को अलग PDF में सेव करें, उन फ़ॉर्म के लिए जिनमें हर दस्तावेज़ का अलग बॉक्स है"],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("समझ नहीं आता कौन-सा पेज कौन-सा है।", "हर पेज छोटी तस्वीर के रूप में दिखता है। पेज चुनने के लिए उन पर टैप करें, या नंबर लिखें जैसे 1, 3-5।"),
         ("सिर्फ़ कुछ पेज उल्टे हैं।", "“घुमाएँ” चुनें और सिर्फ़ वही पेज चुनें। बाकी पेज जैसे हैं वैसे रहते हैं।"),
         ("नई फ़ाइल अब भी बहुत बड़ी है।", "पेज हटाने से फ़ाइल पहले ही छोटी हो जाती है। फिर भी सीमा में न आए, तो उसे “PDF छोटा करें” में फ़ॉर्म की सीमा के साथ डालें।"),
         ("मुझे पेज दूसरे क्रम में चाहिए।", "हर पेज को अलग PDF में सेव करें, फिर “PDF जोड़ें” से अपने क्रम में जोड़ें।")],
    ]),
    ("सुझाव", [
        ["एक छोड़कर एक पेज चुनने के लिए “विषम” और “सम” बटन इस्तेमाल करें। यह तब काम आता है जब स्कैनर ने हर शीट के पीछे खाली पेज जोड़ दिया हो।",
         "अपलोड से पहले नतीजे में पेजों की संख्या देख लें, ताकि कोई ज़रूरी पेज न छूटे।",
         "फ़ॉर्म जमा होने तक असली फ़ाइल रखें, ताकि ज़रूरत पड़ने पर कोई पेज वापस मिल सके।"],
    ]),
    ("यह कैसे काम करता है", [
        "पेज नई PDF में बिल्कुल वैसे ही कॉपी होते हैं, इसलिए टेक्स्ट साफ़ और खोजने लायक रहता है और कुछ भी कंप्रेस नहीं होता। घुमाना पेज की सेटिंग के रूप में सेव होता है, जिसे हर PDF रीडर समझता है, इसलिए क्वालिटी कभी नहीं घटती।",
        "सब कुछ आपके ब्राउज़र में होता है। आपकी PDF कहीं अपलोड नहीं होती।",
    ]),
])

GUIDES["enhance"] = dict(tool="enhance", en=[
    ("When to use Enhance Quality", [
        "Phone photos of documents are often grey, dim or shadowed by your hand, and scans can come out faded. Forms reject unreadable documents, and dark pages also make files much bigger. Enhance Quality makes the paper white, the writing dark, and photos brighter and clearer.",
        ["Photos of certificates or notes taken indoors, with a yellow or grey tint",
         "A shadow across the page from your phone or hand",
         "Faded old documents or light pencil writing",
         "Dull, flat-looking photos that need a little more brightness and colour"],
    ]),
    ("Photo or Document: which to choose", [
        [("Document", "for paper with writing or print. It evens out the lighting across the page, removes shadows and turns the paper white. Pick Black and white for the sharpest text and smallest files, or Keep colour if there are stamps or a coloured signature."),
         ("Photo", "for people and places. It stretches the brightness range, adds a little colour and sharpens detail, without the strong cleaning used for documents."),
         ("Auto", "treats PDFs as documents and images as photos.")],
    ]),
    ("Common problems and how to fix them", [
        [("The result looks too harsh.", "Choose Gentle strength. Strong is best for very faded or dark pages."),
         ("Stamps or a blue signature disappeared.", "Use Keep colour instead of Black and white."),
         ("The enhanced PDF is large.", "Choose 150 DPI for the pages, or run the result through Compress PDF.")],
    ]),
    ("How it works", [
        "For documents, SaralPDF first estimates how the light falls across the paper and divides it out, which is what removes shadows. It then sets the darkest and lightest parts to black and white and sharpens the edges of letters. Black and white mode picks the best cut-off between ink and paper for each page. PDF pages are drawn as images to do this, so text can't be selected afterwards.",
        "Everything runs in your browser and nothing is uploaded.",
    ]),
], hi=[
    ("“क्वालिटी सुधारें” कब इस्तेमाल करें", [
        "दस्तावेज़ों की फ़ोन फ़ोटो अक्सर धूसर, कम रोशनी वाली या हाथ की छाया वाली होती हैं, और स्कैन फीके आ सकते हैं। फ़ॉर्म न पढ़े जा सकने वाले दस्तावेज़ लौटा देते हैं, और अंधेरे पेज फ़ाइल को बहुत बड़ा भी बनाते हैं। “क्वालिटी सुधारें” कागज़ को सफ़ेद, लिखावट को गहरा, और फ़ोटो को ज़्यादा चमकदार और साफ़ बनाता है।",
        ["कमरे के अंदर खींची सर्टिफ़िकेट या नोट्स की फ़ोटो, जिन पर पीला या धूसर रंग है",
         "पेज पर फ़ोन या हाथ की छाया",
         "पुराने फीके दस्तावेज़ या हल्की पेंसिल की लिखावट",
         "फीकी फ़ोटो, जिन्हें थोड़ी और रोशनी और रंग चाहिए"],
    ]),
    ("फ़ोटो या दस्तावेज़: क्या चुनें", [
        [("डॉक्यूमेंट", "लिखे या छपे कागज़ के लिए। यह पूरे पेज की रोशनी बराबर करता है, छाया हटाता है और कागज़ को सफ़ेद करता है। सबसे साफ़ टेक्स्ट और सबसे छोटी फ़ाइल के लिए “ब्लैक एंड व्हाइट” चुनें, या मुहर या रंगीन हस्ताक्षर हो तो “रंग रखें”।"),
         ("फ़ोटो", "लोगों और जगहों के लिए। यह रोशनी की रेंज फैलाता है, थोड़ा रंग जोड़ता है और बारीकियाँ साफ़ करता है, दस्तावेज़ वाली तेज़ सफ़ाई के बिना।"),
         ("ऑटो", "PDF को डॉक्यूमेंट और इमेज को फ़ोटो मानता है।")],
    ]),
    ("आम दिक्कतें और उनका हल", [
        [("नतीजा बहुत तीखा दिखता है।", "“हल्का” स्तर चुनें। “ज़्यादा” बहुत फीके या अंधेरे पेजों के लिए सबसे अच्छा है।"),
         ("मुहर या नीले हस्ताक्षर गायब हो गए।", "“ब्लैक एंड व्हाइट” की जगह “रंग रखें” चुनें।"),
         ("सुधारी गई PDF बड़ी है।", "पेजों के लिए 150 DPI चुनें, या नतीजे को “PDF छोटा करें” में डालें।")],
    ]),
    ("यह कैसे काम करता है", [
        "दस्तावेज़ों के लिए SaralPDF पहले अंदाज़ा लगाता है कि कागज़ पर रोशनी कैसे पड़ रही है और उसे हटा देता है, इसी से छाया जाती है। फिर सबसे गहरे और सबसे हल्के हिस्सों को काला और सफ़ेद करता है और अक्षरों के किनारे साफ़ करता है। “ब्लैक एंड व्हाइट” मोड हर पेज के लिए स्याही और कागज़ के बीच की सबसे सही सीमा चुनता है। इसके लिए PDF पेज इमेज के रूप में बनते हैं, इसलिए बाद में टेक्स्ट चुना नहीं जा सकता।",
        "सब कुछ आपके ब्राउज़र में चलता है और कुछ भी अपलोड नहीं होता।",
    ]),
])
