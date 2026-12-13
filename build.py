#!/usr/bin/env python3
"""Assembles the static Taseer supplier pages.

This is a one-off authoring helper only: it stitches the shared shell
(sidebar + topbar) around each page body so the sidebar markup stays
identical everywhere. The output in dist/ is plain static HTML with no
JavaScript. Backend developers can take dist/ as-is, or move the shell
into their own server-side layout/partials.
"""

import json, re, shutil, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent / "tools"))
import states
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

NAV = [
    (
        "العمل اليومي",
        [
            ("dashboard", "index.html", "bi-house-door", "الرئيسية", None),
            ("requests", "requests.html", "bi-inbox", "الطلبات الواردة", ("2", True)),
            (
                "conversations",
                "conversations.html",
                "bi-chat-left-text",
                "المحادثات",
                ("2", True),
            ),
        ],
    ),
    (
        "الفرص المسندة من المنصة",
        [
            (
                "quotations",
                "quotations.html",
                "bi-file-earmark-text",
                "طلبات تسعير خاصة",
                ("3", True),
            ),
            ("tenders", "tenders.html", "bi-briefcase", "المناقصات", ("3", True)),
        ],
    ),
    (
        "الكتالوج والأداء",
        [
            ("products", "products.html", "bi-box-seam", "منتجاتي", None),
            ("analytics", "analytics.html", "bi-graph-up", "التحليلات", None),
        ],
    ),
    (
        "الحساب",
        [
            ("profile", "profile.html", "bi-building", "ملف المنشأة", None),
            ("commission", "commission.html", "bi-receipt", "عمولة تسعير", ("1", True)),
            ("settings", "settings.html", "bi-gear", "الإعدادات", None),
            ("help", "user-guide.html", "bi-life-preserver", "مركز المساعدة", None),
        ],
    ),
]

SHELL = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | تسعير — منصة المورد</title>
  <meta name="description" content="منصة المورد في تسعير">
  <link rel="icon" type="image/svg+xml" href="assets/img/brand/taseer-logo-dark.svg">
  <link rel="stylesheet" href="assets/vendor/tajawal/tajawal.css">
  <link rel="stylesheet" href="assets/vendor/bootstrap/bootstrap.rtl.min.css">
  <link rel="stylesheet" href="assets/vendor/bootstrap-icons/bootstrap-icons.min.css">
  <link rel="stylesheet" href="assets/css/taseer.css">
