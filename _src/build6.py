# -*- coding: utf-8 -*-
"""Six big blocks per page. Calm, full-bleed, one typeface."""
import os

ROOT = "/downloads/ft-legal"

HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#4E1010">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_AE">
<meta property="og:site_name" content="فاطمة للاستشارات القانونية">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://fatima-legal-demo.pages.dev{url}">
<link rel="icon" href="/favicon.png" type="image/png" sizes="180x180">
<link rel="apple-touch-icon" href="/favicon.png">
<link rel="preload" href="/assets/hero-fog-poster.webp" as="image" fetchpriority="high">
<link rel="preload" href="/assets/fonts/alexandria-900-arabic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css">
<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/assets/v6.css?v=11">
</head>
<body>
<a class="m-skip" href="#main">تجاوز إلى المحتوى</a>

<header class="m-header" id="top">
  <div class="m-hdr">
    <a class="m-brand" href="/" aria-label="فاطمة للاستشارات القانونية">
      <img src="/assets/logo-mark.png" alt="" width="34" height="34" fetchpriority="high">
      <span>فاطمة للاستشارات القانونية</span>
    </a>
    <nav class="m-menu" id="menu" aria-label="التنقل الرئيسي">
      <a href="/">الرئيسية</a>
      <a href="/services.html">الخدمات</a>
      <a href="/about.html">من نحن</a>
      <a href="/contact.html">تواصل</a>
      <p class="m-menu-foot" dir="ltr">+971 4 332 8182</p>
    </nav>
    <button class="m-burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="القائمة"><i></i></button>
  </div>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <img class="footer-logo" src="/assets/logo.png" alt="فاطمة للاستشارات القانونية" width="150" height="169" loading="lazy">
    </div>
    <nav class="footer-col" aria-label="روابط الموقع">
      <a href="/">الرئيسية</a>
      <a href="/services.html">الخدمات</a>
      <a href="/about.html">من نحن</a>
      <a href="/contact.html">تواصل</a>
    </nav>
    <div class="footer-col">
      <p><a href="tel:+97143328182" dir="ltr">+971 4 332 8182</a></p>
      <p><a href="https://wa.me/971502959998" dir="ltr" rel="noopener">+971 50 295 9998</a></p>
      <p><a href="mailto:info@fatmaalmoosa.com">info@fatmaalmoosa.com</a></p>
    </div>
    <div class="footer-col">
      <p>برج آيريس باي، شارع المستقبل</p>
      <p>الطابق 30، مكتب 3008، دبي</p>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© <span id="year">2026</span> فاطمة للاستشارات القانونية</p>
    <p>نسخة تجريبية للمراجعة</p>
  </div>
</footer>
<div class="wa-wrap">
  <span class="wa-halo" aria-hidden="true"></span>
  <a class="wa-fab" href="https://wa.me/971502959998" rel="noopener" aria-label="واتساب: هل تحتاج استشارة؟">
    <span class="wa-disc"><svg class="wa-glyph" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></span>
  </a>
  <span class="wa-tip">هل تحتاج استشارة؟</span>
</div>
<script src="/app.js" defer></script>
<script src="/assets/arch.js" defer></script>
</body>
</html>
"""


def hero(display, sub, img=None, video=None, poster=None, priority=True, bare=False):
    media = ''
    if video:
        media = ('<img class="m6-poster" src="/assets/%s" alt="" width="1920" height="1080"%s>'
                 '<video class="m6-video" id="hero-film" poster="/assets/%s" playsinline preload="metadata" aria-hidden="true" data-src="/assets/%s"></video>'
                 '<button class="m6-play" id="hero-play" type="button" aria-label="شاهد فيلم المكتب"><span class="m6-play-ic"></span><span class="m6-play-t">شاهد الفيلم</span></button>'
                 % (poster, ' fetchpriority="high"' if priority else '', poster, video))
    else:
        media = '<img src="/assets/%s" alt="" width="1200" height="1600"%s>' % (img, ' fetchpriority="high"' if priority else ' loading="lazy"')
    subhtml = '<p class="m6-sub">%s</p>' % sub if sub else ''
    if bare:
        return """
  <section class="m6 m6-hero">
    %s
    <div class="m6-scrim" aria-hidden="true"></div>
    <h1 class="sr-only">%s</h1>
  </section>
