#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Grayscale palette + BSA-level home page rewrite (short copy, image cards,
video slots). Applies to index.html; English strings collected in EN below."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
s = open("index.html", encoding="utf-8").read()
orig = s
EN = {}


def rep(old, new, en=None, ar_for_en=None):
    global s
    assert old in s, "MISSING: " + old[:70]
    s = s.replace(old, new, 1)
    if en is not None:
        key = ar_for_en if ar_for_en is not None else new
        EN[key] = en


# ------------------------------------------------------------------ hero
hero_new = '''  <section class="hero has-video">
    <div class="hero-media">
      <img class="hero-bg" src="/assets/hero-tower.webp" alt="برجان زجاجيان حديثان في دبي" width="1800" height="1010" fetchpriority="high" decoding="async">
      <!-- مكان فيديو الهيرو: أضف <source src="/assets/hero.mp4" type="video/mp4"> داخل الوسم التالي ثم أزل class="has-video" عن القسم ليعمل الفيديو -->
      <video class="hero-video" poster="/assets/hero-tower.webp" muted loop playsinline preload="none" aria-hidden="true"></video>
    </div>
    <div class="hero-scrim" aria-hidden="true"></div>
    <div class="wrap hero-inner">
      <p class="eyebrow eyebrow-light">مكتب محاماة واستشارات قانونية · دبي</p>
      <h1>قبل أن توقّع،<br>اعرف موقفك.</h1>
      <p class="hero-lead">محامون مرخّصون في الإمارات، وحق مرافعة أمام محاكم الدولة.</p>
      <div class="hero-actions">
        <a class="btn btn-light btn-lg" href="/appointment.html">احجز موعداً</a>
        <a class="btn btn-outline btn-lg" href="/services.html">الخدمات</a>
      </div>
      <p class="hero-note">مراجعة أولية مجانية · 30 دقيقة</p>
    </div>
  </section>'''
EN["مكتب محاماة واستشارات قانونية · دبي"] = "Law firm and legal consultancy · Dubai"
EN["محامون مرخّصون في الإمارات، وحق مرافعة أمام محاكم الدولة."] = \
    "Lawyers licensed in the UAE, with rights of audience before the state courts."
EN["مراجعة أولية مجانية · 30 دقيقة"] = "Free first review · 30 minutes"
s = re.sub(r'  <section class="hero">.*?</section>\n', hero_new + "\n", s, count=1, flags=re.S)
assert 'class="hero has-video"' in s

# ------------------------------------------------------------------ strip
for old, new, en in [
    ("مراجعة أولية مجانية للقضية، بما لا يزيد على نصف ساعة", "مراجعة أولية مجانية للقضية", "A free first review of the matter"),
    ("استشارة تفصيلية مع صاحبة المكتب، ويُخصم أجرها إن كُلّف المكتب بالقضية خلال أسبوع",
     "استشارة تفصيلية مع صاحبة المكتب", "A detailed consultation with the firm's principal"),
    ("لغتا العمل، والمستندات تُراجع بأي منهما", "لغتا العمل في المكتب", "The firm's two working languages"),
    ("بوصفه مكتب محامياً محلياً في دبي", "بوصفه مكتباً محلياً في دبي", "As a local firm in Dubai"),
    ("بوصفه مكتب محاماة محلياً في دبي", "بوصفه مكتباً محلياً في دبي", "As a local firm in Dubai"),
]:
    if old in s:
        rep(old, new, en)