</head>
<body>
<a class="visually-hidden-focusable" href="#main">تخطَّ إلى المحتوى</a>
<div class="tz-app">
  <!-- Mobile navigation toggle (CSS only: checkbox + label) -->
  <input type="checkbox" id="tz-nav" class="tz-nav-toggle" aria-label="فتح القائمة">
  <aside class="tz-sidebar" aria-label="القائمة الرئيسية">
    <a class="tz-brand" href="index.html">
      <img class="tz-brand-logo" src="assets/img/brand/taseer-logo.svg" alt="تسعير" width="68" height="49">
      <span class="tz-brand-sub">منصة المورد</span>
    </a>
    <nav class="tz-nav">
{nav}
    </nav>
    <div class="tz-sidebar-foot">
      <strong>تحتاج مساعدة؟</strong>
      <p>فريق الدعم متاح من الأحد إلى الخميس، 9ص – 5م.</p>
      <a href="user-guide.html">مركز المساعدة</a>
    </div>
  </aside>
  <label for="tz-nav" class="tz-scrim" aria-hidden="true"></label>

  <div class="tz-main">
    <header class="tz-topbar">
      <label for="tz-nav" class="tz-burger" aria-label="القائمة"><i class="bi bi-list"></i></label>
      <ol class="tz-crumbs" aria-label="مسار التنقل">{crumbs}</ol>
      <form class="tz-search" role="search" action="#">
        <i class="bi bi-search" aria-hidden="true"></i>
        <input type="search" placeholder="ابحث برقم طلب أو اسم منتج" aria-label="بحث">
        <kbd>/</kbd>
      </form>
      <!-- Notifications: CSS-only dropdown (<details>). BACKEND: count + items from notifications endpoint. -->
      <details class="tz-notif">
        <summary class="tz-icon-btn" aria-label="الإشعارات، 5 غير مقروءة"><i class="bi bi-bell" aria-hidden="true"></i><span class="tz-badge">5</span></summary>
        <div class="tz-notif-panel">
          <div class="tz-notif-head"><strong>الإشعارات</strong><span class="tz-xs tz-muted">4 غير مقروءة</span></div>
          <ul class="tz-notif-list">
            <li class="is-unread"><a href="commission.html"><i class="bi bi-receipt" aria-hidden="true"></i><span>تذكير: فاتورة عمولة نوفمبر (4,825.00 ر.س) مستحقة قبل 10 ديسمبر<time>اليوم 9:00ص</time></span></a></li>
            <li class="is-unread"><a href="tn-077-awaiting.html"><i class="bi bi-briefcase" aria-hidden="true"></i><span>آخر موعد لقرار مناقصة «توريد كابلات لمشروع مجمع الملقا» غدًا 12:00م<time>منذ ساعة</time></span></a></li>
            <li class="is-unread"><a href="conversation-24081-s1-incoming.html"><i class="bi bi-arrow-left-right" aria-hidden="true"></i><span>العميل ع-7731 طلب الانتقال إلى مرحلة تأكيد الاتفاق<time>منذ 4 ساعات</time></span></a></li>
            <li class="is-unread"><a href="request-details.html"><i class="bi bi-inbox" aria-hidden="true"></i><span>طلب تسعير جديد: حديد تسليح 12 مم — 40 طن<time>منذ ساعتين</time></span></a></li>
            <li class="is-unread"><a href="sq-1051-awaiting.html"><i class="bi bi-file-earmark-text" aria-hidden="true"></i><span>طلب تسعير خاص جديد: إنارة خارجية لمواقف مستشفى<time>اليوم 9:15ص</time></span></a></li>
            <li><a href="product-import.html"><i class="bi bi-file-earmark-spreadsheet" aria-hidden="true"></i><span>3 صفوف في ملف الاستيراد تحتاج تصحيحًا<time>أمس</time></span></a></li>
            <li><a href="sq-1020-submitted.html"><i class="bi bi-check2-circle" aria-hidden="true"></i><span>وصل عرضك على «كابلات جهد منخفض لمدرسة» إلى المنصة<time>20 نوفمبر</time></span></a></li>
          </ul>
          <div class="tz-notif-foot"><a href="notifications.html">اعرض كل الإشعارات</a></div>
        </div>
      </details>
      <details class="tz-acct">
        <summary class="tz-account" aria-label="حسابي">
          <span class="tz-avatar">ر</span>
          <span class="tz-account-text"><span class="tz-account-name d-block">مؤسسة الرواد للتوريد</span><span class="tz-account-role">مورد معتمد</span></span>
          <i class="bi bi-chevron-down tz-xs tz-muted" aria-hidden="true"></i>
        </summary>
        <div class="tz-acct-panel">
          <a href="profile.html"><i class="bi bi-building" aria-hidden="true"></i>ملف المنشأة</a>
          <a href="settings.html"><i class="bi bi-shield-lock" aria-hidden="true"></i>كلمة المرور والأمان</a>
          <a href="user-guide.html"><i class="bi bi-life-preserver" aria-hidden="true"></i>مركز المساعدة</a>
          <hr>
          <!-- BACKEND: POST to logout endpoint, then redirect to login with ?logged_out=1 -->
          <a class="is-danger" href="login-logged-out.html"><i class="bi bi-box-arrow-left" aria-hidden="true"></i>تسجيل الخروج</a>
        </div>
      </details>
    </header>

    <main id="main" class="tz-content">
{body}
    </main>
    <footer class="tz-footer">© 2026 تسعير. جميع البيانات المعروضة في هذا النموذج بيانات توضيحية.</footer>
  </div>
