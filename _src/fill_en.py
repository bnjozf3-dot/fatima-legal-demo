import json, os

ROOT = "/downloads/ft-legal"
EN = {
"المكتب · دبي": "The office · Dubai",
"مكتب استشارات قانونية في دبي.": "A legal consultancy in Dubai.",
"للشركات والأفراد، من قراءة عقد إلى تسوية نزاع.": "For companies and individuals, from reading a contract to settling a dispute.",
"ثلاثة أبواب": "Three doors",
"عقود وتوكيلات وتصديق قنصلي، كخدمة منفصلة عن إعداد الوثائق.": "Contracts, powers of attorney and consular attestation, as a service separate from document drafting.",
"مستشارون قانونيون للشركات والأفراد، بلا وعود بنتيجة.": "Legal consultants for companies and individuals, with no promises about outcomes.",
"سبعة أنشطة.": "Seven activities.",
"الاستشارات العامة والمشورة القانونية": "General consultations and legal advice",
"استشارات قانونية وخدمات للشركات": "Legal consultancy; corporate services",
"الأنشطة كاملة": "All activities",
"من تعمل معه.": "Who you work with.",
"صور الفريق تُضاف عند وصول الصور من المكتب.": "Team photos will be added when the office sends them.",
"اجتماع عمل حول طاولة في مكتب": "Business meeting around an office table",
"مصافحة فوق مكتب بين مستندات": "Handshake over a desk with documents",
"توقيع مستند بقلم على طاولة اجتماع": "Signing a document at a meeting table",
"مستشارون يراجعون مستندات مع عميلة في مكتب": "Consultants reviewing documents with a client",
"مراجعة عقود ومستندات على طاولة": "Contracts and documents being reviewed on a table",
"كيف نعمل": "How we work",
"نقرأ المستند، ثم نختار الطريق.": "We read the document, then choose the route.",
"نحدد المخاطر، ونشرح المسار والمستندات قبل أي خطوة.": "We set out the risks, the route and the documents before any step.",
"استشارة واضحة تحمي الموكّل وتقلّل المخاطر.": "Clear advice that protects the client and lowers risk.",
"بلا وعد بنتيجة، والنطاق والأتعاب كتابةً.": "No promises on outcomes; scope and fees in writing.",
"شركات وأفراد ومستثمرون وأصحاب علامات.": "Companies, individuals, investors and brand owners.",
"العربية والإنجليزية.": "Arabic and English.",
"تسوية قبل التصعيد.": "Settlement before escalation.",
"مكان الصورة": "Photo placeholder",
"الاسم": "Name",
"30 دقيقة": "30 minutes",
"ساعة واحدة": "One hour",
"العربية والإنجليزية": "Arabic and English",
"استشارة تنتهي بقرار واضح، لا بملف مفتوح.": "Advice that ends with a clear decision, not an open file.",
"هل لديك عقد على طاولتك الآن؟": "Do you have a contract on your desk right now?",
"اطلب مراجعة": "Request a review",
"فيديو المكتب": "Office film",
"مكتب حديث بجدران زجاجية ومكاتب عمل": "Modern office with glass walls and workstations",
"مستشارون مع عميلة حول طاولة مستندات": "Consultants with a client at a document table",
"يدان تحملان عقداً فوق طاولة": "Hands holding a contract over a table",
"اجتماع عمل في شرفة تطل على المدينة": "Business meeting on a balcony overlooking the city",
"حديث جانبي قرب نافذة تطل على المدينة": "A conversation by a window overlooking the city",
"مصافحة بين طرفين على طاولة اجتماع": "Handshake across a meeting table",
"معلومات سريعة عن المكتب": "Quick facts about the office",
"سبع خدمات مرخّصة.": "Seven licensed activities.",
"استشارات ووثائق وشركات وملكية فكرية وتوافق.": "Consultations, documents, corporate work, IP and compliance.",
"مكتب حديث بجدران زجاجية": "A modern office with glass walls",
"مسائل الأفراد والأسرة.": "Individual and family matters.",
"عقار وميراث وتأمين ووكالات ومديونيات.": "Property, inheritance, insurance, powers of attorney and debt.",
"من العقد إلى التسوية.": "From contract to settlement.",
"مراجعة، وتفاوض، ومسار مكتوب قبل البدء.": "Review, negotiation and a written route before we start.",
"تسجيل وترخيص وحماية الحقوق.": "Registration, licensing and protecting rights.",
"توقيع مستند بقلم على طاولة": "Signing a document with a pen at a table",
"أرسل المستند، ونرد بتقدير أولي.": "Send the document and we reply with a first assessment.",
"مراجعة أولية مجانية حتى 30 دقيقة.": "Free first review of up to 30 minutes.",
"ثلاثون دقيقة أو ساعة.": "Thirty minutes or one hour.",
"الموعد مع صاحبة المكتب، بالعربية أو الإنجليزية.": "The appointment is with the principal, in Arabic or English.",
"استقبال مكتب حديث": "Reception of a modern office",
"لا وظائف شاغرة الآن.": "No open roles right now.",
"يمكن إرسال السيرة للاطلاع عليها لاحقاً.": "You can send a CV for us to keep on file.",
"ردهة مكتب حديثة": "Lobby of a modern office",
"ستة موضوعات.": "Six topics.",
"شرح قصير للإطار الإماراتي.": "A short guide to the UAE framework.",
"كتابة ومراجعة على مستند": "Writing and reviewing a document",
}

keys = json.load(open(os.path.join(ROOT, "i18n", "keys.json"), encoding="utf-8"))
strings = keys["strings"]
shared_path = os.path.join(ROOT, "i18n", "_shared.json")
shared = json.load(open(shared_path, encoding="utf-8"))
left = []
for p in keys["pages"]:
    mp = os.path.join(ROOT, "i18n", p + ".json")
    m = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    added = 0
    for i in keys["pages"][p]:
        s = strings[i]
        if str(i) in m or str(i) in shared:
            continue
        if s in EN:
            m[str(i)] = EN[s]
            added += 1
        else:
            left.append((p, i, s))
    json.dump(m, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(p, "added", added)
print("left:", left)
