"""Long-form help for pages built from a tool page: the size pages, the exam pages, and Delete or Rotate
PDF pages. English only (these pages have no Hindi twin). Same format as guide_text_pdf.py.
Each text is about that page alone, so the pages don't repeat one another.
"""

GUIDES = {}


def add(path, tool, sections):
    GUIDES[path] = dict(tool=tool, en=sections)


# ---------- PDF sizes ----------
add("compress-pdf-to-50kb", "pdfcompress", [
    ("What a 50 KB PDF can hold", [
        "50 KB is one of the smallest limits you will meet. It is enough for a single page of printed text in black and white, or a small document such as an ID card, a fee receipt or a one-page certificate. A full-colour A4 photo of a page will usually come out soft at this size, because there are very few bytes for each part of the page.",
    ]),
    ("How to get there without losing the text", [
        ["Start from a clean source. Crop the photo to the edges of the paper before making the PDF, so no space is spent on the table or floor.",
         "Tick black and white. For text, it is the single biggest saving, often halving the size.",
         "Upload only what the form asks for. If it wants the front of an ID card, delete the back page with Delete PDF Pages.",
         "Zoom in on the result. If small print like a roll number is hard to read, the limit is too tight for that page."],
    ]),
    ("If 50 KB is not enough", [
        "Check whether the form accepts a JPG instead. A single image under 50 KB is often sharper than a PDF of the same size. Otherwise, contact the form's helpdesk: some portals list 50 KB by mistake and accept larger files.",
    ]),
])
add("compress-pdf-to-100kb", "pdfcompress", [
    ("What fits in 100 KB", [
        "100 KB comfortably holds one or two pages of a mark sheet or certificate in black and white, or a single page in colour. It is a common limit on scholarship, admission and state recruitment portals, where every applicant uploads several documents.",
    ]),
    ("Getting a clear 100 KB file", [
        ["Pages with stamps, photos or coloured seals need more space. Keep those in colour and tick black and white only for plain text pages.",
         "A mark sheet often has a back with instructions. If the form doesn't need it, remove it: every page you drop frees space for the ones you keep.",
         "Use Enhance Quality first on dim phone photos. A white page compresses much better than a grey one."],
    ]),
    ("Checking the result", [
        "Before you upload, open the file and zoom to the smallest numbers on the page, like marks or registration numbers. If they are readable, the file will pass a human check. If not, try 150 or 200 KB if the form allows it, or ask whether the form takes the pages as separate files.",
    ]),
])
add("compress-pdf-to-200kb", "pdfcompress", [
    ("Where 200 KB limits appear", [
        "Government portals often use 200 KB for identity and address proofs, caste and income certificates, and domicile certificates. At this size a two- to four-page scan stays easy to read, and a single page can keep its colour and fine print.",
    ]),
    ("Tips for documents with photos or seals", [
        ["Certificates with a coloured emblem or a photo of the holder look best in colour. Leave black and white unticked and let SaralPDF find the quality.",
         "If you scanned on a flatbed scanner at 600 DPI, the file is far larger than needed. Compressing to 200 KB will not visibly change it on screen.",
         "Two documents in one upload box? Merge them first with Merge PDF, then compress the merged file once."],
    ]),
    ("When the form rejects a 200 KB file", [
        "Some portals count sizes in thousands of bytes, so 200 KB to them is about 195 KB here. If a file just under 200 KB is rejected, set the target to 190 KB and try again.",
    ]),
])
add("compress-pdf-to-300kb", "pdfcompress", [
    ("What 300 KB is good for", [
        "300 KB is a generous limit for a short document. It suits an experience certificate, a no-objection certificate, an offer letter, or a degree certificate with its seal, all in colour. Even a five- or six-page scan stays readable when the pages are mostly text.",
    ]),
    ("Get the best quality the limit allows", [
        ["Use Target size, not a compression level. With a target, SaralPDF stops lowering quality as soon as the file fits, so you keep as much detail as 300 KB allows.",
         "Leave black and white unticked unless the file still doesn't fit. Colour is often required for documents with official seals.",
         "If your PDF is already under 300 KB, SaralPDF keeps it as it is. There is nothing to gain from compressing it further."],
    ]),
    ("Uploading several documents at 300 KB each", [
        "Many applications ask for five or six documents, each with its own limit. Add all the PDFs together: every file is compressed separately to stay under 300 KB, and you can download them one by one or as a ZIP.",
    ]),
])
add("compress-pdf-to-500kb", "pdfcompress", [
    ("What 500 KB is good for", [
        "500 KB is enough for longer documents: a set of semester mark sheets, a service book extract, a rent agreement or a medical report of five to ten pages. Text stays sharp, and photos inside the document keep their colour.",
    ]),
    ("Keeping a long PDF under 500 KB", [
        ["Look at the page count first. Twenty scanned pages in 500 KB is tight; ten is comfortable.",
         "Blank pages and duplicate scans add size for nothing. Remove them with Delete PDF Pages before compressing.",
         "Pages photographed on a phone are often much larger than scanned ones. Enhance Quality makes them cleaner and smaller."],
    ]),
    ("Picking between 500 KB and a smaller size", [
        "If the form says “up to 500 KB”, use the full 500 KB. A larger file is easier to read for the person checking your application, and there is no benefit in sending a smaller one.",
    ]),
])
add("compress-pdf-to-1mb", "pdfcompress", [
    ("What 1 MB is good for", [
        "1 MB holds long documents with good quality: project reports, theses chapters, a full set of certificates merged into one file, or a scanned passbook. Most text-heavy PDFs of 20–30 pages fit, and shorter ones keep full colour.",
    ]),
    ("Tips for long documents", [
        ["Merge everything the form asks for into one file with Merge PDF, in the order it lists them, then compress once to 1 MB.",
         "PDFs exported from Word or Google Docs are usually already small. If yours is over 1 MB, it is probably because of large pictures inside it.",
         "For a scanned book or notes, black and white gives a much smaller file with clearer text."],
    ]),
    ("1 MB, 1000 KB or 1024 KB?", [
        "SaralPDF counts 1 MB as 1024 KB, like most computers. Some websites count 1 MB as 1000 KB. If a file a little under 1 MB is rejected, set the target to 1000 KB or 950 KB.",
    ]),
])
add("compress-pdf-to-2mb", "pdfcompress", [
    ("When you need 2 MB", [
        "2 MB is a common limit for job portals that take a full resume with certificates, for university thesis uploads, and for email services in offices that block large attachments. It also suits sending a long PDF on WhatsApp, which then opens quickly on any phone.",
    ]),
    ("Getting a big PDF down to 2 MB", [
        ["A 50 MB scan can often reach 2 MB with little visible change. The size mostly comes from scanning at a very high resolution.",
         "If a PDF contains slides or photos, check them after compressing. Photos shrink more than text.",
         "Very long documents, like a 200-page book, may need black and white to fit."],
    ]),
    ("Keep the original", [
        "Compressed pages are saved as images, so text can no longer be selected. Keep the original file for editing or printing, and send the 2 MB copy only where the limit applies.",
    ]),
])