</div>
{help}
{dialogs}
</body>
</html>
"""

AUTH_SHELL = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | تسعير</title>
  <meta name="description" content="منصة تسعير">
  <link rel="icon" type="image/svg+xml" href="assets/img/brand/taseer-logo-dark.svg">
  <link rel="stylesheet" href="assets/vendor/tajawal/tajawal.css">
  <link rel="stylesheet" href="assets/vendor/bootstrap/bootstrap.rtl.min.css">
  <link rel="stylesheet" href="assets/vendor/bootstrap-icons/bootstrap-icons.min.css">
  <link rel="stylesheet" href="assets/css/taseer.css">
</head>
<body>
<a class="visually-hidden-focusable" href="#main">تخطَّ إلى المحتوى</a>
<!-- Public website header. BACKEND/web team: links point to the public site pages. -->
<header class="tz-pub-header">
  <nav class="tz-pub-nav" aria-label="الموقع">
    <a href="#" class="is-active">الرئيسية</a>
    <a href="#">الفئات</a>
    <a href="#">المنتجات</a>
    <a href="#">عن تسعير</a>
    <a href="#">تواصل معنا</a>
  </nav>
  <div class="tz-pub-actions">
    <a class="tz-btn tz-btn-soft" href="register.html"><i class="bi bi-person-plus" aria-hidden="true"></i><span>سجّل كمورد</span></a>
    <a class="tz-btn tz-btn-primary" href="#"><i class="bi bi-receipt" aria-hidden="true"></i>طلب تسعير</a>
  </div>
</header>

<div class="tz-auth2">
  <main id="main" class="tz-auth2-form">
    <div class="tz-auth2-inner">
      <a href="login.html" aria-label="تسعير — تسجيل الدخول"><img class="tz-auth-logo" src="assets/img/brand/taseer-logo-dark.svg" alt="تسعير" width="136" height="98"></a>
{body}
    </div>
  </main>

  <aside class="tz-auth2-panel" aria-label="عن تسعير">
    <section class="tz-feature"><i class="bi bi-percent" aria-hidden="true"></i><h2>أفضل الأسعار</h2><p>قارن بين الموردين واحصل على أفضل الأسعار</p></section>
    <section class="tz-feature"><i class="bi bi-person-check" aria-hidden="true"></i><h2>موردين موثوقين</h2><p>تعامل مع موردين معتمدين ومقيّمين</p></section>
    <section class="tz-feature"><i class="bi bi-stopwatch" aria-hidden="true"></i><h2>توفير الوقت</h2><p>احصل على التقارير خلال ساعات قليلة</p></section>

    <footer class="tz-pub-foot">
      <div class="tz-pub-foot-cols">
        <div>
          <h3>تواصل معنا</h3>
          <ul>
            <li><i class="bi bi-envelope-fill" aria-hidden="true"></i><span dir="ltr">info@taseer.sa</span></li>
            <li><i class="bi bi-telephone-fill" aria-hidden="true"></i><span dir="ltr">+ 966 50 000 0000</span></li>
            <li><i class="bi bi-geo-alt-fill" aria-hidden="true"></i><span>الرياض، المملكة العربية السعودية</span></li>
          </ul>
        </div>
        <form action="#" method="post">
          <h3>النشرة الإخبارية</h3>
          <p>اشترك للحصول على آخر العروض والتحديثات</p>
          <label class="visually-hidden" for="nl-email">البريد الإلكتروني</label>
          <input class="form-control" id="nl-email" type="email" placeholder="البريد الإلكتروني" autocomplete="email">
          <button class="tz-btn tz-btn-soft" type="submit">اشتراك</button>
        </form>
      </div>
      <div class="tz-pub-legal">
        <nav aria-label="روابط قانونية"><a href="#">الأسئلة الشائعة</a><a href="#">سياسة الخصوصية</a><a href="#">الشروط والأحكام</a></nav>
        <small>© 2026 منصة تسعير. جميع الحقوق محفوظة.</small>
      </div>
    </footer>
  </aside>
</div>
{help}
{dialogs}
</body>
</html>
"""


