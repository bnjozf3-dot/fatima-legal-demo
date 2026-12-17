# -*- coding: utf-8 -*-
"""Build the four-page Arabic site (index, services, about, contact)."""
import os

ROOT = "/downloads/ft-legal"

HEAD = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- نموذج عرض: سطران فقط عند التسليم — وسم robots هنا إلى index, follow، وملف robots.txt إلى Allow: / -->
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
<link rel="preload" href="/assets/fonts/amiri-700-arabic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts.css">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip-link" href="#main">تجاوز إلى المحتوى</a>

<header class="site-header" id="top">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="فاطمة للاستشارات القانونية — الصفحة الرئيسية">
      <img class="brand-logo" src="/assets/logo-mark.png" alt="" width="40" height="40" fetchpriority="high">
      <span class="brand-text">
        <strong>فاطمة للاستشارات القانونية</strong>
        <small>FATIMA FOR LEGAL CONSULTANT</small>
      </span>
    </a>

    <nav class="nav" id="nav" aria-label="التنقل الرئيسي">
      <a href="/">الرئيسية</a>
      <a href="/services.html">الخدمات</a>
      <a href="/about.html">من نحن</a>
      <a href="/contact.html">تواصل</a>
      <a class="nav-cta" href="/contact.html">تواصل معنا</a>
    </nav>

    <div class="header-actions">
      <a class="btn btn-solid btn-sm" href="/contact.html">تواصل معنا</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="فتح القائمة">
        <span></span><span></span>
      </button>
    </div>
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
<script src="/app.js" defer></script>
</body>
</html>
"""


def rail(items, label):
    """Horizontal swipe rail. items = [(img, alt, line)]"""
    figs = []
    for img, alt, line in items:
        figs.append(
            '<figure><img src="/assets/%s" alt="%s" width="1200" height="1500" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (img, alt, line))
    return """
  <section class="section" aria-label="%s">
    <div class="wrap">
      <div class="rail-wrap" data-rail>
        <div class="rail">
%s
        </div>
        <div class="rail-nav">
          <button type="button" class="rail-prev" aria-label="السابق">&rsaquo;</button>
          <button type="button" class="rail-next" aria-label="التالي">&lsaquo;</button>
        </div>
      </div>
    </div>
  </section>
""" % (label, "\n".join(figs))


def media(img_or_video, eyebrow, h2, line, video=False, poster="", tall=False):
    cls = "media-band tall" if tall else "media-band"
    if video:
        media_el = ('<video class="mb-media" poster="/assets/%s" autoplay muted loop playsinline preload="metadata" aria-hidden="true">'
                    '<source src="/assets/%s" type="video/mp4"></video>' % (poster, img_or_video))
    else:
        media_el = ('<img class="mb-media" src="/assets/%s" alt="%s" width="1600" height="1066" loading="lazy">'
                    % (img_or_video, h2))
    return """
  <section class="%s" aria-label="%s">
    %s
    <div class="wrap mb-inner">
      <div class="mb-cap">
        <p class="eyebrow eyebrow-light">%s</p>
        <h2>%s</h2>
        <p>%s</p>
      </div>
    </div>
  </section>
""" % (cls, eyebrow, media_el, eyebrow, h2, line)


CTA = """
  <section class="cta-band">
    <img src="/assets/desk.webp" alt="" aria-hidden="true" width="1700" height="956" loading="lazy">
    <div class="cta-scrim" aria-hidden="true"></div>
    <div class="wrap cta-inner">
      <h2>هل لديك عقد على طاولتك الآن؟</h2>
      <p>أرسله قبل التوقيع، لا بعده.</p>
      <a class="btn btn-light btn-lg" href="/contact.html">تواصل معنا</a>
    </div>
  </section>