""" % (media, display)
    return """
  <section class="m6 m6-hero">
    %s
    <div class="m6-scrim" aria-hidden="true"></div>
    <div class="m6-in">
      <h1 class="m6-line">%s</h1>
      %s
    </div>
  </section>
""" % (media, display, subhtml)


def photo(img, line, sub="", size="m6-tall"):
    subhtml = '<p class="m6-sub">%s</p>' % sub if sub else ''
    return """
  <section class="m6 m6-photo %s">
    <img src="/assets/%s" alt="" width="1200" height="1600" loading="lazy">
    <div class="m6-scrim" aria-hidden="true"></div>
    <div class="m6-in">
      <h2 class="m6-line">%s</h2>
      %s
    </div>
  </section>
""" % (size, img, line, subhtml)


def inset(img, line):
    return """
  <section class="m6 m6-inset">
    <div class="m6-inset-in">
      <img src="/assets/%s" alt="" width="1200" height="1000" loading="lazy">
      <h2 class="m6-line">%s</h2>
    </div>
  </section>
""" % (img, line)


def solid(line, sub, tone="burgundy"):
    return """
  <section class="m6 m6-solid %s">
    <div class="m6-solid-in">
      <h2 class="m6-line">%s</h2>
      <p class="m6-sub">%s</p>
    </div>
  </section>
""" % (tone, line, sub)


def fig(img, kicker, title, desc="", h="2"):
    d = '<p class="cap-d">%s</p>' % desc if desc else ''
    return """
  <section class="m6-fig">
    <img src="/assets/%s" alt="" width="1200" height="1600" loading="lazy">
    <div class="m6-cap">
      <p class="cap-k">%s</p>
      <h%s class="cap-t">%s</h%s>
      %s
    </div>
  </section>
""" % (img, kicker, h, title, h, d)


def gallery(items):
    cells = "".join(
        '<figure><img src="/assets/%s" alt="%s" width="1200" height="1600" loading="lazy">'
        '<figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (i, a, t, d)
        for i, a, t, d in items)
    return """
  <section class="m6-gal">
    <div class="m6-gal-in">%s</div>
  </section>
""" % cells


PRINCIPLES = [
    ("ملخص أولي", "سطران عن الموضوع، ونرد بتقدير أولي."),
    ("فحص تعارض المصالح", "قبل قبول الملف، وقبل أي تكليف."),
    ("المسار والاختصاص", "إخطار أو تفاوض أو مراسلة الجهة المختصة."),
    ("التكليف والأتعاب", "النطاق والأتعاب مكتوبان قبل البدء."),
    ("المتابعة والتحديث", "تحديث دوري ونقطة تواصل واحدة."),
]

ACTIVITIES = [
    "الاستشارات العامة والمشورة القانونية",
    "إعداد الوثائق القانونية",
    "استشارات قانونية وخدمات للشركات",
    "وكيل براءات الاختراع والملكية الصناعية",
    "وكيل تسجيل العلامات التجارية",
    "وكيل تسجيل المصنفات الفكرية",
    "مركز خدمة توافق لأصحاب العمل والعمال",
]


def principles(img, line, items):
    rows = "".join(
        '<li><span class="pr-t">%s<span class="pr-chev" aria-hidden="true"></span></span>'
        '<p class="pr-d">%s</p></li>' % (t, d) for t, d in items)
    return """
  <section class="m6 m6-photo m6-principles">
    <img src="/assets/%s" alt="" width="1200" height="1600" loading="lazy">
    <div class="m6-scrim" aria-hidden="true"></div>
    <div class="m6-in">
      <h2 class="m6-line">%s</h2>
      <ul class="pr-list">%s</ul>
    </div>
  </section>