def help_widget(kind):
    """Floating help-center chat. CSS-only: #help-open toggles the panel,
    radios #hs-home/#hs-chat/#hs-agent/#hs-done drive the conversation flow.
    BACKEND: replace the static thread with the live support chat service."""
    if kind == "auth":
        hello = "أهلًا بك، كيف نقدر نساعدك؟"
        topics = [("لم يصلني رمز التحقق", "bi-chat-dots"), ("لا أستطيع تسجيل الدخول", "bi-lock"), ("تسجيل منشأة جديدة", "bi-building-add"), ("تغيير رقم الجوال", "bi-telephone")]
        faqs = ["لماذا لم يصلني رمز التحقق؟", "كيف أعيد تعيين كلمة المرور؟", "ما المستندات المطلوبة لتسجيل المورد؟"]
        user_q = "لم يصلني رمز التحقق"
        bot_a = """قد يتأخر وصول الرمز حتى دقيقتين. جرّب ما يلي:
              <ol><li>تأكد أن رقم الجوال صحيح ويبدأ بـ 05</li><li>اطلب الرمز عبر واتساب بدل الرسائل النصية</li><li>تحقق من أن الجوال يستقبل رسائل من جهات مجهولة</li></ol>"""
        link = '<a href="reset-phone.html">تغيير رقم الهاتف</a>'
        recent = ""
    else:
        hello = "أهلًا نرمين، كيف نقدر نساعدك اليوم؟"
        topics = [("استيراد المنتجات", "bi-file-earmark-spreadsheet"), ("تسعير جدول الكميات", "bi-table"), ("مراحل المحادثة مع العميل", "bi-chat-left-text"), ("الحساب والإعدادات", "bi-gear")]
        faqs = ["لماذا لا أرى اسم العميل في الطلب؟", "كيف أضيف منتجات كثيرة دفعة واحدة؟", "هل يمكنني تعديل الأسعار بعد إرسال العرض؟"]
        user_q = "استيراد المنتجات"
        bot_a = """لاستيراد عدة منتجات دفعة واحدة:
              <ol><li>نزّل قالب Excel من صفحة الاستيراد</li><li>املأ الأعمدة دون تغيير أسمائها</li><li>ارفع الملف وراجع الصفوف قبل التأكيد</li></ol>"""
        link = '<a href="product-import.html">افتح صفحة الاستيراد</a>'
        recent = """          <div class="tz-help-card"><h3>آخر محادثاتك</h3>
            <div class="tz-help-recent"><i class="bi bi-chat-square-text" aria-hidden="true"></i><div><b class="d-block fw-medium">استفسار عن رفع السجل التجاري</b><span class="tz-xs tz-muted">مغلقة · 24 نوفمبر</span></div></div>
          </div>"""
    topic_html = "".join(f'<label for="hs-chat"><i class="bi {i}" aria-hidden="true"></i>{t}</label>' for t, i in topics)
    faq_html = "".join(f'<li><a href="user-guide.html#faq">{q}<i class="bi bi-chevron-left" aria-hidden="true"></i></a></li>' for q in faqs)
    composer = lambda k: f"""        <form class="tz-help-composer" action="#" method="post">
          <label for="help-file-{k}" aria-label="إرفاق ملف"><i class="bi bi-paperclip" aria-hidden="true"></i><input class="visually-hidden" type="file" id="help-file-{k}"></label>
          <input type="text" placeholder="اكتب رسالتك…" aria-label="اكتب رسالتك">
          <button type="submit" aria-label="إرسال"><i class="bi bi-send-fill" aria-hidden="true"></i></button>
        </form>"""
    bot_thread = f"""            <div class="tz-help-sys"><i class="bi bi-robot" aria-hidden="true"></i>المساعد الآلي · اليوم 8:05م</div>
            <div class="tz-help-msg is-bot"><div>{hello} اختر موضوعًا أو اكتب سؤالك.</div><small>المساعد الآلي</small></div>
            <div class="tz-help-msg is-me"><div>{user_q}</div><small>الآن</small></div>
            <div class="tz-help-msg is-bot"><div>{bot_a}{link}</div><small>المساعد الآلي · الآن</small></div>
            <div class="tz-help-msg is-bot"><div>هل حُلت مشكلتك؟</div></div>"""
    return f"""
<!-- Help-center chat (floating). CSS only; see section 29 in taseer.css. -->
<div class="tz-help">
  <input type="checkbox" id="help-open" aria-label="فتح مركز المساعدة">
  <input type="radio" name="hs" id="hs-home" checked aria-label="الرئيسية">
  <input type="radio" name="hs" id="hs-chat" aria-label="المحادثة">
  <input type="radio" name="hs" id="hs-agent" aria-label="التحدث مع موظف">
  <input type="radio" name="hs" id="hs-done" aria-label="تقييم المحادثة">

  <section class="tz-help-panel" role="dialog" aria-label="مركز المساعدة">
    <header class="tz-help-head">
      <label class="tz-help-back" for="hs-home" aria-label="رجوع"><i class="bi bi-arrow-right" aria-hidden="true"></i></label>
      <div class="h-bot align-items-center gap-2"><span class="tz-help-avatar">ت</span><div><strong>مركز المساعدة</strong><small>متصل الآن · نرد عادةً خلال دقائق</small></div></div>
      <div class="h-agent align-items-center gap-2"><span class="tz-help-avatar is-agent">س</span><div><strong>سارة — فريق الدعم</strong><small>متصلة الآن</small></div></div>
      <label class="tz-help-x" for="help-open" aria-label="إغلاق"><i class="bi bi-x-lg" aria-hidden="true"></i></label>
    </header>

    <!-- 1. Home -->
    <div class="tz-help-view v-home">
      <div class="tz-help-scroll">
        <div class="tz-help-hello"><h2>{hello}</h2><p>فريق تسعير متاح من الأحد إلى الخميس، 9ص – 5م.</p></div>
        <label class="tz-help-card tz-help-start" for="hs-chat">
          <span class="tz-help-avatar" style="background:var(--tz-primary-50)">ت</span>
          <div><b>ابدأ محادثة</b><span>المساعد الآلي يرد فورًا، ويحوّلك لموظف عند الحاجة</span></div>
          <i class="bi bi-send-fill" aria-hidden="true"></i>
        </label>
        <div class="tz-help-card"><h3>اختر موضوعًا</h3><div class="tz-help-topics">{topic_html}</div></div>
        <div class="tz-help-card">
          <form class="tz-help-search" action="user-guide.html" method="get" role="search"><i class="bi bi-search" aria-hidden="true"></i><input type="search" name="q" placeholder="ابحث في الأسئلة الشائعة" aria-label="ابحث في الأسئلة الشائعة"></form>
          <ul class="tz-help-links">{faq_html}</ul>
        </div>
{recent}
      </div>
      <div class="tz-help-foot">مركز مساعدة تسعير</div>
    </div>

    <!-- 2. Automated answer -->
    <div class="tz-help-view v-chat">
      <div class="tz-help-thread" aria-live="polite">
{bot_thread}
            <div class="tz-help-chips"><label for="hs-done"><i class="bi bi-check2" aria-hidden="true"></i>نعم، حُلت</label><label for="hs-agent"><i class="bi bi-headset" aria-hidden="true"></i>تحدث مع موظف</label></div>
      </div>
{composer("bot")}
    </div>

    <!-- 3. Handoff to a support agent -->
    <div class="tz-help-view v-agent">
      <div class="tz-help-thread" aria-live="polite">
{bot_thread}
            <div class="tz-help-msg is-me"><div>تحدث مع موظف</div><small>الآن</small></div>
            <div class="tz-help-sys is-wait"><i class="bi bi-hourglass-split" aria-hidden="true"></i>حوّلناك إلى فريق الدعم · ترتيبك 2، الانتظار نحو 3 دقائق</div>
            <div class="tz-help-sys"><i class="bi bi-person-check" aria-hidden="true"></i>انضمت سارة إلى المحادثة</div>
            <div class="tz-help-msg is-agent"><div>مرحبًا، معك سارة من فريق دعم تسعير. اطلعت على ما سبق، أخبرني بالخطوة التي توقفت عندها وسأساعدك مباشرة.</div><small>سارة · الآن</small></div>
            <div class="tz-help-typing" aria-label="سارة تكتب"><i></i><i></i><i></i></div>
            <div class="tz-help-chips"><label for="hs-done"><i class="bi bi-flag" aria-hidden="true"></i>إنهاء المحادثة</label></div>
      </div>
{composer("agent")}
    </div>

    <!-- 4. End + rating -->
    <div class="tz-help-view v-done">
      <form class="tz-help-rate" action="#" method="post">
        <span class="tz-auth-badge"><i class="bi bi-check2-circle" aria-hidden="true"></i></span>
        <h2>انتهت المحادثة</h2>
        <p>أرسلنا نسخة من المحادثة إلى بريدك. كيف كانت تجربتك؟</p>
        <fieldset class="tz-help-stars" aria-label="التقييم من 5">
          <input type="radio" name="rate" id="r5" value="5"><label for="r5" aria-label="5 من 5"><i class="bi bi-star-fill" aria-hidden="true"></i></label>
          <input type="radio" name="rate" id="r4" value="4" checked><label for="r4" aria-label="4 من 5"><i class="bi bi-star-fill" aria-hidden="true"></i></label>
          <input type="radio" name="rate" id="r3" value="3"><label for="r3" aria-label="3 من 5"><i class="bi bi-star-fill" aria-hidden="true"></i></label>
          <input type="radio" name="rate" id="r2" value="2"><label for="r2" aria-label="2 من 5"><i class="bi bi-star-fill" aria-hidden="true"></i></label>
          <input type="radio" name="rate" id="r1" value="1"><label for="r1" aria-label="1 من 5"><i class="bi bi-star-fill" aria-hidden="true"></i></label>
        </fieldset>
        <label class="visually-hidden" for="rate-note">ملاحظاتك</label>
        <textarea id="rate-note" rows="3" placeholder="أخبرنا بما يمكن تحسينه (اختياري)"></textarea>
        <label class="tz-btn tz-btn-primary w-100 mt-3" for="hs-home">أرسل التقييم</label>
        <label class="tz-btn tz-btn-ghost w-100 mt-1" for="hs-chat">ابدأ محادثة جديدة</label>
      </form>
    </div>
  </section>

  <label class="tz-help-fab" for="help-open" aria-hidden="true"><i class="bi bi-chat-dots-fill i-open"></i><i class="bi bi-x-lg i-close"></i><span class="tz-badge">1</span></label>
  <span class="tz-help-tip" aria-hidden="true">تحتاج مساعدة؟ تحدث معنا</span>
</div>"""