# ---------- image sizes ----------
add("compress-image-to-10kb", "compress", [
    ("What can fit in 10 KB", [
        "10 KB is tiny: about a hundredth of a normal phone photo. It suits a signature, which is mostly white paper, or a very small thumbnail. A colour face photo can reach 10 KB only at a small pixel size, around 100–150 pixels wide, so check that your form allows that.",
    ]),
    ("How to make a signature 10 KB", [
        ["Run it through Clean Signature first. Pure white paper and dark ink compress far better than a grey phone photo.",
         "Trim the empty paper around the signature, so only the ink is left.",
         "Save as JPG. Most forms that ask for 10 KB also ask for JPG."],
    ]),
    ("If the form also has a minimum", [
        "Some forms say 10–20 KB, so a 6 KB file is rejected too. Tick “Make smaller files bigger to reach this size”, or use Exam Photo & Signature, which aims inside the range.",
    ]),
])
add("compress-image-to-20kb", "compress", [
    ("What fits in 20 KB", [
        "20 KB holds a clean signature easily, and a passport photo if it is not too large in pixels, roughly 200–250 pixels wide. It is one of the most common signature limits on exam and job forms.",
    ]),
    ("Getting a passport photo under 20 KB", [
        ["Crop close: head and shoulders only. Every bit of background takes bytes.",
         "A plain, light background compresses much better than a patterned wall or a room behind you. Remove Background can make it white.",
         "If the form also gives exact pixels, use Exam Photo & Signature to set both in one step."],
    ]),
    ("Common mistake", [
        "Compressing the same photo again and again makes it blotchy. If the result looks bad, start again from the original photo instead of the already compressed one.",
    ]),
])
add("compress-image-to-50kb", "compress", [
    ("Why 50 KB is so common", [
        "A passport-size photo at the pixel sizes forms ask for looks clear and natural at 50 KB, so many exam boards, banks and universities use it as their photo limit. You rarely need to change the pixel size to reach it.",
    ]),
    ("Getting the best 50 KB photo", [
        ["Use a recent photo taken in daylight, facing a window. Good light gives a cleaner image, and a cleaner image compresses better.",
         "Choose Max file size, not Quality. SaralPDF then finds the highest quality that fits under 50 KB.",
         "Some forms say 20–50 KB. If your result is under the minimum, tick “Make smaller files bigger to reach this size”."],
    ]),
    ("Check before you upload", [
        "Look at the KB size shown in the results, not the size your phone's gallery shows: some galleries round the number. The size SaralPDF shows is the exact file you download.",
    ]),
])
add("compress-image-to-100kb", "compress", [
    ("What 100 KB is good for", [
        "100 KB keeps photos clear for forms with a looser limit, for document photos saved as JPG, and for profile pictures on job portals. A phone photo of a one-page document stays readable at 100 KB if it is cropped to the page.",
    ]),
    ("Tips for document photos", [
        ["Crop to the edges of the paper first with Crop Image.",
         "Brighten dim photos with Enhance Quality. A white page needs far fewer bytes than a grey one.",
         "If the form wants a PDF, use Image to PDF with a 100 KB limit instead."],
    ]),
    ("Large photos", [
        "A 12-megapixel phone photo is about 4000 pixels wide, much more than any form needs. If the form doesn't mention pixels, set Max width to 1280 px: the photo looks the same on screen and reaches 100 KB at higher quality.",
    ]),
])
add("compress-image-to-200kb", "compress", [
    ("What 200 KB is good for", [
        "200 KB keeps photos sharp and detailed. It suits forms that accept larger files, documents photographed in colour, photos for an ID card printer, and images for email or a website.",
    ]),
    ("Getting a sharp 200 KB image", [
        ["Most photos reach 200 KB at high quality with only a smaller pixel size. Set Max width to 1920 px for a good balance.",
         "Screenshots with lots of text can look better as PNG, but PNG files are usually larger. Keep JPG if the form asks for it.",
         "If a form says “JPG under 200 KB”, choose JPG under Save as, even if your photo is PNG or HEIC."],
    ]),
    ("Printing", [
        "For a passport-size print, a 200 KB photo is plenty. For a large print, like A4, use the original photo instead of a compressed one.",
    ]),
])