"""

NUMBERS = """
  <section class="strip" aria-label="معلومات سريعة عن المكتب">
    <div class="wrap strip-grid">
      <div class="strip-item"><h2 class="strip-title">30 دقيقة</h2><p>مراجعة أولية مجانية</p></div>
      <div class="strip-item"><h2 class="strip-title">ساعة واحدة</h2><p>استشارة مع صاحبة المكتب</p></div>
      <div class="strip-item"><h2 class="strip-title">العربية والإنجليزية</h2><p>لغتا العمل</p></div>
      <div class="strip-item"><h2 class="strip-title">التحكيم والوساطة</h2><p>تسوية قبل التصعيد</p></div>
    </div>
  </section>
"""

TEAM = """
  <section class="section section-tint" id="team">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow">الفريق</p>
        <h2>من تعمل معه.</h2>
      </header>
      <div class="team-grid">
        <figure class="team-figure">
          <img src="/assets/ph-docs-discuss.webp" alt="مستشارون في جلسة عمل" width="900" height="640" loading="lazy">
          <figcaption>جلسات الاستشارة</figcaption>
        </figure>
        <figure class="team-figure">
          <img src="/assets/ph-docs-review.webp" alt="مراجعة بنود عقد على الطاولة" width="900" height="640" loading="lazy">
          <figcaption>مراجعة العقود</figcaption>
        </figure>
        <figure class="team-figure">
          <img src="/assets/ph-writing-doc.webp" alt="كتابة رأي قانوني" width="900" height="640" loading="lazy">
          <figcaption>إعداد الرأي القانوني</figcaption>
        </figure>
      </div>
      <div class="team-portrait">
        <div class="tp-frame" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3.5" y="4.5" width="17" height="15" rx="2"/><circle cx="12" cy="10.6" r="2.5"/><path d="M7.4 17.2c1.1-1.9 2.8-2.9 4.6-2.9s3.5 1 4.6 2.9"/></svg></div>
        <div class="tp-body">
          <p class="eyebrow eyebrow-light">صور الفريق</p>
          <h3>مستشار قانوني</h3>
          <p class="tp-note">تُضاف الصور والأسماء عند وصولها من المكتب.</p>
        </div>
      </div>
    </div>
  </section>
"""

HERO = """
  <section class="hero has-video">
    <div class="hero-media">
      <img class="hero-bg" src="/assets/hero-tower.webp" alt="برجان زجاجيان حديثان في دبي" width="1800" height="1010" fetchpriority="high">
      <video class="hero-video" poster="/assets/hero-tower.webp" autoplay muted loop playsinline preload="auto" aria-hidden="true"><source src="/assets/hero-loop.mp4" type="video/mp4"></video>
    </div>
    <div class="hero-scrim" aria-hidden="true"></div>
    <div class="wrap hero-inner">
      <p class="eyebrow eyebrow-light">مكتب استشارات قانونية · دبي</p>
      <h1>قبل أن توقّع،<br>اعرف موقفك.</h1>
      <p class="hero-lead">مستشارون قانونيون في الإمارات، للشركات والأفراد.</p>
      <div class="hero-actions">
        <a class="btn btn-light btn-lg" href="/contact.html">تواصل معنا</a>
        <a class="btn btn-outline btn-lg" href="/services.html">الخدمات</a>
      </div>
    </div>
  </section>

  <section class="fields-band" aria-label="مجالات العمل">
    <div class="wrap"><div class="fields-track"><span>عقود الشركات</span><i></i><span>نزاع تجاري</span><i></i><span>إنشاء ومقاولات</span><i></i><span>عمل وإقامة</span><i></i><span>ملكية فكرية</span><i></i><span>عقار وإيجار</span><i></i><span>ميراث وتركة</span><i></i><span>تأمين</span><i></i><span>وكالة</span></div></div>
  </section>
"""

PAGE_HERO = """
  <section class="page-hero">
    <div class="wrap">
      <p class="eyebrow eyebrow-light">%s</p>
      <h1>%s</h1>
      <p class="page-lead">%s</p>
    </div>
  </section>