# Page guide videos: a «شاهد الشرح» link beside each main page's title opens a video dialog.
# MARKETING/BACKEND: put the page's video in .tz-guide-frame (a <video> or an embed iframe) and remove .tz-guide-empty.
GUIDE_PAGES = {
    "index.html": "الرئيسية", "products.html": "منتجاتي", "product-add.html": "إضافة منتج",
    "product-catalog.html": "كتالوج المنصة", "product-import.html": "استيراد المنتجات",
    "requests.html": "الطلبات الواردة", "quotations.html": "طلبات تسعير خاصة", "tenders.html": "المناقصات",
    "conversations.html": "المحادثات", "analytics.html": "التحليلات", "commission.html": "عمولة تسعير",
    "profile.html": "ملف المنشأة", "settings.html": "الإعدادات", "support.html": "طلبات الدعم",
}

def add_guide(out_name, html):
    page = GUIDE_PAGES.get(out_name)
    if not page:
        return html
    btn = ('<a class="tz-guide-link" href="#guide-video" aria-label="شاهد فيديو يشرح صفحة {0}">'
           '<i class="bi bi-play-circle-fill" aria-hidden="true"></i>فيديو توضيحي</a>').format(page)
    dlg = f"""<div class="tz-dialog" id="guide-video" role="dialog" aria-modal="true" aria-labelledby="guide-video-t"><div class="tz-dialog-box is-wide tz-guide">
  <header><div><h2 class="tz-h2" id="guide-video-t">كيف تستخدم صفحة «{page}»؟</h2><p class="tz-small tz-ink-2 mb-0">فيديو قصير يعرّفك بالصفحة ويريك خطوة بخطوة كيف تنجز مهامك فيها.</p></div><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">
    <!-- MARKETING/BACKEND: replace the placeholder below with the page video, e.g. a video element with controls, or an embed iframe -->
    <div class="tz-guide-frame"><div class="tz-guide-empty"><i class="bi bi-play-circle" aria-hidden="true"></i><span>الفيديو قيد الإعداد</span></div></div>
  </div>
  <footer><a class="tz-btn tz-btn-secondary" href="user-guide.html"><i class="bi bi-book" aria-hidden="true"></i>دليل الاستخدام</a><a class="tz-btn tz-btn-primary" href="#">إغلاق</a></footer>
</div></div>
"""
    m = html.find("<main")
    h = html.find("</h1>", m)
    if m != -1 and h != -1:
        html = html[:h + 5] + btn + html[h + 5:]
    return html.replace('<div class="tz-help">', dlg + '<div class="tz-help">', 1)

