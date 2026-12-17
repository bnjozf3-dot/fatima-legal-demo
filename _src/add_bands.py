import os, re

ROOT = "/downloads/ft-legal"

BANDS = {
 "services": dict(img="ph-office-interior.webp", alt="مكتب حديث بجدران زجاجية",
    eyebrow="خدماتنا", h2="سبع خدمات مرخّصة.", p="استشارات ووثائق وشركات وملكية فكرية وتوافق."),
 "corporate": dict(img="ph-deal-office.webp", alt="اجتماع عمل حول طاولة في مكتب",
    eyebrow="خدمات الشركات", h2="من العقد إلى التسوية.", p="مراجعة، وتفاوض، ومسار مكتوب قبل البدء."),
 "private": dict(img="ph-handshake-c.webp", alt="مصافحة فوق مكتب بين مستندات",
    eyebrow="خدمات الأفراد", h2="مسائل الأفراد والأسرة.", p="عقار وميراث وتأمين ووكالات ومديونيات."),
 "ip": dict(img="ph-doc-sign.webp", alt="توقيع مستند بقلم على طاولة",
    eyebrow="الملكية الفكرية", h2="علامات وبراءات ومصنفات.", p="تسجيل وترخيص وحماية الحقوق."),
 "case-review": dict(img="ph-docs-review.webp", alt="مراجعة عقود ومستندات على طاولة",
    eyebrow="مراجعة قضية", h2="أرسل المستند، ونرد بتقدير أولي.", p="مراجعة أولية مجانية حتى 30 دقيقة."),
 "appointment": dict(img="ph-reception.webp", alt="استقبال مكتب حديث",
    eyebrow="حجز موعد", h2="ثلاثون دقيقة أو ساعة.", p="الموعد مع صاحبة المكتب، بالعربية أو الإنجليزية."),
 "jobs": dict(img="ph-lobby-e.webp", alt="ردهة مكتب حديثة",
    eyebrow="الوظائف", h2="لا وظائف شاغرة الآن.", p="يمكن إرسال السيرة للاطلاع عليها لاحقاً."),
 "insights": dict(img="ph-writing-doc.webp", alt="كتابة ومراجعة على مستند",
    eyebrow="رؤى قانونية", h2="ستة موضوعات.", p="شرح قصير للإطار الإماراتي."),
}

TPL = """
  <section class="media-band" aria-label="{eyebrow}">
    <img class="mb-media" src="/assets/{img}" alt="{alt}" width="1600" height="1066" loading="lazy" decoding="async">
    <div class="wrap mb-inner">
      <div class="mb-cap">
        <p class="eyebrow eyebrow-light">{eyebrow}</p>
        <h2>{h2}</h2>
        <p>{p}</p>
      </div>
    </div>
  </section>
"""

for page, d in BANDS.items():
    p = os.path.join(ROOT, page + ".html")
    html = open(p, encoding="utf-8").read()
    if 'class="media-band"' in html:
        print("skip", page)
        continue
    m = re.search(r'<section class="page-hero">.*?</section>\n', html, re.S)
    if not m:
        print("NO HERO", page)
        continue
    band = TPL.format(**d)
    html = html[:m.end()] + band + html[m.end():]
    open(p, "w", encoding="utf-8").write(html)
    print("band added", page)