# ---------- exam pages ----------
add("ibps-photo-signature-size", "exam", [
    ("What the IBPS form asks you to upload", [
        "IBPS applications for PO, Clerk, SO and RRB posts ask for more than a photo and signature. Recent notifications have also asked for a left thumb impression and a handwritten declaration, each with its own size. The table above covers the photo and signature; check the current notification for the others.",
    ]),
    ("Tips for IBPS photos and signatures", [
        ["Use a recent colour photo on a light background, with your face clearly visible and no cap or dark glasses.",
         "Sign on white paper with a black ink pen. IBPS notifications say signatures in capital letters are not accepted, so sign as you normally do.",
         "The same photo and signature are used on your admit card and at the exam centre, so they should look like you on exam day."],
    ]),
    ("If the upload fails", [
        "Check that the file is a JPG and its size is inside the range in the table, not only under the maximum. Then compare with the latest IBPS notification: the sizes are the same for most posts, but always follow the notification for your post.",
    ]),
])
add("ssc-signature-size", "exam", [
    ("About SSC uploads", [
        "SSC exams such as CGL, CHSL, MTS, GD and Selection Posts use the one-time registration on the SSC website. The signature you upload is used on your admit card and checked at the exam centre. SSC has changed how it takes the photo in recent years, so read the current notice for the photo step.",
    ]),
    ("Tips for the SSC signature", [
        ["Sign as you normally do, in running hand, with a dark pen on white paper.",
         "Keep the signature inside the frame with a little white space around it. Clean Signature trims and whitens it.",
         "Do not use a signature with a coloured or lined background. Make the paper pure white first."],
    ]),
    ("If the upload fails", [
        "Make sure the file is a JPG inside the KB range shown above. If the portal still refuses it, compare the size with the latest SSC notice for your exam: SSC occasionally updates its requirements.",
    ]),
])
add("neet-photo-signature-size", "exam", [
    ("About NEET uploads", [
        "The NTA's NEET form asks for a passport-size photo and a signature, and recent Information Bulletins have also asked for other images, such as a postcard-size photo and fingerprint images. The table above covers the photo and signature; read the current Information Bulletin for the rest.",
    ]),
    ("Tips for NEET photos", [
        ["Use a recent photo with a white background, your face clearly visible and no cap or dark glasses.",
         "Keep a few printed copies of the same photo. NTA has asked candidates to bring them on exam day.",
         "Sign in running hand on white paper with a black ink pen."],
    ]),
    ("If the upload fails", [
        "Check that the file is a JPG inside the KB range in the table. NTA's range is wide, so a failure usually means the format is wrong or the photo is very large. Always follow the latest NTA Information Bulletin.",
    ]),
])
add("upsc-photo-signature-size", "exam", [
    ("About UPSC uploads", [
        "UPSC uses one online application for exams such as Civil Services, NDA, CDS and ESE. Recent notifications have asked for a recent photo, in some cases taken within a few days of applying and with your name and the date printed on it. If your notification asks for that, use Name & Date on Photo before making the file here.",
    ]),
    ("Tips for UPSC photos and signatures", [
        ["Use a photo with a white background and your face covering most of it, as the notification describes.",
         "The same photo should be used across the application and at later stages. Keep the original file safe.",
         "Sign on white paper with a black ink pen. Some UPSC notifications ask for the signature three times in one image: check yours."],
    ]),
    ("If the upload fails", [
        "Check the format and the KB range in the table. UPSC is strict about photo quality, so also make sure your face is sharp and evenly lit. Always follow the notification for your exam.",
    ]),
])