OTHER_RE = __import__("re").compile(r'(<select\b[^>]*\bid="([^"]+)"[^>]*>)(.*?)</select>', __import__("re").S)

def other_reason(html):
    """Any reason list with «سبب آخر» gets a text field that shows when that option is chosen (CSS :has)."""
    def sub(m):
        open_tag, sid, opts = m.group(1), m.group(2), m.group(3)
        if "<option>سبب آخر</option>" not in opts:
            return m.group(0)
        req = " required" if " required" in open_tag else ""
        star = '<span class="tz-req">*</span>' if req else ""
        opts = opts.replace("<option>سبب آخر</option>", '<option value="other">سبب آخر</option>')
        field = (f'<div class="tz-other-reason"><label class="form-label" for="{sid}-other">اكتب السبب{star}</label>'
                 f'<textarea class="form-control" id="{sid}-other" rows="2" placeholder="وضّح السبب باختصار"{req}></textarea></div>')
        return f"{open_tag}{opts}</select>{field}"
    return OTHER_RE.sub(sub, html)


def render_nav(active):
    out = []
    for label, items in NAV:
        out.append('      <div class="tz-nav-group">')
        out.append(f'        <span class="tz-nav-label">{label}</span>')
        for key, href, icon, text, count in items:
            cls = ' class="is-active" aria-current="page"' if key == active else ""
            badge = ""
            if count:
                n, attn = count
                badge = f'<span class="tz-nav-count{" is-attention" if attn else ""}">{n}</span>'
            out.append(
                f'        <a href="{href}"{cls}><i class="bi {icon}" aria-hidden="true"></i><span>{text}</span>{badge}</a>'
            )
        out.append("      </div>")
    return "\n".join(out)