"""

WORK_RAIL = [
    ("ph-deal-office.webp", "اجتماع عمل حول طاولة في مكتب", "عقود الشركات ونزاعاتها"),
    ("ph-handshake-c.webp", "مصافحة فوق مكتب بين مستندات", "الأفراد والعقارات"),
    ("ph-lawbook-close.webp", "كتاب قانوني مغلق على طاولة", "الملكية الفكرية والعلامات"),
    ("ph-doc-sign.webp", "توقيع مستند بقلم على طاولة", "التوثيق والتصديق"),
    ("ph-handshake-a.webp", "مصافحة بين طرفين على طاولة اجتماع", "التحكيم والوساطة"),
    ("ph-docs-discuss.webp", "مستشارون مع عميلة حول طاولة مستندات", "الاستشارة العامة"),
    ("ph-boardroom.webp", "اجتماع في قاعة مكتبية", "العقود والتفاوض"),
    ("ph-meeting-modern.webp", "اجتماع عمل في مكتب", "الشركات والمؤسسات"),
    ("ph-docs-review.webp", "مراجعة عقود ومستندات على طاولة", "مراجعة المستندات"),
    ("ph-lawbook-podium.webp", "كتاب قانوني على منصة عرض", "المراجع القانونية"),
    ("ph-doc-hold.webp", "يدان تحملان عقداً فوق طاولة", "صياغة العقود"),
    ("ph-glass-meeting.webp", "اجتماع أمام لوح زجاجي", "ورشة عمل"),
]

OFFICE_RAIL = [
    ("ph-office-interior.webp", "مكتب حديث بجدران زجاجية", "قاعة العمل"),
    ("ph-boardroom.webp", "اجتماع في قاعة مكتبية", "قاعة الاجتماعات"),
    ("ph-reception.webp", "استقبال مكتب حديث", "الاستقبال"),
    ("ph-lobby-e.webp", "ردهة مكتب حديثة", "الردهة"),
    ("ph-meeting-modern.webp", "اجتماع عمل في مكتب", "غرفة المشورة"),
    ("ph-boardroom-team.webp", "فريق عمل في قاعة اجتماعات", "الفريق"),
    ("ph-meeting-modern2.webp", "اجتماع عمل في مكتب حديث", "الاجتماعات"),
    ("ph-office-interior.webp", "مكتب حديث بجدران زجاجية", "المكاتب"),
    ("ph-glass-meeting.webp", "اجتماع أمام لوح زجاجي", "ورشة العمل"),
    ("ph-lobby-e.webp", "ردهة مكتب حديثة", "المدخل"),
]

GALLERY_RAIL = [
    ("ph-book-binder.webp", "كتاب قانوني مفتوح على مكتب", "المراجع"),
    ("ph-lawbook-desk.webp", "كتاب قانوني على مكتب خشبي", "المكتبة"),
    ("ph-dubai-building.webp", "واجهة مبنى في دبي", "دبي"),
    ("ph-dubai-facade.webp", "واجهة زجاجية مبنى حديث", "المدينة"),
    ("ph-books-shelf.webp", "رفوف كتب في مكتبة", "الرفوف"),
    ("ph-glass-meeting.webp", "اجتماع أمام لوح زجاجي", "ورشة عمل"),
    ("ph-doc-hold.webp", "يدان تحملان عقداً فوق طاولة", "العقود"),
    ("ph-dubai-facade2.webp", "واجهة معدنية مبنى حديث", "العمارة"),
    ("ph-books-legal.webp", "كتب قانونية متراصة", "المجلدات"),
    ("ph-facade-geo.webp", "واجهة هندسية لمبنى", "المدينة"),
    ("ph-meeting-modern2.webp", "اجتماع عمل في مكتب حديث", "العمل"),
    ("ph-docs-review.webp", "مراجعة عقود ومستندات على طاولة", "المراجعة"),
]

index_main = "<main id=\"main\">" + HERO + media(
    "office-film.mp4", "المكتب · دبي", "مكتب استشارات قانونية في دبي.", "للشركات والأفراد، من قراءة عقد إلى تسوية نزاع.", video=True, poster="film-poster.jpg") + rail(
    WORK_RAIL, "مجالات العمل") + rail(OFFICE_RAIL, "صور المكتب") + rail(GALLERY_RAIL, "صور") + NUMBERS + TEAM + CTA + "</main>"

services_main = "<main id=\"main\">" + PAGE_HERO % (
    "الخدمات", "الخدمات", "سبع خدمات مرخّصة، وخدمة توثيق منفصلة.") + media(
    "ph-lawbook-desk.webp", "الأنشطة المرخّصة", "سبعة أنشطة.", "استشارات ووثائق وشركات وملكية فكرية وتوافق.") + """
  <section class="section">
    <div class="wrap">
      <ul class="lic-chips">
        <li>الاستشارات العامة والمشورة القانونية</li>
        <li>إعداد الوثائق القانونية</li>
        <li>استشارات قانونية وخدمات للشركات</li>
        <li>وكيل براءات الاختراع والملكية الصناعية</li>
        <li>وكيل تسجيل العلامات التجارية</li>
        <li>وكيل تسجيل المصنفات الفكرية</li>
        <li>مركز خدمة توافق لأصحاب العمل والعمال</li>
      </ul>
    </div>
  </section>