# ------------------------------------------------------------------ services
svc_start = s.index('  <section class="section" id="services">')
svc_end = s.index('  <section class="section" id="router">')
svc_new = '''  <section class="section" id="services">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow">الخدمات</p>
        <h2>سبع خدمات</h2>
      </header>

      <div class="svc-cards">
        <article class="svc-card">
          <figure><img src="/assets/photo-meeting.webp" alt="قاعة اجتماعات في مكتب" width="900" height="675" loading="lazy" decoding="async"></figure>
          <h3>خدمات الشركات</h3>
          <p class="svc-line">عقود ونزاعات وعمل.</p>
          <ul>
            <li><a href="/corporate.html">استشارات قانونية وخدمات للشركات</a></li>
            <li><a href="/services.html">إعداد الوثائق القانونية</a></li>
            <li><a href="/corporate.html#employment">مركز خدمة توافق أصحاب العمل والعمال</a></li>
          </ul>
        </article>

        <article class="svc-card">
          <figure><img src="/assets/photo-lawbook.webp" alt="كتاب قانون على مكتب خشبي" width="900" height="675" loading="lazy" decoding="async"></figure>
          <h3>الأفراد والعقارات</h3>
          <p class="svc-line">عقار وميراث واستشارة عامة.</p>
          <ul>
            <li><a href="/private.html">الاستشارات العامة وتقديم المشورة القانونية</a></li>
          </ul>
          <div class="chip-links svc-chips">
            <a href="/private.html#realestate">عقار وإيجار</a>
            <a href="/private.html#inheritance">ميراث وتركة</a>
            <a href="/private.html#insurance">تأمين</a>
            <a href="/private.html#poa">وكالة</a>
          </div>
        </article>

        <article class="svc-card">
          <figure><img src="/assets/photo-documents.webp" alt="توقيع مستندات على مكتب" width="900" height="675" loading="lazy" decoding="async"></figure>
          <h3>الملكية الفكرية</h3>
          <p class="svc-line">علامات وبراءات ومصنفات.</p>
          <ul>
            <li><a href="/ip.html#trademark">وكيل تسجيل العلامات التجارية</a></li>
            <li><a href="/ip.html#patent">وكيل براءات الاختراع والملكية الصناعية</a></li>
            <li><a href="/ip.html#copyright">وكيل تسجيل المصنفات الفكرية</a></li>
          </ul>
        </article>
      </div>

      <div class="svc-actions">
        <a class="btn btn-solid" href="/appointment.html">احجز موعداً</a>
        <a class="btn btn-outline" href="/case-review.html">مراجعة قضية</a>
      </div>
    </div>
  </section>

  <section class="section section-tint" id="office-film">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow">فيديو</p>
        <h2>المكتب في دقيقة</h2>
      </header>
      <!-- مكان الفيديو: استبدل الصورة بوسم <video controls poster="/assets/desk.webp"><source src="/assets/office.mp4" type="video/mp4"></video> -->
      <div class="video-block" role="img" aria-label="مكان فيديو المكتب، نسبة 16:9">
        <img src="/assets/desk.webp" alt="" aria-hidden="true" width="1700" height="956" loading="lazy" decoding="async">
        <span class="video-play" aria-hidden="true"><i></i></span>
      </div>
      <p class="video-cap">فيديو المكتب · 16:9</p>
    </div>
  </section>

'''
s = s[:svc_start] + svc_new + s[svc_end:]
for ar, en in [
    ("سبع خدمات", "Seven services"),
    ("خدمات الشركات", "Corporate services"),
    ("عقود ونزاعات وعمل.", "Contracts, disputes and employment."),
    ("استشارات قانونية وخدمات للشركات", "Legal advice and corporate services"),
    ("إعداد الوثائق القانونية", "Legal document drafting"),
    ("مركز خدمة توافق أصحاب العمل والعمال", "Employer-employee reconciliation service centre"),
    ("الأفراد والعقارات", "Individuals and property"),
    ("عقار وميراث واستشارة عامة.", "Property, inheritance and general advice."),
    ("الاستشارات العامة وتقديم المشورة القانونية", "General consultations and legal advice"),
    ("الملكية الفكرية", "Intellectual property"),
    ("علامات وبراءات ومصنفات.", "Trademarks, patents and copyright."),
    ("وكيل تسجيل العلامات التجارية", "Trademark registration agent"),
    ("وكيل براءات الاختراع والملكية الصناعية", "Patent and industrial property agent"),
    ("وكيل تسجيل المصنفات الفكرية", "Copyright registration agent"),
    ("فيديو", "Video"),
    ("المكتب في دقيقة", "The firm in a minute"),
    ("مكان فيديو المكتب، نسبة 16:9", "Office video slot, 16:9"),
    ("فيديو المكتب · 16:9", "Office film · 16:9"),
    ("قاعة اجتماعات في مكتب", "A meeting room in an office"),
    ("كتاب قانون على مكتب خشبي", "A law book on a wooden desk"),
    ("توقيع مستندات على مكتب", "Documents being signed at a desk"),
]:
    EN[ar] = en