# Pages one level or more below a section get a "back to parent" link above the page head.
# Wizard steps (they have «السابق» and their own exit), the chat (list beside the thread) and the
# help-centre hub tabs are left out. META may set "back": false or "back": ["text", "href"].
NO_BACK = re.compile(r"^(product-add-\d|product-add-.*-2|conversation|user-guide|support\.html|commission-paid)")

def back_link(out_name, full_crumbs, meta):
    b = meta.get("back")
    if b is False or NO_BACK.match(out_name):
        return ""
    if isinstance(b, list):
        text, href = b
    elif len(full_crumbs) >= 3:
        text, href = full_crumbs[-2]
    else:
        return ""
    return (f'      <a class="tz-btn tz-btn-secondary tz-back" href="{href}"><i class="bi bi-arrow-right" aria-hidden="true"></i>'
            f'العودة إلى {("الطلب " + text) if text[:3] in ("SQ-", "TN-") else text}</a>\n')


def place_back(body, link):
    """Put the back link at the far end of the first .tz-page-head row (no extra row above the title).
    Falls back to the top of the page if the page has no page head."""
    if not link:
        return body
    i = body.find('<div class="tz-page-head')
    if i < 0:
        i = body.find('<div class="tz-pr-head')
    if i < 0:
        return link + body
    depth, j = 0, i
    for m in re.finditer(r"<div\b|</div>", body[i:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            j = i + m.start()
            break
    return body[:j] + "  " + link.strip() + "\n      " + body[j:]


def render_crumbs(crumbs):
    parts = []
    for i, (text, href) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<li aria-current="page">{text}</li>')
        else:
            parts.append(f'<li><a href="{href}">{text}</a></li>')
    return "".join(parts)


def parse(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--META\s*(\{.*?\})\s*-->\s*", raw, re.S)
    meta = json.loads(m.group(1)) if m else {}
    body = raw[m.end() :] if m else raw
    dialogs = ""
    if "<!--DIALOGS-->" in body:
        body, dialogs = body.split("<!--DIALOGS-->", 1)
    return meta, body, dialogs


def fill(text, vars_):
    for k, v in vars_.items():
        text = text.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_0-9]+\}\}", text)
    if left:
        sys.exit(f"Unfilled placeholders: {set(left)}")
    return text


