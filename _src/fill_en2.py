# -*- coding: utf-8 -*-
import json, os

ROOT = "/downloads/ft-legal"
EN = {
"من نحن": "About",
"تواصل معنا": "Contact us",
"عقود الشركات ونزاعاتها": "Corporate contracts and disputes",
"الملكية الفكرية والعلامات": "Intellectual property and trademarks",
"الاستشارة العامة": "General advice",
"قاعة العمل": "The workspace",
"قاعة الاجتماعات": "The meeting room",
"الاستقبال": "Reception",
"الردهة": "The lounge",
"غرفة المشورة": "The consultation room",
"مراجعة أولية مجانية": "Free first review",
"استشارة مع صاحبة المكتب": "Consultation with the principal",
"لغتا العمل": "Working languages",
"تسوية قبل التصعيد": "Settlement before escalation",
"صور الفريق تُضاف عند وصولها من المكتب.": "Team photos will be added when the office sends them.",
"برج آيريس باي، شارع المستقبل": "Iris Bay Tower, Al Mustaqbal Street",
"الطابق الثلاثون، مكتب 3008، دبي": "30th floor, office 3008, Dubai",
"مكتب استشارات قانونية في دبي: استشارات الشركات، مسائل الأفراد، والملكية الفكرية، بمستشارين قانونيين في الإمارات.":
    "A legal consultancy in Dubai: corporate advice, individual matters and intellectual property, with legal consultants in the UAE.",
"كتاب قانوني مغلق على طاولة": "A closed law book on a table",
"توقيع مستند بقلم على طاولة": "Signing a document at a table",
"مصافحة بين طرفين على طاولة اجتماع": "A handshake across a meeting table",
"مستشارون مع عميلة حول طاولة مستندات": "Consultants with a client at a document table",
"السابق": "Previous",
"التالي": "Next",
"صور المكتب": "Office photographs",
"مكتب حديث بجدران زجاجية": "A modern office with glass walls",
"اجتماع في قاعة مكتبية": "A meeting in a boardroom",
"استقبال مكتب حديث": "Reception of a modern office",
"ردهة مكتب حديثة": "Lobby of a modern office",
"اجتماع عمل في مكتب": "A business meeting in an office",
"الخدمات | فاطمة للاستشارات القانونية": "Services | Fatima for Legal Consultant",
"سبع خدمات مرخّصة، وخدمة توثيق منفصلة.": "Seven licensed activities, and notarisation as a separate service.",
"سبعة أنشطة.": "Seven activities.",
"الاستشارات العامة والمشورة القانونية": "General consultations and legal advice",
"استشارات قانونية وخدمات للشركات": "Legal consultancy; corporate services",
"خدمة منفصلة": "A separate service",
"التوثيق والتصديق.": "Notarisation and attestation.",
"نُعدّ المستندات ونرتّب إجراءات التصديق، ولا نعمل كاتب عدل.": "We prepare documents and arrange attestation; we do not act as a notary.",
"اسأل عن الخدمة": "Ask about the service",
"المراجع": "References",
"المكتبة": "The library",
"دبي": "Dubai",
"المدينة": "The city",
"الرفوف": "The shelves",
"ورشة عمل": "A working session",
"العقود": "Contracts",
"هل لديك عقد على طاولتك الآن؟": "Do you have a contract on your desk right now?",
"خدمات استشارية قانونية في دبي: العقود، الشركات، الأفراد، الملكية الفكرية، والتوثيق والتصديق.":
    "Legal consultancy services in Dubai: contracts, corporate work, individuals, intellectual property, and notarisation.",
"اجتماع عمل حول طاولة في مكتب": "A business meeting around an office table",
"مصافحة فوق مكتب بين مستندات": "A handshake over a desk with documents",
"صور": "Photographs",
"كتاب قانوني مفتوح على مكتب": "An open law book on a desk",
"كتاب قانوني على مكتب خشبي": "A law book on a wooden desk",
"واجهة مبنى في دبي": "A building facade in Dubai",
"واجهة زجاجية مبنى حديث": "A glass facade on a modern building",
"رفوف كتب في مكتبة": "Bookshelves in a library",
"اجتماع أمام لوح زجاجي": "A session at a glass board",
"يدان تحملان عقداً فوق طاولة": "Hands holding a contract over a table",
"استشارة واضحة تحمي الموكّل.": "Clear advice that protects the client.",
"بلا وعد بنتيجة، والنطاق كتابةً.": "No promises on outcomes; scope in writing.",
"شركات وأفراد ومستثمرون.": "Companies, individuals and investors.",
"تواصل | فاطمة للاستشارات القانونية": "Contact | Fatima for Legal Consultant",
"سطران يكفيان، ونرد بتقدير أولي.": "Two lines are enough; we reply with a first assessment.",
"برج آيريس باي، الطابق 30.": "Iris Bay Tower, 30th floor.",
"مكتب 3008، شارع المستقبل، دبي.": "Office 3008, Al Mustaqbal Street, Dubai.",
"بيانات المكتب.": "Office details.",
"برج آيريس باي، الطابق 30، مكتب 3008، دبي": "Iris Bay Tower, 30th floor, office 3008, Dubai",
"المراجعة الأولية مجانية حتى 30 دقيقة.": "The first review is free, up to 30 minutes.",
"الاسم": "Name",
"البريد الإلكتروني": "Email",
"نوع المسألة": "Type of matter",
"عقد أو مسألة شركات": "A contract or corporate matter",
"غير ذلك": "Something else",
"وصف موجز": "A short description",
"إرسال الطلب": "Send the request",
}

keys = json.load(open(os.path.join(ROOT, "i18n", "keys.json"), encoding="utf-8"))
strings = keys["strings"]
shared_path = os.path.join(ROOT, "i18n", "_shared.json")
shared = json.load(open(shared_path, encoding="utf-8"))
left = []

# shared first: anything used on every page
for i, s in enumerate(strings):
    if s in EN and any(i in keys["pages"][p] for p in keys["pages"]):
        pass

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