# ------------------------------------------------------------------ router header
rep('''        <p class="eyebrow">ابدأ من هنا</p>
        <h2>اعرف أين تقع مسألتك في نقرة واحدة.</h2>
        <p class="lead">اختر المسألة أو القطاع، لتصل مباشرة إلى الخدمة التي تخصك، بلا تنقّل في قوائم طويلة.</p>''',
    '''        <p class="eyebrow">ابدأ من هنا</p>
        <h2>أين مسألتك؟</h2>''',
    "Where is your matter?")

# ------------------------------------------------------------------ about
about_start = s.index('  <section class="section section-tint" id="about">')
about_end = s.index('  <section class="section section-tint" id="team">')
about_new = '''  <section class="section section-tint" id="about">
    <div class="wrap about-grid">
      <figure class="about-media">
        <img src="/assets/about-library.webp" alt="مكتبة مكتب قانوني: رفوف كتب ومكتب عمل خلف زجاج" width="1000" height="1250" loading="lazy" decoding="async">
      </figure>
      <div class="about-body">
        <p class="eyebrow">عن المكتب</p>
        <h2>مكتب محلي في دبي.</h2>
        <p>نعمل مع الشركات والأفراد، من قراءة عقد إلى نزاع أمام المحاكم.</p>
        <ul class="chips">
          <li>استشارات الشركات</li>
          <li>تسوية النزاعات</li>
          <li>مسائل الأفراد والأسرة</li>
          <li>الملكية الفكرية</li>
        </ul>
        <a class="btn btn-outline" href="/about.html">عن المكتب</a>
      </div>
    </div>
  </section>

'''
s = s[:about_start] + about_new + s[about_end:]
for ar, en in [
    ("مكتب محلي في دبي.", "A local firm in Dubai."),
    ("نعمل مع الشركات والأفراد، من قراءة عقد إلى نزاع أمام المحاكم.",
     "We work with companies and individuals, from reading a contract to a dispute before the courts."),
]:
    EN[ar] = en

# ------------------------------------------------------------------ expertise header
rep('''        <p class="eyebrow">الخبرات</p>
        <h2>اثنتا عشرة مسألة، ولكل واحدة شرحها.</h2>
        <p class="lead">كل سطر يقودك إلى شرح الخدمة نفسها، لا إلى صفحة عامة. والقائمة ليست كل ما يتولّاه المكتب، لكنها أكثر ما يُسأل عنه.</p>''',
    '''        <p class="eyebrow">الخبرات</p>
        <h2>مجالات العمل</h2>''',
    "Fields of work")

# ------------------------------------------------------------------ approach
rep('''        <p class="eyebrow">كيف نبدأ العمل على ملفك</p>
        <h2>خمس خطوات، تعرف فيها أين وصل ملفك.</h2>
        <p class="lead">نفس الخطوات في كل ملف، من أول رسالة إلى آخر تحديث، بلا مفاجآت في النطاق أو الأتعاب.</p>''',
    '''        <p class="eyebrow">كيف نبدأ العمل على ملفك</p>
        <h2>خمس خطوات</h2>''',
    "Five steps")