def write_page(out_name, meta, body, dialogs, vars_=None):
    vars_ = vars_ or {}
    title = fill(meta["title"], vars_)
    crumbs = [[fill(t, vars_), fill(h, vars_)] for t, h in meta.get("crumbs", [])]
    if meta.get("layout") == "auth":
        html = AUTH_SHELL.format(
            title=title,
            body=fill(body, vars_).rstrip(),
            dialogs=fill(dialogs, vars_).strip(),
            help=help_widget("auth"),
        )
        (DIST / out_name).write_text(add_guide(out_name, other_reason(html)), encoding="utf-8")
        return
    body = states.apply(out_name, body)
    dialogs = states.actions(out_name, dialogs)
    body = place_back(body, back_link(out_name, [["الرئيسية", "index.html"]] + crumbs, meta))
    html = SHELL.format(
        title=title,
        nav=render_nav(fill(meta.get("nav", ""), vars_)),
        crumbs=render_crumbs(
            [["الرئيسية", "index.html"]] + crumbs
            if meta.get("nav") != "dashboard"
            else [["الرئيسية", "index.html"]]
        ),
        body=fill(body, vars_).rstrip(),
        dialogs=fill(dialogs, vars_).strip(),
        help=help_widget("app"),
    )
    if "tz-odo" in html and "odometer.js" not in html:
        html = html.replace("</body>", '<script src="assets/js/odometer.js" defer></script>\n</body>', 1)
    (DIST / out_name).write_text(add_guide(out_name, other_reason(html)), encoding="utf-8")


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(SRC / "assets", DIST / "assets")

    ns = {"SRC_DIR": str(SRC)}
    exec((SRC / "variants.py").read_text(encoding="utf-8"), ns)
    variants = ns["VARIANTS"]
    templated = {v["template"] for v in variants}

    count = 0
    for p in sorted((SRC / "pages").glob("*.html")):
        if p.name in templated or p.name.startswith("_"):
            continue
        meta, body, dialogs = parse(p)
        write_page(p.name, meta, body, dialogs)
        count += 1

    for v in variants:
        meta, body, dialogs = parse(SRC / "pages" / v["template"])
        write_page(v["out"], meta, body, dialogs, v["vars"])
        count += 1
    print(f"Built {count} pages into {DIST}")


if __name__ == "__main__":
    main()