# ---------- Delete and Rotate PDF pages ----------
add("delete-pdf-pages", "pdfpages", [
    ("When to delete pages from a PDF", [
        "Scanners and phone apps often add pages you don't want: the blank back of every sheet, a test scan, or the same page twice. Forms also often want just one document out of a combined file. Deleting those pages makes the PDF shorter, smaller and easier for the person checking it.",
        ["Remove blank pages from a two-sided scan",
         "Take out an old page and keep the rest of a document",
         "Drop instruction pages from a downloaded form before uploading it"],
    ]),
    ("Tips", [
        ["Use the Odd or Even buttons to select every other page in one tap, which is quick for removing blank backs.",
         "To keep only one or two pages out of many, choose Keep pages instead: it is fewer taps.",
         "Deleting pages also makes the file smaller. If it still exceeds the form's limit, use Compress PDF afterwards."],
    ]),
    ("What stays the same", [
        "The pages you keep are copied exactly, so text stays sharp and searchable, and the file is not compressed. Your PDF is handled in your browser and never uploaded.",
    ]),
])
add("rotate-pdf", "pdfpages", [
    ("When pages need rotating", [
        "Pages come out sideways or upside down when a document is scanned in the wrong direction, when a phone guesses the orientation wrongly, or when landscape pages like tables sit inside a portrait document. A form checker may reject a document that has to be turned to read.",
        ["Fix an upside-down scan of a certificate",
         "Turn landscape pages, like mark sheets or tables, so they read the right way",
         "Straighten a PDF made from phone photos taken at different angles"],
    ]),
    ("Tips", [
        ["The page pictures show the result before you save, so you can check every page.",
         "90° right turns a page clockwise. If you are not sure, try it: the preview updates straight away.",
         "If pages need different turns, rotate one set, save, then add the new PDF and rotate the others."],
    ]),
    ("No loss of quality", [
        "Rotation is saved as a page setting that every PDF reader follows. Nothing is redrawn, so text stays sharp and searchable and the file size stays the same. It all happens in your browser.",
    ]),
])