""" + rail(WORK_RAIL, "الخدمات") + """
  <section class="section section-tint">
    <div class="wrap split">
      <figure class="split-media">
        <img src="/assets/ph-doc-sign.webp" alt="توقيع مستند بقلم على طاولة" width="1600" height="1170" loading="lazy">
      </figure>
      <div class="split-body">
        <p class="eyebrow">خدمة منفصلة</p>
        <h2>التوثيق والتصديق.</h2>
        <p>نُعدّ المستندات ونرتّب إجراءات التصديق، ولا نعمل كاتب عدل.</p>
        <a class="btn btn-outline" href="/contact.html">اسأل عن الخدمة</a>
      </div>
    </div>
  </section>
""" + rail(GALLERY_RAIL, "صور") + rail(OFFICE_RAIL, "صور المكتب") + CTA + "</main>"

about_main = "<main id=\"main\">" + PAGE_HERO % (
    "عن الشركة", "من نحن", "مكتب محلي في دبي، بمستشارين قانونيين في الإمارات.") + media(
    "about-film.mp4", "المكتب", "مكتب استشارات قانونية في دبي.", "للشركات والأفراد، من قراءة عقد إلى تسوية نزاع.", video=True, poster="ph-office-interior.webp", tall=True) + """
  <section class="section">
    <div class="wrap caps">
      <figure>
        <img src="/assets/ph-docs-discuss.webp" alt="مستشارون مع عميلة حول طاولة مستندات" width="1600" height="1066" loading="lazy">
        <figcaption><strong>المهمة</strong><span>استشارة واضحة تحمي الموكّل.</span></figcaption>
      </figure>
      <figure>
        <img src="/assets/ph-doc-hold.webp" alt="يدان تحملان عقداً فوق طاولة" width="1600" height="1068" loading="lazy">
        <figcaption><strong>القيم</strong><span>بلا وعد بنتيجة، والنطاق كتابةً.</span></figcaption>
      </figure>
      <figure>
        <img src="/assets/ph-handshake-b.webp" alt="اجتماع عمل في شرفة تطل على المدينة" width="1600" height="1066" loading="lazy">
        <figcaption><strong>من نعمل معهم</strong><span>شركات وأفراد ومستثمرون.</span></figcaption>
      </figure>
    </div>
  </section>