for old, new, en in [
    ("تكتب سطرين عن الموضوع عبر النموذج أو واتساب، ونرد بتقدير أولي: هل المسألة من اختصاص المكتب، وما المستندات المطلوبة، وهل تحتاج استشارة أم لا.",
     "سطران عن الموضوع، ونرد بتقدير أولي.", "Two lines about the matter, and we reply with a first assessment."),
    ("ترسل المستندات الأساسية، ونتحقق من عدم وجود تعارض مصالح قبل قبول الملف. ما يُرسل في هذه المرحلة يبقى ضمن التزامات السرية المهنية.",
     "نفحص تعارض المصالح قبل قبول الملف.", "We run a conflicts check before accepting the file."),
    ("نحدد المسار المناسب: إخطار أو تفاوض أو تقديم أمام الجهة المختصة، مع الاختصاص والمواعيد الإجرائية والخيارات والمخاطر المتوقعة.",
     "إخطار أو تفاوض أو تقديم أمام الجهة المختصة.", "Notice, negotiation, or filing with the competent authority."),
    ("نطاق العمل والأتعاب والمصروفات الخارجية تُكتب في اتفاق قبل البدء، ولا يبدأ العمل قبل موافقتك المكتوبة.",
     "النطاق والأتعاب مكتوبان قبل البدء.", "Scope and fees are in writing before we start."),
    ("تحديث دوري بما يستجد، ونسخة من المستندات المقدمة، ونقطة تواصل واحدة تعرف منها أين وصلت المسألة.",
     "تحديث دوري ونقطة تواصل واحدة.", "Regular updates and one point of contact."),
    ("مراجعة أولية للقضية حتى 30 دقيقة، قبل أي التزام أو أجر.", "مراجعة أولية حتى 30 دقيقة.", "A first review of up to 30 minutes."),
    ("التعامل مع ما يُرسل إلينا يخضع لالتزامات المهنة، ويُطلب منك ألا ترسل ما هو شديد الحساسية إلا عند الحاجة.",
     "كل ما يُرسل إلينا يخضع لالتزامات المهنة.", "Everything you send us is covered by professional duties."),
    ("لا نضمن حكماً أو تسوية أو تسجيلاً أو تحصيلاً؛ النتيجة تعتمد على الوقائع والأدلة وإجراءات الجهة المختصة.",
     "لا نضمن حكماً أو تسوية أو تسجيلاً.", "We do not guarantee a judgment, a settlement or a registration."),
]:
    rep(old, new, en)

# ------------------------------------------------------------------ faq
rep('''        <p class="eyebrow">أسئلة شائعة</p>
        <h2>إجابات قبل أن تسأل.</h2>
        <p class="lead">ستة أسئلة تُسأل كثيراً، بإجابات صريحة، وبلا وعود بنتيجة.</p>''',
    '''        <p class="eyebrow">أسئلة شائعة</p>
        <h2>إجابات قصيرة</h2>''',
    "Short answers")

for old, new, en in [
    ("نعم. المراجعة الأولية تتم قبل أي تكليف: نقرأ المستندات ونقول إن كانت المسألة من اختصاص المكتب. إرسال الطلب أو المستندات لا ينشئ علاقة وكالة، ولا يُلزم المكتب بقبول الملف؛ القبول يكون بموافقة مكتوبة بعد المراجعة وفحص التعارض.",
     "نعم، قبل أي تكليف. إرسال الطلب لا يُنشئ وكالة ولا يُلزم المكتب بالقبول.",
     "Yes, before any engagement. Sending a request creates no agency and does not commit the firm to accept."),
    ("نعم، على الرقم +971 50 295 9998. زر واتساب في الموقع يفتح المحادثة برسالة جاهزة تذكر أنك وصلت من الموقع، وبعدها تكتب ملخص موضوعك. واتساب مناسب للاستفسارات الأولية وترتيب المواعيد، أما المستندات الحساسة فيُتفق على طريقة إرسالها بعد قبول الملف.",
     "نعم، على +971 50 295 9998. واتساب للاستفسار وترتيب المواعيد.",
     "Yes, on +971 50 295 9998. WhatsApp is for enquiries and booking appointments."),
    ("نعم للاثنين. خدمات الشركات تشمل العقود والنزاعات التجارية والعمل والإقامة والملكية الفكرية، وخدمات الأفراد تشمل العقارات والإيجار والميراث والتأمين والوكالات.",
     "نعم للاثنين: شركات وأفراد.", "Yes, both: companies and individuals."),
    ("لا. نتائج القضايا تعتمد على الوقائع والأدلة والمواعيد وإجراءات المحكمة أو الجهة المختصة وأطراف أخرى، وكلها خارج سيطرة المكتب.",
     "لا. النتيجة تعتمد على الوقائع والأدلة وإجراءات الجهة المختصة.",
     "No. The outcome depends on the facts, the evidence and the authority's procedure."),
    ("تُحدد بعد معرفة نطاق العمل: أتعاب ثابتة لمهمة محددة، أو بالساعة للاستشارات، أو على مراحل في الملفات الطويلة، إضافة إلى المصروفات الخارجية مثل رسوم الجهات والترجمة. كل ذلك يُكتب في اتفاق قبل البدء.",
     "حسب النطاق: ثابتة أو بالساعة أو على مراحل، وتُكتب قبل البدء.",
     "By scope: fixed, hourly or staged, agreed in writing before we start."),
    ("تختلف المدة بحسب تعقيد المسألة، ودرجة الاستعجال، وجودة الأدلة، وما إذا كان الملف قد يُسوّى في مرحلة مبكرة.",
     "تختلف بحسب تعقيد المسألة وجودة الأدلة.",
     "It varies with the complexity of the matter and the quality of the evidence."),
]:
    rep(old, new, en)

