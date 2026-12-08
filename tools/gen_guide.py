"""Generates src/pages/user-guide.html (run before build.py)."""
import json
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src" / "pages"
C = lambda k, t: f'<span class="tz-chip tz-chip-{k}">{t}</span>'

SECTIONS = [  # id, icon, title, minutes
    ("start", "bi-flag", "ابدأ من هنا", 3), ("how", "bi-diagram-3", "كيف تعمل تسعير", 2), ("products", "bi-box-seam", "إدارة المنتجات", 4),
    ("requests", "bi-inbox", "الطلبات الواردة", 3), ("conversations", "bi-chat-left-text", "المحادثات ومراحلها", 4),
    ("special", "bi-file-earmark-text", "طلبات التسعير الخاصة", 3), ("tenders", "bi-briefcase", "المناقصات", 5),
    ("commission", "bi-receipt", "عمولة تسعير", 3), ("profile", "bi-building", "ملف المنشأة والتوثيق", 3),
    ("team", "bi-people", "الفريق والأمان", 2), ("glossary", "bi-book", "المصطلحات", 2), ("faq", "bi-question-circle", "أسئلة شائعة", 3)]

def steps(items):
    return '<ol class="tz-gsteps">' + "".join(f"<li><b>{t}</b>{f'<p>{d}</p>' if d else ''}</li>" for t, d in items) + "</ol>"
def call(kind, icon, text): return f'<div class="tz-callout is-{kind}"><i class="bi {icon}" aria-hidden="true"></i><p>{text}</p></div>'
def tip(t): return call("tip", "bi-lightbulb", f"<strong>نصيحة:</strong> {t}")
def warn(t): return call("warn", "bi-exclamation-triangle", f"<strong>انتبه:</strong> {t}")
def go(href, label): return f'<a class="tz-btn tz-btn-secondary tz-btn-sm" href="{href}">{label}<i class="bi bi-arrow-left" aria-hidden="true"></i></a>'
def helpful(sid):
    return ''

def sec(sid, body, sub, actions=""):
    _, icon, title, mins = next(s for s in SECTIONS if s[0] == sid)
    return f"""          <section class="tz-gsec" id="{sid}" aria-labelledby="{sid}-h">
            <header class="tz-gsec-head"><span class="tz-gsec-ic" aria-hidden="true"><i class="bi {icon}"></i></span><div><h2 id="{sid}-h">{title}</h2><p>{sub}</p></div></header>
{body}
            {f'<footer class="tz-gsec-foot"><div class="d-flex flex-wrap gap-2">{actions}</div></footer>' if actions else ''}
          </section>"""

HUB = """      <nav class="tz-hubnav" aria-label="مركز المساعدة">
        <a href="user-guide.html" class="is-on" aria-current="page"><i class="bi bi-journal-text" aria-hidden="true"></i>دليل الاستخدام</a>
        <a href="support.html"><i class="bi bi-headset" aria-hidden="true"></i>طلبات الدعم <span class="tz-count">2</span></a>
        <label class="tz-hubnav-chat" for="help-open"><i class="bi bi-chat-dots" aria-hidden="true"></i>محادثة فورية</label>
      </nav>
"""
SCRIPT = r'''      <script>
        /* UI only: highlight the contents item of the section being read.
           Without JS the contents list still works as plain anchor links. */
        (function () {
          var links = Array.prototype.slice.call(document.querySelectorAll('.tz-toc a[href^="#"]'));
          var secs = Array.prototype.slice.call(document.querySelectorAll('.tz-gsec[id]'));
          if (!links.length || !secs.length) return;
          var current = null, ticking = false;
          function update() {
            ticking = false;
            var line = 140, id = secs[0].id;
            secs.forEach(function (s) { if (s.getBoundingClientRect().top <= line) id = s.id; });
            if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) id = secs[secs.length - 1].id;
            if (id === current) return;
            current = id;
            links.forEach(function (a) {
              var on = a.getAttribute('href') === '#' + id;
              a.classList.toggle('is-active', on);
              if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
            });
          }
          window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
          window.addEventListener('hashchange', update);
          update();
        })();
      </script>
'''