""" % (img, line, rows)


def keyfacts(num, line, stats, tone="sand"):
    cells = "".join('<li><b>%s</b><span>%s</span></li>' % (n, l) for n, l in stats)
    return """
  <section class="m6 m6-solid m6-key %s">
    <div class="m6-solid-in">
      <p class="kf-num">%s</p>
      <p class="kf-line">%s</p>
      <ul class="kf-grid">%s</ul>
    </div>
  </section>
""" % (tone, num, line, cells)


def act_list(head, items):
    rows = "".join('<li>%s</li>' % i for i in items)
    return """
  <section class="m6 m6-svc">
    <div class="m6-svc-in">
      <h2 class="m6-line dark">%s</h2>
      <ol class="act-list">%s</ol>
    </div>
  </section>
""" % (head, rows)


def act_over(img, head, items):
    rows = "".join('<li><span class="ao-t">%s<span class="pr-chev" aria-hidden="true"></span></span></li>' % i for i in items)
    return """
  <section class="m6 m6-photo m6-act">
    <img src="/assets/%s" alt="" width="1200" height="1600" loading="lazy">
    <div class="m6-scrim" aria-hidden="true"></div>
    <div class="m6-in">
      <h2 class="m6-line">%s</h2>
      <ul class="ao-list">%s</ul>
    </div>
  </section>
""" % (img, head, rows)


def carousel(items, line="", cap=""):
    figs = "".join(
        '<figure><img src="/assets/%s" alt="%s" width="1200" height="1600" loading="lazy"></figure>' % (i, a)
        for i, a in items)
    overlay = ""
    if line:
        overlay = ('\n    <div class="m6-scrim" aria-hidden="true"></div>'
                   '\n    <div class="m6-in"><h2 class="m6-line">%s</h2></div>' % line)
    caphtml = ('\n    <div class="m6-cap">%s</div>' % cap) if cap else ''
    return """
  <div class="m6-carshell">
  <section class="m6 m6-car m6-tall" data-slider>
    <div class="m6-track m-track">%s</div>%s
    <div class="m-dots" aria-hidden="true"></div>
  </section>%s
  </div>
""" % (figs, overlay, caphtml)


def fact(num, line):
    return """
  <section class="m6 m6-fact m6-mid">
    <p class="n">%s</p>
    <p class="t">%s</p>
  </section>
""" % (num, line)


def cta(line, sub, img="desk.webp"):
    return """
  <section class="m6 m6-photo m6-cta m6-short">
    <img src="/assets/%s" alt="" width="1200" height="1600" loading="lazy">
    <div class="m6-scrim" aria-hidden="true"></div>
    <div class="m6-in">
      <h2 class="m6-line">%s</h2>
      <p class="m6-sub">%s</p>
      <a class="m6-btn" href="/contact.html">تواصل معنا</a>
    </div>
  </section>
""" % (img, line, sub)


CONTACT_BLOCK = """
  <section class="m6 m6-contact">
    <div class="m6-contact-in">
      <h2 class="m6-line dark">تواصل.</h2>
      <ul class="m6-lines">
        <li><a href="tel:+97143328182" dir="ltr">+971 4 332 8182</a></li>
        <li><a href="https://wa.me/971502959998" dir="ltr" rel="noopener">+971 50 295 9998</a></li>
        <li><a href="mailto:info@fatmaalmoosa.com">info@fatmaalmoosa.com</a></li>
      </ul>
      <form class="contact-form" id="contact-form" novalidate>
        <div class="field">
          <label for="f-name">الاسم</label>
          <input id="f-name" name="name" type="text" autocomplete="name" required>
        </div>
        <div class="field">
          <label for="f-phone">الهاتف</label>
          <input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" required>
        </div>
        <div class="field">
          <label for="f-msg">وصف موجز</label>
          <textarea id="f-msg" name="message" rows="4" required></textarea>
        </div>
        <button class="btn btn-solid btn-block" type="submit">إرسال الطلب</button>
        <p class="form-status" id="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>
