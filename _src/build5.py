# -*- coding: utf-8 -*-
"""Four-page Arabic site, mobile-first in the BSA archetype language."""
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
<link rel="preload" href="/assets/fonts/amiri-700-arabic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/hero-fog-poster.webp" as="image" fetchpriority="high">
<link rel="stylesheet" href="/assets/fonts.css">
<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/assets/arch.css">
</head>
<body>
<a class="m-skip" href="#main">تجاوز إلى المحتوى</a>

<header class="m-header" id="top">
  <div class="m-hdr">
    <a class="m-brand" href="/" aria-label="فاطمة للاستشارات القانونية — الصفحة الرئيسية">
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

<a class="wa-fab" href="https://wa.me/971502959998" rel="noopener" aria-label="واتساب">
  <svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3C9.4 3 4 8.4 4 15c0 2.1.6 4.1 1.6 5.9L4 29l8.3-1.6c1.7.9 3.7 1.4 5.7 1.4h.1c6.6 0 12-5.4 12-12S22.6 3 16 3zm0 21.8c-1.8 0-3.6-.5-5.1-1.4l-.4-.2-4.9 1 1-4.8-.2-.4c-1-1.6-1.5-3.4-1.5-5.2 0-5.4 4.4-9.8 9.9-9.8 5.4 0 9.8 4.4 9.8 9.8 0 5.5-4.4 9.9-9.8 9.9zm5.6-7.3c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.5-1.6-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.6c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5-.1-.2-.7-1.7-.9-2.3-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.9-.8 2.1-1.5.3-.8.3-1.4.2-1.5-.1-.2-.3-.2-.6-.4z"/></svg>
</a>
<script src="/app.js" defer></script>
<script src="/assets/arch.js" defer></script>
</body>
</html>
"""


def hero_video(display, line, kicker, poster="hero-fog-poster.webp", video="hero-dubai-fog.mp4"):
    return """
  <section class="m-hero">
    <img class="m-hero-poster" src="/assets/%s" alt="أبراج دبي ترتفع فوق الضباب عند الفجر" width="1920" height="1080" fetchpriority="high">
    <video class="m-hero-video" poster="/assets/%s" autoplay muted loop playsinline preload="auto" aria-hidden="true"><source src="/assets/%s" type="video/mp4"></video>
    <div class="m-hero-scrim" aria-hidden="true"></div>
    <div class="m-hero-in">
      <p class="m-kicker">%s</p>
      <h1 class="m-display">%s</h1>
      <p class="m-hero-line">%s</p>
      <a class="m-btn light" href="/contact.html">تواصل معنا</a>
    </div>
  </section>
""" % (poster, poster, video, kicker, display, line)


def page_hero(img, kicker, title, line):
    return """
  <section class="m-phero">
    <img src="/assets/%s" alt="" width="1200" height="800" fetchpriority="high">
    <div class="m-scrim" aria-hidden="true"></div>
    <div class="m-phero-in">
      <p class="m-kicker">%s</p>
      <h1>%s</h1>
      <p>%s</p>
    </div>
  </section>
""" % (img, kicker, title, line)


FIELDS = """
  <div class="m-fields" aria-label="مجالات العمل">
    <div class="m-fields-track"><span>عقود الشركات</span><i></i><span>نزاع تجاري</span><i></i><span>إنشاء ومقاولات</span><i></i><span>عمل وإقامة</span><i></i><span>ملكية فكرية</span><i></i><span>عقار وإيجار</span><i></i><span>ميراث وتركة</span><i></i><span>تحكيم ووساطة</span></div>
  </div>
"""


def focus(slides, label):
    """slides = [(img, alt, title, [rule, rule, rule])]"""
    arts = []
    for img, alt, title, rules in slides:
        lis = "".join('<li><span>%s</span></li>' % r for r in rules)
        arts.append("""      <article class="m-slide">
        <img src="/assets/%s" alt="%s" width="1200" height="900" loading="lazy">
        <div class="m-scrim" aria-hidden="true"></div>
        <div class="m-slide-in">
          <h2 class="m-slide-t">%s</h2>
          <ul class="m-rules">%s</ul>
        </div>
      </article>""" % (img, alt, title, lis))
    return """
  <section class="m-focus" data-slider aria-label="%s">
    <div class="m-track">
%s
    </div>
    <div class="m-dots" aria-hidden="true"></div>
    <div class="m-nav"><button type="button" class="m-prev" aria-label="السابق">&rsaquo;</button><button type="button" class="m-next" aria-label="التالي">&lsaquo;</button></div>
  </section>