""" + TEAM + rail(OFFICE_RAIL, "صور المكتب") + rail(GALLERY_RAIL, "صور") + NUMBERS + """
  <section class="quote-band">
    <div class="wrap">
      <p>استشارة تنتهي بقرار واضح، لا بملف مفتوح.</p>
      <small>فاطمة للاستشارات القانونية</small>
    </div>
  </section>
""" + CTA + "</main>"

contact_main = "<main id=\"main\">" + PAGE_HERO % (
    "تواصل", "تواصل", "سطران يكفيان، ونرد بتقدير أولي.") + media(
    "ph-reception.webp", "المكتب", "برج آيريس باي، الطابق 30.", "مكتب 3008، شارع المستقبل، دبي.") + """
  <section class="section">
    <div class="wrap contact-grid">
      <div class="contact-body">
        <h2>بيانات المكتب.</h2>
        <ul class="contact-list">
          <li><span class="ci">هاتف</span><span class="cv"><a href="tel:+97143328182" dir="ltr">+971 4 332 8182</a></span></li>
          <li><span class="ci">واتساب</span><span class="cv"><a href="https://wa.me/971502959998" dir="ltr" rel="noopener">+971 50 295 9998</a></span></li>
          <li><span class="ci">البريد</span><span class="cv"><a href="mailto:info@fatmaalmoosa.com">info@fatmaalmoosa.com</a></span></li>
          <li><span class="ci">المكتب</span><span class="cv addr">برج آيريس باي، الطابق 30، مكتب 3008، دبي</span></li>
        </ul>
        <p class="demo-note">المراجعة الأولية مجانية حتى 30 دقيقة.</p>
      </div>

      <form class="contact-form" id="contact-form" novalidate>
        <div class="field">
          <label for="f-name">الاسم</label>
          <input id="f-name" name="name" type="text" autocomplete="name" required>
        </div>
        <div class="field-row">
          <div class="field">
            <label for="f-phone">الهاتف</label>
            <input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" required>
          </div>
          <div class="field">
            <label for="f-email">البريد الإلكتروني</label>
            <input id="f-email" name="email" type="email" autocomplete="email" dir="ltr">
          </div>
        </div>
        <div class="field">
          <label for="f-type">نوع المسألة</label>
          <select id="f-type" name="type">
            <option>عقد أو مسألة شركات</option>
            <option>نزاع أو تحكيم</option>
            <option>مسألة أفراد أو أسرة</option>
            <option>ملكية فكرية أو علامة تجارية</option>
            <option>عقار أو إيجار</option>
            <option>غير ذلك</option>
          </select>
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
""" + rail(GALLERY_RAIL, "صور") + rail(OFFICE_RAIL, "صور المكتب") + CTA + "</main>"

PAGES = {
    "index": ("مكتب استشارات قانونية في دبي | فاطمة للاستشارات القانونية",
              "مكتب استشارات قانونية في دبي: استشارات الشركات، مسائل الأفراد، والملكية الفكرية، بمستشارين قانونيين في الإمارات.",
              "/", index_main),
    "services": ("الخدمات | فاطمة للاستشارات القانونية",
                 "خدمات استشارية قانونية في دبي: العقود، الشركات، الأفراد، الملكية الفكرية، والتوثيق والتصديق.",
                 "/services.html", services_main),
    "about": ("من نحن | فاطمة للاستشارات القانونية",
              "مكتب استشارات قانونية محلي في دبي بمستشارين قانونيين في الإمارات.",
              "/about.html", about_main),
    "contact": ("تواصل | فاطمة للاستشارات القانونية",
                "هاتف وواتساب وبريد مكتب فاطمة للاستشارات القانونية في دبي.",
                "/contact.html", contact_main),
}

for name, (title, desc, url, main) in PAGES.items():
    html = HEAD.format(title=title, desc=desc, url=url) + main + FOOTER
    open(os.path.join(ROOT, name + ".html"), "w", encoding="utf-8").write(html)
    print("wrote", name, len(html))