# ------------------------------------------------------------------ offices
rep('''        <p class="eyebrow">المكاتب والتواصل</p>
        <h2>مكتب دبي، وما تبقّى من البيانات محجوز.</h2>
        <p class="lead">بيانات المكتب أدناه منشورة على الموقع الرسمي للمكتب. الفروع الأخرى وساعات العمل تظهر كمكان محجوز حتى ترسلها الإدارة، ولا تُكتب من عندنا.</p>''',
    '''        <p class="eyebrow">المكاتب والتواصل</p>
        <h2>مكتب دبي</h2>
        <p class="lead">بيانات المكتب منشورة على موقعه الرسمي.</p>''',
    "The office details are published on the firm's official site.")
rep("لم تُضف بيانات فرع ثانٍ بعد. تُكتب هنا عند تأكيد المكتب لفرع آخر، بعنوانه ورقمه.",
    "مكان محجوز لفرع آخر.", "Reserved for another office.")
rep("لم تُعلن ساعات الاستقبال بعد. تُضاف هنا عند تأكيدها، مع بيان ما إذا كانت المواعيد عن بُعد متاحة.",
    "مكان محجوز لساعات العمل.", "Reserved for office hours.")
rep("كل رقم أو عنوان في هذه الصفحة منشور على الموقع الرسمي للمكتب، وما لم يُنشر يظهر كمكان محجوز.",
    "كل رقم أو عنوان هنا منشور على موقع المكتب الرسمي.",
    "Every number and address here is published on the firm's official site.")

# ------------------------------------------------------------------ contact
rep('''        <p class="eyebrow">تواصل</p>
        <h2>أرسل الموضوع، وسنقول لك بصراحة إن كان المكتب هو الجهة المناسبة.</h2>
        <p class="lead">اكتب سطرين عن المسألة. سنرد بتقدير أولي: هل المكتب مناسب لها، وما المستندات المطلوبة، وكيف تُحسب الأتعاب.</p>''',
    '''        <p class="eyebrow">تواصل</p>
        <h2>أرسل الموضوع.</h2>
        <p class="lead">سطران يكفيان، ونرد بتقدير أولي.</p>''',
    "Two lines are enough, and we reply with a first assessment.")
rep("المراجعة الأولية للقضية مجانية ولا تتجاوز 30 دقيقة. إرسال النموذج لا ينشئ علاقة وكالة ولا يُلزمك بأي أجر.",
    "المراجعة الأولية مجانية حتى 30 دقيقة. إرسال النموذج لا يُنشئ وكالة.",
    "The first review is free, up to 30 minutes. Sending the form creates no agency.")

# ------------------------------------------------------------------ cta
rep("<p>أرسله قبل التوقيع، لا بعده. المراجعة في هذه المرحلة أرخص من أي نزاع.</p>",
    "<p>أرسله قبل التوقيع، لا بعده.</p>", "Send it before you sign, not after.")

assert s != orig
open("index.html", "w", encoding="utf-8").write(s)
json.dump(EN, open("_src/en_home.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("html rewritten, EN entries:", len(EN))