""" % (label, "\n".join(arts))


def panel(img, alt, head, lines):
    arts = "".join("<p>%s</p>" % l for l in lines)
    return """
  <section class="m-block">
    <img class="m-bleed" src="/assets/%s" alt="%s" width="1200" height="800" loading="lazy">
    <div class="m-panel" data-slider>
      <h2>%s</h2>
      <div class="m-track"><article class="m-panel-slide">%s</article></div>
      <div class="m-dots" aria-hidden="true"></div>
      <div class="m-nav"><button type="button" class="m-prev" aria-label="السابق">&rsaquo;</button><button type="button" class="m-next" aria-label="التالي">&lsaquo;</button></div>
    </div>
  </section>
""" % (img, alt, head, arts)


def panel_slider(img, alt, head, lines):
    arts = "".join('<article class="m-panel-slide"><p>%s</p></article>' % l for l in lines)
    return """
  <section class="m-block">
    <img class="m-bleed" src="/assets/%s" alt="%s" width="1200" height="800" loading="lazy">
    <div class="m-panel" data-slider>
      <h2>%s</h2>
      <div class="m-track">%s</div>
      <div class="m-dots" aria-hidden="true"></div>
      <div class="m-nav"><button type="button" class="m-prev" aria-label="السابق">&rsaquo;</button><button type="button" class="m-next" aria-label="التالي">&lsaquo;</button></div>
    </div>
  </section>
""" % (img, alt, head, arts)


def statement(img, alt, text):
    return """
  <section class="m-statement">
    <img class="m-bleed" src="/assets/%s" alt="%s" width="1200" height="800" loading="lazy">
    <p class="m-statement-t">%s</p>
  </section>
""" % (img, alt, text)


def timeline(img, alt, cap, steps):
    lis = "".join('<li><span class="n">%s</span><span class="t">%s</span></li>' % s for s in steps)
    return """
  <section class="m-tl">
    <img class="m-bleed" src="/assets/%s" alt="%s" width="1200" height="800" loading="lazy">
    <div class="m-tl-scrim" aria-hidden="true"></div>
    <p class="m-tl-cap">%s</p>
    <ol class="m-tl-rail">%s</ol>
  </section>
""" % (img, alt, cap, lis)


def facts(items, head="أرقام"):
    arts = "".join(
        '<article class="m-facts-slide"><p class="m-num">%s</p><p class="m-facts-line">%s</p></article>' % (n, line)
        for n, line in items)
    return """
  <section class="m-facts" data-slider aria-label="%s">
    <h2>%s</h2>
    <div class="m-track">%s</div>
    <div class="m-dots" aria-hidden="true"></div>
    <div class="m-nav"><button type="button" class="m-prev" aria-label="السابق">&rsaquo;</button><button type="button" class="m-next" aria-label="التالي">&lsaquo;</button></div>
  </section>