def page():
    toc = "".join(f'<li><a href="#{sid}"><i class="bi {ic}" aria-hidden="true"></i>{t}</a></li>' for sid, ic, t, _ in SECTIONS)
    topics = "".join(f'<a class="tz-topic" href="#{sid}"><span class="tz-gsec-ic" aria-hidden="true"><i class="bi {ic}"></i></span><b>{t}</b><small>{d}</small></a>' for sid, ic, t, d in [
        ("products", "bi-box-seam", "إضافة منتج", "5 طرق، منها اعتماد والمحتوى المحلي"),
        ("conversations", "bi-chat-left-text", "مراحل المحادثة", "متى تظهر معلومات التواصل؟"),
        ("tenders", "bi-briefcase", "تقديم عرض على مناقصة", "من القرار إلى التقديم"),
        ("commission", "bi-receipt", "دفع العمولة", "التصريح والفاتورة والدفع")])

    start = f"""            <div class="tz-gcheck">
              <div class="tz-gcheck-head"><b>إعداد حسابك</b><span>3 من 5 مكتملة</span></div>
              <div class="tz-bar-track" aria-label="اكتمال الإعداد 60٪"><div class="tz-bar-fill" style="width:60%"></div></div>
              <ul>
                <li class="is-ok"><i class="bi bi-check-circle-fill" aria-hidden="true"></i><span>أكمل ملف المنشأة ووثّقه</span><a href="profile.html">عرض</a></li>
                <li class="is-ok"><i class="bi bi-check-circle-fill" aria-hidden="true"></i><span>أضف أول 10 منتجات</span><a href="products.html">عرض</a></li>
                <li class="is-ok"><i class="bi bi-check-circle-fill" aria-hidden="true"></i><span>حدّد مناطق التغطية</span><a href="settings.html">عرض</a></li>
                <li><i class="bi bi-circle" aria-hidden="true"></i><span>ادعُ زملاءك إلى الفريق</span><a href="settings.html">ابدأ</a></li>
                <li><i class="bi bi-circle" aria-hidden="true"></i><span>فعّل المصادقة الثنائية</span><a href="settings.html">ابدأ</a></li>
              </ul>
            </div>
            {tip("كلما اكتمل ملفك وزادت منتجاتك، ظهرت لعملاء أكثر ووصلتك طلبات تسعير خاصة ومناقصات من إدارة المنصة.")}"""

    how = """            <ol class="tz-flow" aria-label="رحلة البيع على تسعير">
              <li><span><i class="bi bi-search" aria-hidden="true"></i></span><b>العميل يطلب</b><small>يرسل طلب تسعير لمنتج في كتالوجك</small></li>
              <li><span><i class="bi bi-reply" aria-hidden="true"></i></span><b>أنت ترد</b><small>بسعرك وشروط التوريد</small></li>
              <li><span><i class="bi bi-chat-dots" aria-hidden="true"></i></span><b>تتحادثان</b><small>3 مراحل حتى تبادل معلومات التواصل</small></li>
              <li><span><i class="bi bi-check2-all" aria-hidden="true"></i></span><b>تتم الصفقة</b><small>خارج المنصة بينك وبين العميل</small></li>
              <li><span><i class="bi bi-receipt" aria-hidden="true"></i></span><b>تصرّح بالبيع</b><small>وتدفع عمولة 1٪ شهريًا</small></li>
            </ol>
            <p class="tz-gp">إلى جانب طلبات العملاء، ترسل إدارة المنصة فرصًا مباشرة: <a href="#special">طلبات تسعير خاصة</a> و<a href="#tenders">مناقصات</a>، لها مواعيد قرار محددة.</p>"""

    products = f"""            <p class="tz-gp">اختر طريقة الإضافة الأنسب لعدد منتجاتك ومصدر بياناتها:</p>
            <div class="tz-table-wrap tz-bordered mb-3"><table class="tz-table">
              <thead><tr><th>الطريقة</th><th>تناسبك إذا</th><th>الوقت</th></tr></thead>
              <tbody>
                <tr><td class="fw-medium">يدويًا</td><td>منتج جديد أو قليل العدد</td><td class="text-nowrap">3 دقائق للمنتج</td></tr>
                <tr><td class="fw-medium">من كتالوج المنصة</td><td>المنتج موجود لدى موردين آخرين</td><td class="text-nowrap">دقيقة</td></tr>
                <tr><td class="fw-medium">استيراد ملف Excel</td><td>لديك عشرات المنتجات أو أكثر</td><td class="text-nowrap">10 دقائق</td></tr>
                <tr><td class="fw-medium">منصة اعتماد</td><td>المنتج مسجّل في اعتماد برقم</td><td class="text-nowrap">دقيقتان</td></tr>
                <tr><td class="fw-medium">المحتوى المحلي</td><td>المنتج حاصل على شهادة محتوى محلي</td><td class="text-nowrap">دقيقتان</td></tr>
              </tbody></table></div>
            {steps([("افتح «منتجاتي» ثم «إضافة منتج»", "واختر الطريقة."), ("أكمل البيانات بالعربية والإنجليزية", "الاسم والوصف بالعربية مطلوبان، والإنجليزية تساعدك في الوصول لعملاء أكثر."), ("أضف السعر والكمية المتاحة ومناطق التغطية", "يمكنك استخدام مناطقك الافتراضية أو تحديد مناطق للمنتج."), ("انشر المنتج", "يظهر للعملاء فورًا، ويمكنك إيقافه مؤقتًا في أي وقت.")])}
            {tip("في الاستيراد، نزّل القالب أولًا ولا تغيّر أسماء الأعمدة. سنعرض لك الصفوف التي تحتاج تصحيحًا قبل الحفظ.")}"""

    requests = f"""            {steps([("افتح «الطلبات الواردة»", "الطلبات الجديدة أولًا، مع المنتج والكمية ومنطقة التوريد."), ("راجع الطلب", "هوية العميل مخفية؛ ترى نوعه ومدينته فقط."), ("أرسل عرضك أو اعتذر", "سعرك، مدة التوريد، وأي ملاحظة. الاعتذار مع السبب أفضل من ترك الطلب بلا رد."), ("تابع في المحادثة", "يفتح الرد محادثة مع العميل لاستكمال التفاصيل.")])}
            {warn("سرعة الرد تؤثر على ترتيبك. يظهر «متوسط وقت الرد» في ملفك للعملاء.")}"""

    conv = f"""            <p class="tz-gp">كل محادثة تمر بثلاث مراحل بالترتيب، ولا تنتقل إلى المرحلة التالية إلا بموافقة الطرفين.</p>
            <div class="tz-stages">
              <article><span class="tz-stage-n">1</span><h3>التعارف ومناقشة المنتج</h3><p>تناقشان المواصفات والكمية والسعر.</p><ul><li><i class="bi bi-eye-slash" aria-hidden="true"></i>معلومات التواصل مخفية</li><li><i class="bi bi-shield-check" aria-hidden="true"></i>تُحجب الأرقام والروابط في الرسائل</li></ul></article>
              <article><span class="tz-stage-n">2</span><h3>تأكيد الاتفاق والتعهد</h3><p>يعتمد الطرفان ملخص الاتفاق والتعهد بالالتزام به.</p><ul><li><i class="bi bi-file-earmark-check" aria-hidden="true"></i>المنتج والكمية والسعر ومدة التوريد</li><li><i class="bi bi-eye-slash" aria-hidden="true"></i>ما زالت معلومات التواصل مخفية</li></ul></article>
              <article class="is-last"><span class="tz-stage-n">3</span><h3>إتاحة معلومات التواصل</h3><p>تظهر معلومات التواصل التي تسمح بها المنصة للطرفين.</p><ul><li><i class="bi bi-unlock" aria-hidden="true"></i>الجوال والبريد والموقع</li><li><i class="bi bi-receipt" aria-hidden="true"></i>يظهر لك زر «صرّح بالبيع»</li></ul></article>
            </div>
            {tip("لا تنتقل للمرحلة الثانية قبل الاتفاق على كل التفاصيل. التعهد يحفظ حقك وحق العميل.")}"""

    special = f"""            {steps([("راجع الطلب قبل انتهاء وقت القرار", "تظهر الطلبات مرتبة حسب الاستعجال، ولون الدائرة يوضح الوقت المتبقي."), ("اقبل أو ارفض", "الرفض يحتاج سببًا يساعد الإدارة على إرسال طلبات أنسب."), ("سعّر كل البنود", "سعر الوحدة والتوصيل والتركيب لكل بند. يُحسب الإجمالي تلقائيًا."), ("قدّم العرض", "يمكنك تعديل الأسعار خلال 24 ساعة من القبول.")])}
            {warn("الطلب الذي لا تتخذ فيه قرارًا قبل الموعد يُغلق تلقائيًا ولا يمكن تسعيره.")}"""

    tenders = f"""            <div class="tz-gmini">{''.join(f'<div><span>{i}</span><b>{t}</b><small>{d}</small></div>' for i,t,d in [(1,"المستندات","من ملف منشأتك تلقائيًا"),(2,"العرض الفني","المنهجية والضمان والمطابقة"),(3,"العرض المالي","تسعير كل البنود"),(4,"المراجعة والتقديم","تأكيد ثم إرسال")])}</div>
            {steps([("قرّر المشاركة", "راجع كراسة الشروط ومتطلبات المشاركة، ثم «أشارك» أو «اعتذر»."), ("جهّز العرض على 4 خطوات", "يُحفظ تقدمك تلقائيًا، ويمكنك العودة لأي خطوة."), ("اسأل قبل موعد الاستفسارات", "تُنشر الإجابات لكل المشاركين دون اسم السائل."), ("قدّم وتابع التقييم", "يصلك رقم مرجعي، ثم النتيجة: ترسية أو ترتيب عرضك.")])}
            {warn("لا يمكن تعديل العرض بعد التقديم إلا إذا طلبت إدارة المنصة ذلك. راجع كل خطوة قبل الإرسال.")}"""

    commission = f"""            <div class="tz-formula mb-3"><span>قيمة البيع</span><i>×</i><span>1٪</span><i>=</i><span>عمولة تسعير</span></div>
            {steps([("صرّح بمبيعاتك خلال الشهر", "نقترح عليك الصفقات من المحادثات التي وصلت لمرحلة التعهد، أو أضف بيعًا يدويًا."), ("تصدر الفاتورة يوم 1", "تصلك بالبريد والإشعارات مع كشف بالمبيعات."), ("ادفع قبل يوم 10", "مدى، بطاقة ائتمانية، Apple Pay، أو تحويل بنكي. أو فعّل الدفع التلقائي.")])}
            {warn("تأخر الدفع قد يوقف استلام طلبات التسعير الخاصة والمناقصات مؤقتًا حتى السداد.")}"""

    profile = f"""            {steps([("أكمل 4 أقسام", "معلومات المنشأة، التواصل، الدفع والضريبة، ثم الوثائق."), ("ارفع الوثائق الرسمية", "صورة السجل التجاري، شهادة ضريبة القيمة المضافة، وخطاب الآيبان من البنك."), ("أرسل للتوثيق", "تراجع الإدارة خلال يومي عمل، وتظهر شارة «مورد موثّق» عند الموافقة.")])}
            {tip("تأكد أن الاسم التجاري واسم صاحب الحساب البنكي مطابقان للسجل التجاري. هذا أكثر سبب لرفض طلبات التوثيق.")}"""

    team = f"""            <div class="tz-table-wrap tz-bordered mb-3"><table class="tz-table">
              <thead><tr><th>الدور</th><th>يستطيع</th></tr></thead>
              <tbody><tr><td>{C("work","مدير")}</td><td>كل الصلاحيات، بما فيها دعوة الأعضاء وبيانات المنشأة والعمولة</td></tr>
              <tr><td>{C("new","محرر")}</td><td>المنتجات والطلبات والعروض حسب الصلاحيات الممنوحة</td></tr>
              <tr><td>{C("mute","مشاهد")}</td><td>الاطلاع والتقارير دون تعديل</td></tr></tbody></table></div>
            {tip("لا تشارك كلمة المرور مع زملائك. ادعُ كل شخص بحسابه من «الإعدادات ← إدارة الفريق»، وفعّل المصادقة الثنائية.")}"""

    gloss = '<dl class="tz-gloss">' + "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in [
        ("طلب تسعير", "طلب من عميل لمنتج في كتالوجك، ترد عليه بسعرك."),
        ("طلب تسعير خاص", "فرصة ترسلها إدارة المنصة إليك مباشرة، بقائمة بنود ووقت قرار محدد."),
        ("مناقصة", "فرصة أكبر تُسندها الإدارة، بمستندات وعرض فني ومالي ومواعيد رسمية."),
        ("جدول الكميات (BOQ)", "قائمة البنود والكميات التي تسعّرها في الطلب الخاص أو المناقصة."),
        ("التعهد", "ملخص الاتفاق الذي يعتمده الطرفان في المرحلة الثانية من المحادثة."),
        ("مورد موثّق", "مورد راجعت المنصة وثائقه الرسمية وحصل على الشارة."),
        ("التصريح بالمبيعات", "إبلاغ المنصة بقيمة ما بعته لحساب العمولة."),
        ("مناطق التغطية", "المدن والمناطق التي تستطيع التوريد إليها.")]) + "</dl>"

    faq = '<div class="tz-faq">' + "".join(f"<details{' open' if i==0 else ''}><summary>{q}</summary><p>{a}</p></details>" for i,(q,a) in enumerate([
        ("لماذا لا أرى رقم العميل؟", "تحمي المنصة بيانات الطرفين حتى المرحلة الثالثة من المحادثة «إتاحة معلومات التواصل»."),
        ("هل تُحتسب العمولة على الربح؟", "لا، على قيمة البيع المتفق عليها مع العميل، بنسبة ثابتة 1٪."),
        ("هل يمكنني تعديل عرض بعد إرساله؟", "في طلبات التسعير الخاصة خلال 24 ساعة من القبول. في المناقصات، فقط إذا طلبت الإدارة ذلك."),
        ("كم يستغرق توثيق الحساب؟", "يومي عمل عادةً بعد رفع الوثائق كاملة."),
        ("ماذا يحدث إن لم أقرر في طلب خاص قبل الموعد؟", "يُغلق الطلب تلقائيًا وينتقل إلى الأرشيف كفرصة منتهية.")])) + "</div>"

    body = "\n".join([
        sec("start", start, "خمس خطوات تجهّز حسابك لاستقبال الطلبات.", go("profile.html", "ملف المنشأة")),
        sec("how", how, "رحلة البيع من طلب العميل إلى دفع العمولة."),
        sec("products", products, "كتالوجك هو ما يراه العملاء ويطلبون منه.", go("product-add.html", "أضف منتجًا")),
        sec("requests", requests, "طلبات العملاء على منتجات كتالوجك.", go("requests.html", "الطلبات الواردة")),
        sec("conversations", conv, "ما الذي يراه كل طرف في كل مرحلة.", go("conversations.html", "المحادثات")),
        sec("special", special, "فرص ترسلها إدارة المنصة إليك مباشرة.", go("quotations.html", "طلبات تسعير خاصة")),
        sec("tenders", tenders, "من قرار المشاركة حتى إعلان النتيجة.", go("tenders.html", "المناقصات")),
        sec("commission", commission, "1٪ من قيمة مبيعاتك عبر المنصة، تُدفع شهريًا.", go("commission.html", "عمولة تسعير")),
        sec("profile", profile, "الملف الموثّق يرفع ترتيبك ويفتح لك الفرص المسندة.", go("profile-incomplete.html", "أكمل ملفك")),
        sec("team", team, "أدوار الأعضاء وحماية الحساب.", go("settings.html", "الإعدادات")),
        sec("glossary", gloss, "معاني المصطلحات المستخدمة في المنصة."),
        sec("faq", faq, "إجابات سريعة لأكثر ما يسأل عنه الموردون.", go("support-new.html", "افتح طلب دعم")),
    ])
    return ("<!--META " + json.dumps({"title": "دليل الاستخدام — مركز المساعدة", "nav": "help", "crumbs": [["مركز المساعدة", "user-guide.html"], ["دليل الاستخدام", "user-guide.html"]]}, ensure_ascii=False) + "-->\n"
        + HUB + f"""      <section class="tz-guide-hero">
        <div>
          <h1>كيف نساعدك اليوم؟</h1>
          <p>دليل استخدام منصة المورد، مرتبًا حسب المهمة. وإن لم تجد إجابتك، افتح طلب دعم أو تحدث معنا مباشرة.</p>
          <form class="tz-guide-search" role="search" action="#" method="get"><label class="visually-hidden" for="gq">ابحث في الدليل</label><i class="bi bi-search" aria-hidden="true"></i><input id="gq" type="search" placeholder="ابحث: إضافة منتج، العمولة، مراحل المحادثة…"></form>
          <div class="tz-guide-pop"><span>الأكثر بحثًا:</span><a href="#conversations">معلومات التواصل</a><a href="#commission">دفع العمولة</a><a href="#products">استيراد Excel</a><a href="#profile">التوثيق</a></div>
        </div>
      </section>
      <div class="tz-topics mb-4">{topics}</div>
      <div class="row g-4">
        <aside class="col-lg-3 d-none d-lg-block"><nav class="tz-toc" aria-label="محتويات الدليل"><h2>المحتويات</h2><ol>{toc}</ol>
          <div class="tz-toc-help"><b>لم تجد ما تبحث عنه؟</b><label class="tz-link-btn" for="help-open"><i class="bi bi-chat-dots" aria-hidden="true"></i>تحدث مع الدعم</label></div></nav></aside>
        <div class="col-lg-9">
          <details class="tz-toc-m d-lg-none mb-3"><summary><i class="bi bi-list-ul" aria-hidden="true"></i> محتويات الدليل</summary><ol>{toc}</ol></details>
{body}
          <section class="tz-guide-end">
            <i class="bi bi-life-preserver" aria-hidden="true"></i>
            <div><h2>ما زلت تحتاج مساعدة؟</h2><p>فريق الدعم متاح من الأحد إلى الخميس، 9ص – 5م، ويرد عادةً خلال ساعة.</p></div>
            <div class="d-flex flex-wrap gap-2"><label class="tz-btn tz-btn-primary m-0" for="help-open"><i class="bi bi-chat-dots" aria-hidden="true"></i>تحدث مع الدعم</label><a class="tz-btn tz-btn-secondary" href="support-new.html">افتح طلب دعم</a></div>
          </section>
          <p class="tz-xs tz-muted mt-3">آخر تحديث للدليل: 5 ديسمبر 2026</p>
        </div>
      </div>
{SCRIPT}""")

(OUT / "user-guide.html").write_text(page(), encoding="utf-8")
print("ok")