"""

WORK = [
    ("ph-deal-office.webp", "اجتماع عمل في مكتب"),
    ("ph-doc-sign.webp", "توقيع مستند"),
    ("ph-boardroom.webp", "قاعة اجتماعات"),
    ("ph-lawbook-close.webp", "كتاب قانوني"),
    ("ph-handshake-a.webp", "مصافحة على طاولة"),
    ("ph-docs-review.webp", "مراجعة عقود"),
]

OFFICE = [
    ("ph-office-interior.webp", "مكتب حديث"),
    ("ph-reception.webp", "الاستقبال"),
    ("ph-boardroom-team.webp", "قاعة الاجتماعات"),
    ("ph-lobby-e.webp", "الردهة"),
    ("ph-meeting-modern.webp", "غرفة المشورة"),
    ("ph-glass-meeting.webp", "ورشة عمل"),
]

GALLERY = [
    ("ph-dubai-building.webp", "مبنى في دبي"),
    ("ph-dubai-facade.webp", "واجهة زجاجية"),
    ("ph-books-shelf.webp", "رفوف كتب"),
    ("ph-dubai-facade2.webp", "واجهة معدنية"),
    ("ph-facade-geo.webp", "واجهة هندسية"),
    ("ph-dubai-white.webp", "مبنى أبيض"),
]

index_main = hero("قبل أن توقّع، اعرف موقفك.", "", video="film-brand.mp4",
                  poster="film-poster.webp", bare=True) + fig(
    "tx-glass-clouds.webp", "نطاق العمل", "ما نفعله فعلياً.",
    "نراجع العقود والملفات والطلبات، ونعيدها مكتوبة: رأي قانوني أو وثيقة معدّة أو خطة توافق. سبعة أنشطة مرخّصة، بالعربية والإنجليزية، للشركات والأفراد.") + principles(
    "tx-stone-column.webp", "كيف نبدأ العمل على ملفك.", PRINCIPLES) + solid(
    "نقرأ الملف كاملاً.", "قبل أن نكتب أي رأي.") + carousel([
        ("tx-glass-abstract.webp", "زجاج معماري"),
        ("tx-ornate-facade.webp", "واجهة مزخرفة"),
        ("tx-marble.webp", "رخام"),
        ("tx-white-facade.webp", "واجهة بيضاء"),
        ("tx-stone-column.webp", "عمود حجري"),
        ("tx-glass-clouds.webp", "زجاج وسحاب"),
    ], cap='<p class="cap-k">الملفات</p><h2 class="cap-t">الشركات والأفراد.</h2><p class="cap-d">ملف الشركة يبدأ بالعقد والترخيص والعلامة التجارية، وملف الفرد بالوثيقة أو بالخلاف قبل أن يصير نزاعاً. نحدد ما تحتاجه، ونكتبه، ونتابعه معك حتى يُنجز.</p>') + keyfacts(
    "25", "شخصاً في فريق المكتب.", [
        ("7", "أنشطة مرخّصة."),
        ("2", "لغتا العمل: العربية والإنجليزية."),
        ("30", "الطابق في برج آيريس باي."),
    ]) + act_over("tx-ornate-facade.webp", "سبعة أنشطة مرخّصة.", ACTIVITIES) + gallery([
        ("ph-dubai-facade.webp", "واجهة زجاجية", "العقود ومراجعتها",
         "نقرأ العقد قبل التوقيع، ونحدد الالتزامات والمخاطر والثغرات، ثم نعيده بتعديلات مكتوبة قابلة للتفاوض. النتيجة وثيقة تعرف منها ما توافق عليه بالضبط."),
        ("ph-facade-geo.webp", "واجهة هندسية", "الفحص قبل الالتزام",
         "قبل شراء حصة أو توقيع شراكة، نفحص المستندات والسجلات والتراخيص، ونعطيك تقريراً بما وجدناه وما ينقص. القرار يبقى لك، لكنه يصبح مبنياً على الملف."),
        ("tx-marble.webp", "رخام", "الملكية الفكرية",
         "نسجّل العلامات التجارية وبراءات الاختراع والمصنفات الفكرية بوصفنا وكيلاً، ونتابع الطلب والاعتراض. هذا نشاط مرخّص من السبعة، ويخدم الشركات والأفراد."),
        ("ph-dubai-white.webp", "مبنى أبيض", "العمل والتوافق",
         "نراجع عقود العمل والسياسات الداخلية، ونجهّز ملفات التوافق لأصحاب العمل والعمال عبر مركز خدمة التوافق. الهدف أن يكون ملفك مكتملاً قبل أي طلب أو مراجعة."),
    ]) + fig(
    "ph-boardroom-real.webp", "كيف نعمل", "الاجتماع الأول.",
    "تشرح لنا المسألة، ونحدد معاً ما تحتاجه: رأي، أو وثيقة، أو تسجيل، أو خطة توافق. نخرج من الاجتماع بنطاق عمل مكتوب وأتعاب مكتوبة، قبل أن نبدأ.")

services_main = hero("الخدمات.", "عقود، شركات، أفراد، ملكية فكرية.", img="ph-doc-sign.webp") + photo(
    "ph-boardroom-team.webp", "عقود وشركات.") + photo(
    "ph-lawbook-close.webp", "أفراد وعقارات.") + carousel(WORK) + fact(
    "2", "لغتا العمل: العربية والإنجليزية.") + cta("أرسل المسألة قبل التوقيع.", "نرد بتقدير أولي.")

about_main = hero("من نحن.", "مستشارون قانونيون في دبي.", video="about-film.mp4", poster="about-film-poster.jpg") + photo(
    "ph-docs-discuss.webp", "نقرأ ثم نكتب.", size="m6-short") + inset(
    "ph-boardroom-real.webp", "قاعة الاجتماعات في المكتب.") + carousel(OFFICE) + fact(
    "30", "الطابق في برج آيريس باي.") + cta("تعرّف على طريقة عملنا.", "استشارة واحدة تكفي للحكم.")

contact_main = hero("تواصل.", "سطران يكفيان، ونرد بتقدير أولي.", img="ph-reception.webp") + CONTACT_BLOCK + photo(
    "ph-dubai-white.webp", "برج آيريس باي، شارع المستقبل.") + fact(
    "30", "الطابق 30، مكتب 3008.") + carousel(GALLERY) + cta(
    "ننتظر ملفك.", "أرسله على الواتساب أو البريد.")

PAGES = {
    "index": ("مكتب استشارات قانونية في دبي | فاطمة للاستشارات القانونية",
              "مكتب استشارات قانونية في دبي: استشارات الشركات، مسائل الأفراد، والملكية الفكرية.",
              "/", index_main),
    "services": ("الخدمات | فاطمة للاستشارات القانونية",
                 "خدمات استشارية قانونية في دبي: العقود، الشركات، الأفراد، الملكية الفكرية.",
                 "/services.html", services_main),
    "about": ("من نحن | فاطمة للاستشارات القانونية",
              "مكتب استشارات قانونية محلي في دبي بمستشارين قانونيين في الإمارات.",
              "/about.html", about_main),
    "contact": ("تواصل | فاطمة للاستشارات القانونية",
                "هاتف وواتساب وبريد مكتب فاطمة للاستشارات القانونية في دبي.",
                "/contact.html", contact_main),
}

for name, (title, desc, url, main) in PAGES.items():
    html = HEAD.format(title=title, desc=desc, url=url) + '<main id="main">' + main + '</main>' + FOOTER
    open(os.path.join(ROOT, name + ".html"), "w", encoding="utf-8").write(html)
    print("wrote", name, len(html))