""" % (head, head, arts)


def rail(items, label):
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

WORK_RAIL = [
    ("ph-deal-office.webp", "اجتماع عمل حول طاولة في مكتب", "عقود الشركات"),
    ("ph-handshake-c.webp", "مصافحة فوق مكتب بين مستندات", "الأفراد والعقارات"),
    ("ph-lawbook-close.webp", "كتاب قانوني مغلق على طاولة", "الملكية الفكرية"),
    ("ph-doc-sign.webp", "توقيع مستند بقلم على طاولة", "التوثيق والتصديق"),
    ("ph-handshake-a.webp", "مصافحة بين طرفين على طاولة اجتماع", "التحكيم والوساطة"),
    ("ph-docs-discuss.webp", "مستشارون مع عميلة حول طاولة مستندات", "الاستشارة العامة"),
    ("ph-boardroom.webp", "اجتماع في قاعة مكتبية", "العقود والتفاوض"),
    ("ph-meeting-modern.webp", "اجتماع عمل في مكتب", "الشركات والمؤسسات"),
    ("ph-docs-review.webp", "مراجعة عقود ومستندات على طاولة", "مراجعة المستندات"),
    ("ph-lawbook-podium.webp", "كتاب قانوني على منصة عرض", "المراجع القانونية"),
]

OFFICE_RAIL = [
    ("ph-office-interior.webp", "مكتب حديث بجدران زجاجية", "قاعة العمل"),
    ("ph-boardroom.webp", "اجتماع في قاعة مكتبية", "قاعة الاجتماعات"),
    ("ph-reception.webp", "استقبال مكتب حديث", "الاستقبال"),
    ("ph-lobby-e.webp", "ردهة مكتب حديثة", "الردهة"),
    ("ph-meeting-modern.webp", "اجتماع عمل في مكتب", "غرفة المشورة"),
    ("ph-boardroom-team.webp", "فريق عمل في قاعة اجتماعات", "الفريق"),
    ("ph-meeting-modern2.webp", "اجتماع عمل في مكتب حديث", "الاجتماعات"),
    ("ph-glass-meeting.webp", "اجتماع أمام لوح زجاجي", "ورشة العمل"),
]

GALLERY_RAIL = [
    ("ph-book-binder.webp", "كتاب قانوني مفتوح على مكتب", "المراجع"),
    ("ph-lawbook-desk.webp", "كتاب قانوني على مكتب خشبي", "المكتبة"),
    ("ph-dubai-building.webp", "واجهة مبنى في دبي", "دبي"),
    ("ph-dubai-facade.webp", "واجهة زجاجية مبنى حديث", "المدينة"),
    ("ph-books-shelf.webp", "رفوف كتب في مكتبة", "الرفوف"),
    ("ph-dubai-facade2.webp", "واجهة معدنية مبنى حديث", "العمارة"),
    ("ph-books-legal.webp", "كتب قانونية متراصة", "المجلدات"),
    ("ph-facade-geo.webp", "واجهة هندسية لمبنى", "المدينة"),
    ("ph-dubai-white.webp", "مبنى أبيض في دبي", "المباني"),
    ("ph-facade-color.webp", "واجهة مبنى ملوّنة", "العمارة"),
]

# ---------------- page bodies ----------------
index_main = hero_video(
    "قبل أن توقّع،<br>اعرف موقفك.",
    "استشارات قانونية في دبي، للشركات والأفراد.",
    "مكتب استشارات قانونية · دبي") + FIELDS + focus([
    ("ph-boardroom.webp", "اجتماع في قاعة مكتبية", "ما يحرّكنا",
     ["وضوح قبل التوقيع", "رأي مكتوب لا شفوي", "لا وعود بالنتيجة"]),
    ("ph-docs-review.webp", "مراجعة عقود على طاولة", "كيف نعمل",
     ["نقرأ الملف كاملاً", "نحدد الخطر أولاً", "نسلّم الرأي مكتوباً"]),
    ("ph-glass-meeting.webp", "اجتماع أمام لوح زجاجي", "أين نقف",
     ["استشارة لا مرافعة", "عقود وتوثيق", "تحكيم ووساطة"]),
], "ما يحرّكنا") + panel_slider(
    "ph-dubai-facade2.webp", "واجهة معدنية لمبنى حديث", "ما يميّزنا",
    ["نقرأ قبل أن نكتب.", "الرأي يصل مكتوباً.", "الوقت يُحسب بالساعة."]) + statement(
    "ph-office-interior.webp", "مكتب حديث بجدران زجاجية",
    "الاستشارة<br>تبدأ قبل<br>التوقيع.") + timeline(
    "ph-dubai-white.webp", "مبنى أبيض في دبي",
    "برج آيريس باي، الطابق 30، مكتب 3008.",
    [("01", "الاتصال"), ("02", "إرسال المستندات"), ("03", "جلسة الاستشارة"), ("04", "خطة مكتوبة")]) + facts([
    ("25", "شخصاً في فريق المكتب."),
    ("30", "الطابق في برج آيريس باي."),
    ("2", "لغتا العمل: العربية والإنجليزية."),
]) + rail(WORK_RAIL, "مجالات العمل") + rail(OFFICE_RAIL, "صور المكتب") + rail(
    GALLERY_RAIL, "صور") + TEAM + CTA + "</main>"

services_main = page_hero(
    "ph-doc-sign.webp", "الخدمات", "ما نقدّمه.", "استشارة مكتوبة، عقد مراجَع، توثيق.") + """
  <section class="m-sec">
    <ul class="m-chips">
      <li>عقود الشركات</li><li>نزاع تجاري</li><li>ملكية فكرية</li><li>عقار وإيجار</li>
      <li>عمل وإقامة</li><li>ميراث وتركة</li><li>توثيق وتصديق</li><li>تحكيم ووساطة</li>
    </ul>
  </section>
""" + focus([
    ("ph-doc-sign.webp", "توقيع مستند على طاولة", "العقود",
     ["صياغة ومراجعة", "قراءة قبل التوقيع", "توضيح الالتزامات"]),
    ("ph-boardroom-team.webp", "فريق في قاعة اجتماعات", "الشركات",
     ["تأسيس وهيكلة", "قرارات الشركاء", "عقود تجارية"]),
    ("ph-lawbook-close.webp", "كتاب قانوني على طاولة", "الأفراد",
     ["عقار وإيجار", "عمل وإقامة", "ميراث وتركة"]),
], "الخدمات") + rail(WORK_RAIL, "مجالات العمل") + panel_slider(
    "ph-dubai-facade.webp", "واجهة زجاجية لمبنى", "كيف نسلّم العمل",
    ["رأي مكتوب.", "مستندات مرتّبة.", "خطة تنفيذ."]) + statement(
    "ph-lawbook-desk.webp", "كتاب قانوني على مكتب",
    "كل خدمة<br>تنتهي<br>بمستند.") + facts([
    ("30", "دقيقة للمراجعة الأولى."),
    ("2", "لغتا العمل: العربية والإنجليزية."),
    ("1", "مستشار مسؤول عن الملف."),
]) + rail(GALLERY_RAIL, "صور") + CTA + "</main>"

about_main = hero_video(
    "من نحن.<br>مكتب استشاري.",
    "مستشارون قانونيون في دبي، للشركات والأفراد.",
    "من نحن", poster="about-film-poster.jpg", video="about-film.mp4") + focus([
    ("ph-docs-discuss.webp", "مستشارون مع عميلة", "المكتب",
     ["استشاري في دبي", "عربية وإنجليزية", "عمل مكتوب ومنظّم"]),
    ("ph-reception.webp", "استقبال مكتب حديث", "العنوان",
     ["برج آيريس باي", "الطابق 30، مكتب 3008", "شارع المستقبل"]),
    ("ph-books-legal.webp", "كتب قانونية", "المراجع",
     ["متابعة التشريع", "سوابق عملية", "رأي مبني على النص"]),
], "من نحن") + statement(
    "ph-books-shelf.webp", "رفوف كتب في مكتبة",
    "نقرأ<br>ثم<br>نكتب.") + TEAM + panel_slider(
    "ph-dubai-facade2.webp", "واجهة معدنية لمبنى حديث", "ما يميّزنا",
    ["لا وعود بالنتيجة.", "لا مرافعة في المحاكم.", "استشارة فقط."]) + timeline(
    "ph-dubai-building.webp", "واجهة مبنى في دبي",
    "برج آيريس باي، الطابق 30، مكتب 3008.",
    [("01", "الاتصال"), ("02", "إرسال المستندات"), ("03", "جلسة الاستشارة"), ("04", "خطة مكتوبة")]) + facts([
    ("25", "شخصاً في فريق المكتب."),
    ("30", "الطابق في برج آيريس باي."),
    ("2", "لغتا العمل: العربية والإنجليزية."),
]) + rail(OFFICE_RAIL, "صور المكتب") + rail(GALLERY_RAIL, "صور") + CTA + "</main>"

contact_main = page_hero(
    "ph-reception.webp", "تواصل", "تواصل.", "سطران يكفيان، ونرد بتقدير أولي.") + """
  <section class="m-sec">
    <div class="wrap contact-grid">
      <div class="contact-body">
        <h2>بيانات المكتب.</h2>
        <ul class="contact-list">
          <li><span class="ci">هاتف</span><span class="cv"><a href="tel:+97143328182" dir="ltr">+971 4 332 8182</a></span></li>
          <li><span class="ci">واتساب</span><span class="cv"><a href="https://wa.me/971502959998" dir="ltr" rel="noopener">+971 50 295 9998</a></span></li>
          <li><span class="ci">البريد</span><span class="cv"><a href="mailto:info@fatmaalmoosa.com">info@fatmaalmoosa.com</a></span></li>
          <li><span class="ci">المكتب</span><span class="cv addr">برج آيريس باي، الطابق 30، مكتب 3008، دبي</span></li>
        </ul>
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
""" + panel_slider(
    "ph-dubai-facade.webp", "واجهة زجاجية لمبنى", "قبل الاتصال",
    ["نجيب على الاستفسار.", "الاستشارة بالساعة.", "الملفات بسرية."]) + timeline(
    "ph-dubai-building.webp", "واجهة مبنى في دبي",
    "برج آيريس باي، الطابق 30، مكتب 3008.",
    [("01", "الاتصال"), ("02", "إرسال المستندات"), ("03", "جلسة الاستشارة"), ("04", "خطة مكتوبة")]) + rail(
    GALLERY_RAIL, "صور") + rail(OFFICE_RAIL, "صور المكتب") + CTA + "</main>"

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
    html = HEAD.format(title=title, desc=desc, url=url) + '<main id="main">' + main + FOOTER
    open(os.path.join(ROOT, name + ".html"), "w", encoding="utf-8").write(html)
    print("wrote", name, len(html))
