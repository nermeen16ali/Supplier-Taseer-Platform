"""Generates the static profile pages into src/pages/ (run before build.py)."""
from pathlib import Path
import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parent))
from supplier_type import block as stype_block
import sys as _sys; _sys.path.insert(0, str(Path(__file__).parent)); from stats import ledger
OUT = Path(__file__).resolve().parent.parent / "src" / "pages"

STATES = [("profile.html", "مكتمل وموثّق"), ("profile-incomplete.html", "غير مكتمل"), ("profile-submitted.html", "قيد المراجعة")]

def time_select(id_, name, selected, title):
    """Working-hours field: the native time input (typing still works) plus a themed picker
    that opens when the field is clicked. Hour / minute / period are selects; TP_SCRIPT only toggles and fills."""
    h, m = map(int, selected.split(":"))
    h12, pm = (h % 12 or 12), h >= 12
    hours = "".join(f'<option value="{i}"{" selected" if i == h12 else ""}>{i}</option>' for i in range(1, 13))
    mins = "".join(f'<option value="{i:02d}"{" selected" if i == m else ""}>{i:02d}</option>' for i in range(60))
    per = (f'<option value="am"{"" if pm else " selected"}>ص</option><option value="pm"{" selected" if pm else ""}>م</option>')
    return f"""<div class="tz-tpick" data-tp>
                    <div class="tz-ifield"><i class="bi bi-clock" aria-hidden="true"></i><input class="form-control tz-ltr" type="time" id="{id_}" name="{name}" value="{selected}" dir="ltr" aria-haspopup="dialog" aria-expanded="false" aria-controls="{id_}-tp"></div>
                    <div class="tz-tpk-pop" id="{id_}-tp" role="dialog" aria-label="{title}" hidden>
                      <div class="tz-tpk-head"><i class="bi bi-clock" aria-hidden="true"></i>{title}</div>
                      <div class="tz-tpk-cols">
                        <div><label class="tz-tpk-lbl" for="{id_}-h">الساعة</label><select class="form-select" id="{id_}-h" data-h>{hours}</select></div>
                        <div><label class="tz-tpk-lbl" for="{id_}-m">الدقيقة</label><select class="form-select" id="{id_}-m" data-m>{mins}</select></div>
                        <div><label class="tz-tpk-lbl" for="{id_}-p">الفترة</label><select class="form-select" id="{id_}-p" data-p>{per}</select></div>
                      </div>
                      <div class="tz-tpk-foot"><button type="button" class="tz-btn tz-btn-primary tz-btn-sm" data-tp-done>تم</button><button type="button" class="tz-btn tz-btn-ghost tz-btn-sm" data-tp-cancel>إلغاء</button></div>
                    </div>
                  </div>"""

TP_SCRIPT = r"""
<script>
/* Time picker: open on field click, choose hour / minute / period, write HH:MM back to the input. UI only. */
document.querySelectorAll('[data-tp]').forEach(function (tp) {
  var input = tp.querySelector('input'), pop = tp.querySelector('.tz-tpk-pop'),
      sh = pop.querySelector('[data-h]'), sm = pop.querySelector('[data-m]'), sp = pop.querySelector('[data-p]');
  function close() { pop.hidden = true; input.setAttribute('aria-expanded', 'false'); }
  function open() {
    var v = (input.value || '08:00').split(':'), h = +v[0];
    sh.value = String(h % 12 || 12); sm.value = v[1]; sp.value = h >= 12 ? 'pm' : 'am';
    pop.hidden = false; input.setAttribute('aria-expanded', 'true'); sh.focus();
  }
  input.addEventListener('click', function (e) { e.preventDefault(); open(); });
  input.addEventListener('keydown', function (e) { if (e.key === 'ArrowDown' && e.altKey) open(); if (e.key === 'Escape') close(); });
  pop.addEventListener('click', function (e) {
    if (e.target.closest('[data-tp-cancel]')) { close(); input.focus(); }
    if (e.target.closest('[data-tp-done]')) {
      var h = +sh.value, pm = sp.value === 'pm';
      if (pm && h < 12) h += 12; if (!pm && h === 12) h = 0;
      input.value = (h < 10 ? '0' : '') + h + ':' + sm.value; input.dispatchEvent(new Event('change', { bubbles: true }));
      close(); input.focus();
    }
  });
  pop.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); input.focus(); } });
  document.addEventListener('click', function (e) { if (!tp.contains(e.target)) close(); });
});
</script>"""

def demo(cur):
    on = ' class="is-on" aria-current="page"'
    return ('      <nav class="tz-demo-bar" aria-label="حالات النموذج"><strong><i class="bi bi-diagram-3" aria-hidden="true"></i> حالة الملف في النموذج:</strong>'
            + "".join(f'<a href="{h}"{on if h == cur else ""}>{n}</a>' for h, n in STATES) + "</nav>\n")

def meta(title, crumbs):
    import json
    return "<!--META " + json.dumps({"title": title, "nav": "profile", "crumbs": crumbs}, ensure_ascii=False) + "-->\n"

C = lambda k, t: f'<span class="tz-chip tz-chip-{k}">{t}</span>'

# ------------------------------------------------------------------ complete profile
def dl(rows):
    return "\n".join(f'                  <div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)

def card(title, icon, body, edit=None, note=""):
    e = f'<a class="tz-act" href="{edit}" aria-label="تعديل {title}"><i class="bi bi-pencil" aria-hidden="true"></i></a>' if edit else ""
    n = f'<p class="tz-pcard-note">{note}</p>' if note else ""
    return f"""          <section class="tz-panel tz-pcard mb-4">
            <div class="tz-panel-head"><h2 class="tz-h2"><i class="bi {icon}" aria-hidden="true"></i>{title}</h2>{e}</div>
            <div class="tz-panel-body">{n}
{body}
            </div>
          </section>"""

def profile_head(badge, actions):
    return f"""      <section class="tz-panel tz-prof-head mb-4">
        <div class="tz-prof-logo" aria-hidden="true">ر</div>
        <div class="tz-prof-id">
          <h1 class="tz-h1">مؤسسة الرواد للتوريد {badge}</h1>
          <p>مورد مواد البناء والكهرباء</p>
          <ul class="tz-prof-meta">
            <li><i class="bi bi-geo-alt" aria-hidden="true"></i>الرياض، المملكة العربية السعودية</li>
            <li><i class="bi bi-calendar3" aria-hidden="true"></i>عضو منذ مارس 2022</li>
            <li><i class="bi bi-upc-scan" aria-hidden="true"></i>سجل تجاري <span dir="ltr">1010458721</span></li>
          </ul>
        </div>
        <div class="tz-prof-actions">{actions}</div>
      </section>
"""

def page_complete():
    st = ledger([
        ("bi-box-seam", "منتج منشور", "247", '<span class="tz-trend-up">+12</span> هذا الشهر'),
        ("bi-star", "تقييم العملاء", "4.8", "من 5 · 126 تقييمًا"),
        ("bi-lightning-charge", "متوسط وقت الرد", "2", "ساعة · أسرع من 70٪ من موردي قطاعك"),
        ("bi-check2-circle", "نسبة الرد على الطلبات", "86%", "الهدف 90٪ لتظهر أولًا"),
    ], "أداء المنشأة")
    docs = """              <ul class="tz-docs">
                <li><span class="tz-docicon is-ok"><i class="bi bi-file-earmark-check" aria-hidden="true"></i></span><div><b>السجل التجاري</b><small>رقم <span dir="ltr">1010458721</span> · ساري حتى 14 مارس 2027</small></div><span class="tz-docact">""" + C("ok", "تم التحقق") + """</span></li>
                <li><span class="tz-docicon is-ok"><i class="bi bi-receipt" aria-hidden="true"></i></span><div><b>شهادة ضريبة القيمة المضافة</b><small>الرقم <span dir="ltr">310245876500003</span></small></div><span class="tz-docact">""" + C("ok", "تم التحقق") + """</span></li>
                <li><span class="tz-docicon is-ok"><i class="bi bi-bank" aria-hidden="true"></i></span><div><b>خطاب الحساب البنكي (IBAN)</b><small>صادر من مصرف الراجحي</small></div><span class="tz-docact">""" + C("ok", "تم التحقق") + """</span></li>
                <li><span class="tz-docicon is-warn"><i class="bi bi-award" aria-hidden="true"></i></span><div><b>شهادة الجودة ISO 9001</b><small>اختيارية · رُفعت في 2 ديسمبر 2026</small></div><span class="tz-docact">""" + C("wait", "قيد المراجعة") + """</span></li>
              </ul>
              <label class="tz-btn tz-btn-secondary tz-btn-sm mt-3"><i class="bi bi-upload" aria-hidden="true"></i>ارفع وثيقة جديدة<input class="visually-hidden" type="file"></label>"""
    body = demo("profile.html") + profile_head(
        C("ok", '<i class="bi bi-patch-check-fill" aria-hidden="true"></i> مورد موثّق'),
        '<a class="tz-btn tz-btn-secondary" href="#preview"><i class="bi bi-eye" aria-hidden="true"></i>كما يراه العملاء</a>'
        '<a class="tz-btn tz-btn-primary" href="profile-step-1.html"><i class="bi bi-pencil-square" aria-hidden="true"></i>تعديل الملف</a>') + f"""{st}
      <div class="row g-4">
        <div class="col-xl-8">
{card("معلومات المنشأة", "bi-building", '                <dl class="tz-pdl">' + chr(10) + dl([("اسم المنشأة", "مؤسسة الرواد للتوريد"), ("النشاط الرئيسي", "مواد البناء والكهرباء"), ("رقم السجل التجاري", '<span dir="ltr">1010458721</span>'), ("المنطقة / المدينة", "منطقة الرياض · الرياض"), ("العنوان", "حي السلي، طريق الخرج، مبنى 12")]) + chr(10) + "                </dl>", "profile-step-1.html")}
{card("نوع المورد والمحتوى المحلي", "bi-patch-check", '                <dl class="tz-pdl">' + chr(10) + dl([("نوع المورد", "موزع أو وكيل"), ("منتجات وطنية بشهادة محتوى محلي", "نعم"), ("المصانع التي تمثّلها", '<span class="tz-chip tz-chip-ok">مصنع الشرق للوحات الكهربائية</span> <span class="tz-chip tz-chip-ok">الخليج للصناعات الكهربائية</span>'), ("خطاب الوكالة أو التفويض", '<span class="tz-muted">لم يُرفق بعد · اختياري</span>')]) + chr(10) + "                </dl>", "profile-step-1.html")}
{card("نبذة عن المنشأة", "bi-card-text", '                <p class="mb-0 tz-prose">نورّد الكابلات ولوحات التوزيع والإنارة ومستلزمات التمديدات الكهربائية للمشاريع السكنية والتجارية في الرياض والمنطقة الوسطى منذ 2018، مع توصيل للموقع وتركيب عند الطلب. نعمل مع أكثر من 40 مقاولًا ومطورًا عقاريًا.</p>', "profile-step-1.html")}
{card("معلومات التواصل", "bi-telephone", '                <dl class="tz-pdl">' + chr(10) + dl([("المسؤول", "نرمين علي · مديرة المبيعات"), ("الجوال", '<span dir="ltr">+966 55 214 8830</span> ' + C("ok", "موثّق")), ("البريد الإلكتروني", '<span dir="ltr">sales@alrowad.sa</span> ' + C("ok", "موثّق")), ("الموقع الإلكتروني", '<span dir="ltr">alrowad.sa</span>'), ("وسيلة التواصل المفضلة", "واتساب"), ("ساعات العمل", "الأحد – الخميس · 8:00ص – 5:00م")]) + chr(10) + "                </dl>", "profile-step-2.html",
     '<i class="bi bi-eye-slash" aria-hidden="true"></i> لا تظهر للعملاء إلا في المرحلة الثالثة من المحادثة «إتاحة معلومات التواصل».')}
{card("وثائق التحقق", "bi-patch-check", docs)}
        </div>
        <aside class="col-xl-4">
{card("معلومات الدفع والضريبة", "bi-credit-card", '                <dl class="tz-pdl is-stack">' + chr(10) + dl([("البنك", "مصرف الراجحي"), ("رقم الآيبان", '<span dir="ltr">SA•• •••• •••• •••• 4521</span>'), ("اسم صاحب الحساب", "مؤسسة الرواد للتوريد"), ("الرقم الضريبي", '<span dir="ltr">310245876500003</span>')]) + chr(10) + "                </dl>", "profile-step-3.html",
     '<i class="bi bi-lock" aria-hidden="true"></i> خاصة بك ولا تظهر للعملاء.')}
{card("مناطق التغطية", "bi-geo", '                <div class="d-flex flex-wrap gap-2">' + "".join(f'<span class="tz-tag">{r}</span>' for r in ["الرياض", "الخرج", "القصيم", "المنطقة الشرقية"]) + '</div>', "settings.html")}
          <section class="tz-panel tz-pcard">
            <div class="tz-panel-body">
              <h2 class="tz-h3 mb-2"><i class="bi bi-graph-up-arrow" aria-hidden="true"></i> أثر الملف المكتمل</h2>
              <p class="tz-small tz-ink-2 mb-0">الموردون الموثّقون يظهرون أولًا في نتائج البحث، وتُرسل إليهم طلبات التسعير الخاصة والمناقصات.</p>
            </div>
          </section>
        </aside>
      </div>
"""
    dlg = """
<!--DIALOGS-->
<div class="tz-dialog" id="preview" role="dialog" aria-modal="true" aria-labelledby="pv-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="pv-t">ملفك كما يراه العملاء</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">
    <div class="tz-preview">
      <div class="d-flex gap-3 align-items-center mb-3"><span class="tz-prof-logo is-sm" aria-hidden="true">ر</span><div><b class="d-block">مؤسسة الرواد للتوريد</b><small class="tz-muted">مواد البناء والكهرباء · الرياض</small></div></div>
      <div class="d-flex flex-wrap gap-2 mb-3">""" + C("ok", "مورد موثّق") + """<span class="tz-tag">★ 4.8</span><span class="tz-tag">يرد خلال ساعتين</span></div>
      <p class="tz-small mb-3">نورّد الكابلات ولوحات التوزيع والإنارة ومستلزمات التمديدات الكهربائية للمشاريع السكنية والتجارية...</p>
      <p class="tz-xs tz-muted mb-0"><i class="bi bi-eye-slash" aria-hidden="true"></i> الجوال والبريد والموقع مخفية حتى المرحلة الثالثة من المحادثة. بيانات الدفع لا تظهر أبدًا.</p>
    </div>
  </div>
  <footer><a class="tz-btn tz-btn-secondary" href="#">إغلاق</a></footer></div></div>
"""
    return meta("ملف المنشأة", [["ملف المنشأة", "profile.html"]]) + body + dlg

# ------------------------------------------------------------------ completion hub
def checklist(items):
    return "<ul class=\"tz-checks\">" + "".join(
        f'<li class="{"is-ok" if ok else ""}"><i class="bi {"bi-check-circle-fill" if ok else "bi-circle"}" aria-hidden="true"></i>{t}<span class="visually-hidden">{" (مكتمل)" if ok else " (ناقص)"}</span></li>' for t, ok in items) + "</ul>"

def csec(title, sub, icon, items, href, state, n, time=""):
    done = sum(1 for _, ok in items if ok)
    chip = {"done": C("ok", "مكتمل"), "part": C("wait", f"{done} من {len(items)}"), "todo": C("bad", "لم يبدأ"), "opt": C("mute", "اختياري")}[state]
    btn = ('<span class="tz-btn tz-btn-secondary w-100 is-disabled" aria-disabled="true"><i class="bi bi-check2" aria-hidden="true"></i>مكتمل</span>' if state == "done"
           else f'<a class="tz-btn {"tz-btn-primary" if state != "opt" else "tz-btn-secondary"} w-100" href="{href}">{"ابدأ" if state=="todo" else "أكمل" if state=="part" else "أضف الوثائق"}<i class="bi bi-arrow-left" aria-hidden="true"></i></a>')
    return f"""          <article class="tz-csec is-{state}">
            <header><span class="tz-csec-n" aria-hidden="true">{n}</span><span class="tz-csec-ic" aria-hidden="true"><i class="bi {icon}"></i></span><div><h3>{title}</h3><p>{sub}</p></div>{chip}</header>
            {checklist(items)}
            {btn}
          </article>"""

def page_incomplete():
    body = demo("profile-incomplete.html") + """      <div class="tz-page-head">
        <div><h1 class="tz-h1">أكمل ملف منشأتك</h1><p>الملف المكتمل يجعلك موردًا موثّقًا: تظهر أولًا في البحث وتصلك طلبات التسعير الخاصة والمناقصات.</p></div>
      </div>
      <section class="tz-panel tz-completion mb-4">
        <div class="tz-completion-ring" style="--p:40" role="img" aria-label="الملف مكتمل بنسبة 40٪"><b>40٪</b><small>مكتمل</small></div>
        <div class="tz-completion-body">
          <h2 class="tz-h2">بقيت خطوتان على التوثيق</h2>
          <p>أكمل معلومات التواصل والدفع ثم أرسل الملف للمراجعة. يستغرق ذلك نحو 6 دقائق.</p>
          <ol class="tz-milestones" aria-label="مراحل الملف">
            <li class="is-done"><span>إنشاء الحساب</span></li>
            <li class="is-done"><span>معلومات المنشأة</span></li>
            <li class="is-current" aria-current="step"><span>التواصل</span></li>
            <li><span>الدفع والضريبة</span></li>
            <li><span>المراجعة والتوثيق</span></li>
          </ol>
        </div>
        <div class="tz-completion-cta"><a class="tz-btn tz-btn-primary" href="profile-step-2.html">تابع من حيث توقفت<i class="bi bi-arrow-left" aria-hidden="true"></i></a><small>آخر حفظ: أمس 9:40م</small></div>
      </section>
      <section class="tz-verified-banner mb-4">
        <span class="tz-vb-ic" aria-hidden="true"><i class="bi bi-patch-check-fill"></i></span>
        <div><h2>ما الذي تحصل عليه بعد التوثيق؟</h2>
          <ul><li><i class="bi bi-check2" aria-hidden="true"></i>شارة «مورد موثّق» على منتجاتك وعروضك</li><li><i class="bi bi-check2" aria-hidden="true"></i>طلبات التسعير الخاصة والمناقصات من إدارة المنصة</li><li><i class="bi bi-check2" aria-hidden="true"></i>ترتيب أعلى في نتائج بحث العملاء</li></ul></div>
      </section>
      <div class="tz-csec-grid">
""" + "\n".join([
        csec("معلومات المنشأة", "الشعار، السجل التجاري، العنوان، الوصف", "bi-building", [("شعار المنشأة", True), ("رقم السجل التجاري", True), ("العنوان والمدينة", True), ("وصف النشاط", True)], "profile-step-1.html", "done", 1),
        csec("معلومات التواصل", "المسؤول، الجوال، البريد، ساعات العمل", "bi-telephone", [("اسم المسؤول", True), ("رقم جوال موثّق", False), ("بريد إلكتروني موثّق", False), ("ساعات العمل", False)], "profile-step-2.html", "part", 2, "دقيقتان"),
        csec("الدفع والضريبة", "الحساب البنكي، الآيبان، الرقم الضريبي", "bi-credit-card", [("البنك واسم صاحب الحساب", False), ("رقم الآيبان", False), ("الرقم الضريبي", False)], "profile-step-3.html", "todo", 3, "3 دقائق"),
        csec("الوثائق والمراجعة", "نسخ الوثائق الرسمية ثم الإرسال للتوثيق", "bi-patch-check", [("صورة السجل التجاري", False), ("شهادة ضريبة القيمة المضافة", False), ("خطاب الآيبان من البنك", False)], "profile-step-4.html", "todo", 4, "دقيقة"),
    ]) + """
      </div>
      <div class="tz-notice tz-notice-info mt-4"><i class="bi bi-life-preserver" aria-hidden="true"></i><p><strong>تحتاج مساعدة في إكمال الملف؟</strong> <label class="tz-link-btn" for="help-open">تحدث مع فريق الدعم</label> وسنساعدك خطوة بخطوة.</p></div>
"""
    return meta("أكمل ملف منشأتك", [["ملف المنشأة", "profile.html"], ["إكمال الملف", "profile-incomplete.html"]]) + body

# ------------------------------------------------------------------ wizard
STEPS = [("profile-step-1.html", "معلومات المنشأة"), ("profile-step-2.html", "معلومات التواصل"), ("profile-step-3.html", "الدفع والضريبة"), ("profile-step-4.html", "المراجعة والإرسال")]
def stepper(cur):
    out = []
    for i, (h, n) in enumerate(STEPS, 1):
        cls = "is-current" if i == cur else "is-done" if i < cur else ""
        icon = "✓" if i < cur else str(i)
        a = ' aria-current="step"' if i == cur else ""
        out.append(f'<li><a class="{cls}" href="{h}"{a}><i class="n">{icon}</i>{n}</a></li>')
    return '      <ol class="tz-bidsteps" aria-label="خطوات إكمال الملف">' + "".join(out) + "</ol>\n"

def wizard(cur, title, sub, icon, form, bar, side="", dialogs=""):
    h, name = STEPS[cur - 1]
    head = f"""      <div class="tz-page-head">
        <div><h1 class="tz-h1">إكمال ملف المنشأة</h1><p>الخطوة {cur} من 4 · يُحفظ تقدّمك تلقائيًا ويمكنك المتابعة لاحقًا.</p></div>
        <a class="tz-btn tz-btn-secondary" href="profile-incomplete.html"><i class="bi bi-x-lg" aria-hidden="true"></i>إنهاء والمتابعة لاحقًا</a>
      </div>
"""
    return (meta(f"{name} — إكمال الملف", [["ملف المنشأة", "profile.html"], ["إكمال الملف", "profile-incomplete.html"], [name, h]])
            + head + stepper(cur) + f"""      <div class="row g-4">
        <div class="col-xl-8">
          <form class="tz-panel" action="#" method="post" aria-labelledby="ws-h" novalidate>
            <div class="tz-panel-head"><div class="d-flex gap-3 align-items-start"><span class="tz-team-ic" aria-hidden="true"><i class="bi {icon}"></i></span><div><h2 class="tz-h2" id="ws-h">{title}</h2><p>{sub}</p></div></div></div>
            <div class="tz-panel-body">
{form}
            </div>
          </form>
        </div>
        <aside class="col-xl-4">
{side}
        </aside>
      </div>
{bar}
""" + (("\n<!--DIALOGS-->\n" + dialogs) if dialogs else ""))

def bar(cur, nxt_label, nxt_href, left_note):
    prev = f'<a class="tz-btn tz-btn-secondary" href="{STEPS[cur-2][0]}"><i class="bi bi-arrow-right" aria-hidden="true"></i>السابق</a>' if cur > 1 else ""
    return (f'      <div class="tz-actionbar2"><p>{left_note}</p><div class="d-flex flex-wrap">'
            f'<button class="tz-btn tz-btn-secondary" type="button"><i class="bi bi-save" aria-hidden="true"></i>حفظ كمسودة</button>{prev}'
            f'<a class="tz-btn tz-btn-primary" href="{nxt_href}">{nxt_label}<i class="bi bi-arrow-left" aria-hidden="true"></i></a></div></div>')

def tip(title, body, icon="bi-lightbulb"):
    return f"""          <section class="tz-panel tz-pcard mb-4"><div class="tz-panel-body"><h2 class="tz-h3 mb-2"><i class="bi {icon}" aria-hidden="true"></i> {title}</h2>{body}</div></section>"""

HELP = tip("تحتاج مساعدة؟", '<p class="tz-small tz-ink-2 mb-2">فريق الدعم متاح من الأحد إلى الخميس، 9ص – 5م.</p><label class="tz-link-btn" for="help-open"><i class="bi bi-chat-dots" aria-hidden="true"></i> تحدث مع الدعم</label>', "bi-life-preserver")

def f(label, ctrl, cols="col-md-6", req=True, hint="", opt=False):
    r = '<span class="tz-req">*</span>' if req else ('<span class="tz-opt">اختياري</span>' if opt else "")
    h = f'<div class="form-text">{hint}</div>' if hint else ""
    return f'              <div class="{cols}">{label.replace("§", r)}{ctrl}{h}</div>'

def lbl(for_, text): return f'<label class="form-label" for="{for_}">{text}§</label>'

def step1():
    form = """              <div class="tz-logo-up mb-4">
                <span class="tz-prof-logo" aria-hidden="true">ر</span>
                <div><b class="d-block mb-1">شعار المنشأة<span class="tz-req">*</span></b><small class="tz-muted d-block mb-2">PNG أو JPG أو SVG · مربع بحد أدنى 400×400 بكسل · حتى 2 ميجابايت</small>
                  <label class="tz-btn tz-btn-secondary tz-btn-sm m-0" for="lg"><i class="bi bi-arrow-repeat" aria-hidden="true"></i>تغيير الشعار<input class="visually-hidden" type="file" id="lg" accept="image/png,image/jpeg,image/svg+xml"></label></div>
              </div>
              <div class="row g-3">
""" + "\n".join([
        f(lbl("c-name", "الاسم التجاري"), '<input class="form-control" id="c-name" value="مؤسسة الرواد للتوريد" required>', "col-md-6", hint="كما يظهر في السجل التجاري."),
        f(lbl("c-cr", "رقم السجل التجاري"), '<input class="form-control tz-ltr" id="c-cr" value="1010458721" dir="ltr" inputmode="numeric" maxlength="10" required>', hint="10 أرقام."),
        f(lbl("c-sec", "النشاط الرئيسي"), '<select class="form-select" id="c-sec" required><option>مواد البناء والكهرباء</option><option>المعدات الصناعية</option><option>الأثاث والتجهيزات</option><option>تقنية المعلومات</option></select>'),
        f(lbl("c-year", "سنة التأسيس"), '<input class="form-control tz-ltr" id="c-year" value="2018" dir="ltr" inputmode="numeric" maxlength="4">', req=False, opt=True),
        f(lbl("c-reg", "المنطقة"), '<select class="form-select" id="c-reg" required><option>منطقة الرياض</option><option>منطقة مكة المكرمة</option><option>المنطقة الشرقية</option></select>'),
        f(lbl("c-city", "المدينة"), '<select class="form-select" id="c-city" required><option>الرياض</option><option>الخرج</option><option>الدرعية</option></select>', hint="تتغير القائمة حسب المنطقة."),
        f(lbl("c-addr", "العنوان الوطني المختصر"), '<input class="form-control tz-ltr" id="c-addr" value="RSLA1234" dir="ltr" maxlength="8">', req=False, opt=True, hint="4 أحرف و4 أرقام، مثل RSLA1234."),
        f(lbl("c-zip", "الرمز البريدي"), '<input class="form-control tz-ltr" id="c-zip" value="14322" dir="ltr" inputmode="numeric" maxlength="5" required>'),
        f(lbl("c-det", "العنوان التفصيلي"), '<input class="form-control" id="c-det" value="حي السلي، طريق الخرج، مبنى 12" required>', "col-12"),
        f(lbl("c-desc", "وصف نشاط المنشأة"), '<textarea class="form-control" id="c-desc" rows="4" maxlength="500" required>نورّد الكابلات ولوحات التوزيع والإنارة ومستلزمات التمديدات الكهربائية للمشاريع السكنية والتجارية في الرياض والمنطقة الوسطى منذ 2018، مع توصيل للموقع وتركيب عند الطلب.</textarea>', "col-12",
          hint='<span class="d-flex justify-content-between"><span>اذكر ما تورّده، ولمن، وأين. يظهر للعملاء في ملفك.</span><span class="tz-num">168 / 500</span></span>'),
    ]) + "\n              </div>" + """
              <h3 class="tz-h3 mt-4 mb-1">نوع المورد والمحتوى المحلي</h3>
              <p class="tz-small tz-muted mb-3">بيانات الشهادة اختيارية ولا تؤخر توثيق حسابك، ويمكنك تحديثها في أي وقت.</p>
""" + stype_block("c-", "dist", "yes", ("مصنع الشرق للوحات الكهربائية", "الخليج للصناعات الكهربائية"))
    side = tip("لماذا نطلب هذه البيانات؟", '<p class="tz-small tz-ink-2 mb-0">نطابق الاسم ورقم السجل مع وزارة التجارة عند التوثيق. تأكد أن الاسم مطابق للسجل تمامًا لتجنّب رفض الطلب.</p>', "bi-info-circle") + "\n" + HELP
    return wizard(1, "معلومات المنشأة", "البيانات الأساسية التي تعرّف العملاء بمنشأتك.", "bi-building", form,
                  bar(1, "التالي: معلومات التواصل", "profile-step-2.html", "الحقول المطلوبة: <strong>9 من 9 مكتملة</strong>"), side)

def step2():
    radios = "".join(f'<label class="tz-perm" for="pc{i}"><input class="form-check-input" type="radio" name="pc" id="pc{i}"{" checked" if i==2 else ""}><span><b><i class="bi {ic}" aria-hidden="true"></i> {t}</b></span></label>' for i,(ic,t) in enumerate([("bi-telephone","اتصال هاتفي"),("bi-envelope","بريد إلكتروني"),("bi-whatsapp","واتساب")],1))
    days = "".join(f'<label class="tz-day"><input type="checkbox" class="visually-hidden"{" checked" if d not in ("الجمعة","السبت") else ""}><span>{d}</span></label>' for d in ["الأحد","الإثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت"])
    form = """              <div class="tz-notice tz-notice-neutral mb-4"><i class="bi bi-eye-slash" aria-hidden="true"></i><p>تبقى بيانات التواصل مخفية عن العملاء حتى تصل المحادثة إلى المرحلة الثالثة «إتاحة معلومات التواصل».</p></div>
              <h3 class="tz-h3 mb-3">المسؤول عن الحساب</h3>
              <div class="row g-3 mb-4">
""" + "\n".join([
        f(lbl("p-name", "الاسم الكامل"), '<input class="form-control" id="p-name" value="نرمين علي" autocomplete="name" required>'),
        f(lbl("p-role", "المنصب"), '<input class="form-control" id="p-role" value="مديرة المبيعات" autocomplete="organization-title" required>'),
        f(lbl("p-mob", "رقم الجوال"), '<div class="tz-verify"><div class="tz-tel" dir="ltr"><span class="tz-tel-cc" aria-hidden="true">+966</span><input class="form-control" id="p-mob" name="mobile" type="tel" value="55 214 8830" inputmode="tel" autocomplete="tel-national" required aria-describedby="p-mob-cc"><span class="visually-hidden" id="p-mob-cc">رمز الدولة +966</span></div><a class="tz-btn tz-btn-secondary tz-btn-sm" href="#otp">تحقق</a></div>', hint="سنرسل رمزًا من 4 أرقام للتحقق."),
        f(lbl("p-em", "البريد الإلكتروني"), '<div class="tz-verify"><input class="form-control tz-ltr" id="p-em" type="email" value="sales@alrowad.sa" dir="ltr" autocomplete="email" required>' + C("ok", "تم التحقق") + '</div>'),
        f(lbl("p-land", "الهاتف الثابت"), '<div class="tz-tel" dir="ltr"><span class="tz-tel-cc" aria-hidden="true">+966</span><input class="form-control" id="p-land" name="landline" type="tel" placeholder="11 234 5678" inputmode="tel" autocomplete="tel-national"></div>', req=False, opt=True),
        f(lbl("p-web", "الموقع الإلكتروني أو المتجر"), '<input class="form-control tz-ltr" id="p-web" type="url" value="https://alrowad.sa" dir="ltr">', req=False, opt=True),
    ]) + f"""
              </div>
              <fieldset class="mb-4"><legend class="tz-h3 mb-1">وسيلة التواصل المفضلة<span class="tz-req">*</span></legend><p class="tz-small tz-muted mb-2">نستخدمها لإبلاغك بالطلبات العاجلة.</p><div class="tz-perms is-3">{radios}</div></fieldset>
              <fieldset class="mb-4"><legend class="tz-h3 mb-2">ساعات العمل<span class="tz-req">*</span></legend>
                <div class="tz-days mb-3" role="group" aria-label="أيام العمل">{days}</div>
                <div class="row g-3" style="max-width:420px"><div class="col-6"><label class="form-label" for="h-from">من</label>{time_select("h-from", "hours_from", "08:00", "بداية ساعات العمل")}</div><div class="col-6"><label class="form-label" for="h-to">إلى</label>{time_select("h-to", "hours_to", "17:00", "نهاية ساعات العمل")}</div></div>
                <p class="tz-small tz-muted mt-2 mb-0">يظهر للعملاء «يرد عادةً خلال ساعات العمل».</p>
              </fieldset>
              <details class="tz-collapse"><summary>روابط التواصل الاجتماعي <span class="tz-opt">اختياري</span></summary>
                <div class="row g-3 mt-1">""" + "".join(f'<div class="col-md-6"><label class="form-label" for="s{i}"><i class="bi {ic}" aria-hidden="true"></i> {n}</label><input class="form-control tz-ltr" id="s{i}" dir="ltr" placeholder="{ph}"></div>' for i,(ic,n,ph) in enumerate([("bi-linkedin","LinkedIn","linkedin.com/company/…"),("bi-twitter-x","X","x.com/…"),("bi-instagram","Instagram","instagram.com/…"),("bi-facebook","Facebook","facebook.com/…")],1)) + """</div>
              </details>"""
    side = tip("الجوال والبريد الموثّقان", '<p class="tz-small tz-ink-2 mb-0">نتحقق منهما مرة واحدة لنضمن وصول الطلبات العاجلة إليك. التحقق من الجوال مطلوب لإكمال هذه الخطوة.</p>', "bi-shield-check") + "\n" + HELP
    otp = """<div class="tz-dialog" id="otp" role="dialog" aria-modal="true" aria-labelledby="otp-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="otp-t">أدخل رمز التحقق</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><p>أرسلنا رمزًا من 4 أرقام إلى <span dir="ltr">+966 55 214 8830</span>.</p>
    <label class="visually-hidden" for="otp-c">رمز التحقق</label>
    <div class="tz-code" style="--n:4"><div class="tz-code-boxes" aria-hidden="true"><span></span><span></span><span></span><span></span></div><input id="otp-c" inputmode="numeric" pattern="[0-9]{4}" maxlength="4" autocomplete="one-time-code"></div>
    <p class="tz-small tz-muted mt-3 mb-0">لم يصلك الرمز؟ يمكنك إعادة الإرسال بعد 0:45</p></div>
  <footer><a class="tz-btn tz-btn-primary" href="#">تحقق</a><a class="tz-btn tz-btn-secondary" href="#">إلغاء</a></footer></div></div>
"""
    return wizard(2, "معلومات التواصل", "كيف يتواصل معك العملاء وفريق المنصة.", "bi-telephone", form,
                  bar(2, "التالي: الدفع والضريبة", "profile-step-3.html", '<i class="bi bi-info-circle" aria-hidden="true"></i> تحقق من رقم الجوال قبل الإرسال للتوثيق'), side + TP_SCRIPT, otp)

def step3():
    form = """              <div class="tz-notice tz-notice-neutral mb-4"><i class="bi bi-lock" aria-hidden="true"></i><p>بيانات الدفع مشفّرة ولا تظهر للعملاء. تُستخدم لاستلام مستحقاتك وإصدار الفواتير.</p></div>
              <h3 class="tz-h3 mb-3"><i class="bi bi-bank" aria-hidden="true"></i> الحساب البنكي</h3>
              <div class="row g-3 mb-4">
""" + "\n".join([
        f(lbl("b-iban", "رقم الآيبان (IBAN)"), '<input class="form-control tz-ltr tz-mono" id="b-iban" value="SA03 8000 0000 6080 1016 7519" dir="ltr" maxlength="29" autocomplete="off" required>', "col-12",
          hint='<span class="text-success"><i class="bi bi-check-circle-fill" aria-hidden="true"></i> رقم صحيح · مصرف الراجحي</span> — نتعرّف على البنك من الآيبان تلقائيًا.'),
        f(lbl("b-bank", "البنك"), '<input class="form-control" id="b-bank" value="مصرف الراجحي" readonly aria-readonly="true">', hint="يُملأ تلقائيًا."),
        f(lbl("b-holder", "اسم صاحب الحساب"), '<input class="form-control" id="b-holder" value="مؤسسة الرواد للتوريد" required>', hint="يجب أن يطابق الاسم في السجل التجاري."),
        f(lbl("b-swift", "رمز SWIFT"), '<input class="form-control tz-ltr" id="b-swift" value="RJHISARI" dir="ltr" maxlength="11">', req=False, opt=True, hint="للتحويلات الدولية فقط."),
        f(lbl("b-cur", "عملة الحساب"), '<input class="form-control" id="b-cur" value="ريال سعودي (SAR)" readonly aria-readonly="true">', req=False),
    ]) + """
              </div>
              <h3 class="tz-h3 mb-3"><i class="bi bi-receipt" aria-hidden="true"></i> المعلومات الضريبية</h3>
              <fieldset class="mb-3"><legend class="form-label">هل منشأتك مسجّلة في ضريبة القيمة المضافة؟<span class="tz-req">*</span></legend>
                <div class="tz-perms is-2"><label class="tz-perm" for="v1"><input class="form-check-input" type="radio" name="vat" id="v1" checked><span><b>نعم، مسجّلة</b><small>سنضيف الضريبة على فواتيرك</small></span></label><label class="tz-perm" for="v2"><input class="form-check-input" type="radio" name="vat" id="v2"><span><b>غير مسجّلة</b><small>الإيرادات أقل من حد التسجيل الإلزامي</small></span></label></div>
              </fieldset>
              <div class="row g-3">
""" + "\n".join([
        f(lbl("t-vat", "الرقم الضريبي"), '<input class="form-control tz-ltr" id="t-vat" value="310245876500003" dir="ltr" inputmode="numeric" maxlength="15" pattern="3[0-9]{13}3" required>', hint="15 رقمًا، يبدأ بـ 3 وينتهي بـ 3."),
        f(lbl("t-type", "نوع المنشأة"), '<select class="form-select" id="t-type" required><option>مؤسسة فردية</option><option>شركة ذات مسؤولية محدودة</option><option>شركة مساهمة</option></select>'),
    ]) + "\n              </div>"
    side = tip("لماذا خطاب الآيبان؟", '<p class="tz-small tz-ink-2 mb-0">في الخطوة التالية سنطلب خطابًا من بنكك يثبت ملكية الحساب. يمكنك طلبه من تطبيق البنك عادةً خلال دقائق.</p>', "bi-info-circle") + "\n" + HELP
    return wizard(3, "الدفع والضريبة", "حسابك البنكي لاستلام المستحقات، وبياناتك الضريبية للفواتير.", "bi-credit-card", form,
                  bar(3, "التالي: المراجعة والإرسال", "profile-step-4.html", 'الحقول المطلوبة: <strong>6 من 6 مكتملة</strong>'), side)

def step4():
    def rsec(title, icon, rows, href):
        return f"""              <section class="tz-review">
                <header><h3><i class="bi {icon}" aria-hidden="true"></i>{title}</h3><a class="tz-link-btn" href="{href}"><i class="bi bi-pencil" aria-hidden="true"></i>تعديل</a></header>
                <dl class="tz-pdl">{"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in rows)}</dl>
              </section>"""
    def up(name, sub, state):
        if state == "ok":
            return f'<li><span class="tz-docicon is-ok"><i class="bi bi-file-earmark-check" aria-hidden="true"></i></span><div><b>{name}</b><small>{sub}</small></div><span class="tz-docact">{C("ok","مرفوع")}<button class="tz-act is-danger" type="button" aria-label="حذف {name}"><i class="bi bi-trash3" aria-hidden="true"></i></button></span></li>'
        return f'<li><span class="tz-docicon is-miss"><i class="bi bi-file-earmark-arrow-up" aria-hidden="true"></i></span><div><b>{name}</b><small>{sub}</small></div><span class="tz-docact"><label class="tz-btn tz-btn-primary tz-btn-sm m-0"><i class="bi bi-upload" aria-hidden="true"></i>ارفع<input class="visually-hidden" type="file" accept=".pdf,.jpg,.png"></label></span></li>'
    form = "\n".join([
        rsec("معلومات المنشأة", "bi-building", [("الاسم التجاري", "مؤسسة الرواد للتوريد"), ("السجل التجاري", '<span dir="ltr">1010458721</span>'), ("النشاط", "مواد البناء والكهرباء"), ("العنوان", "الرياض، حي السلي، طريق الخرج")], "profile-step-1.html"),
        rsec("معلومات التواصل", "bi-telephone", [("المسؤول", "نرمين علي · مديرة المبيعات"), ("الجوال", '<span dir="ltr">+966 55 214 8830</span> ' + C("ok", "موثّق")), ("البريد", '<span dir="ltr">sales@alrowad.sa</span> ' + C("ok", "موثّق")), ("ساعات العمل", "الأحد – الخميس · 8:00ص – 5:00م")], "profile-step-2.html"),
        rsec("الدفع والضريبة", "bi-credit-card", [("البنك", "مصرف الراجحي"), ("الآيبان", '<span dir="ltr">SA03 •••• •••• •••• 7519</span>'), ("الرقم الضريبي", '<span dir="ltr">310245876500003</span>')], "profile-step-3.html"),
    ]) + """
              <section class="tz-review">
                <header><h3><i class="bi bi-paperclip" aria-hidden="true"></i>الوثائق المطلوبة للتوثيق</h3><span class="tz-small tz-muted">PDF أو صورة · حتى 5 ميجابايت</span></header>
                <ul class="tz-docs">
                  """ + up("صورة السجل التجاري", "CR_alrowad.pdf · 840 كيلوبايت", "ok") + """
                  """ + up("شهادة ضريبة القيمة المضافة", "VAT_certificate.pdf · 410 كيلوبايت", "ok") + """
                  """ + up("خطاب الآيبان من البنك", "IBAN_letter.pdf · 220 كيلوبايت", "ok") + """
                  <li><span class="tz-docicon"><i class="bi bi-award" aria-hidden="true"></i></span><div><b>شهادات الجودة والتراخيص الإضافية</b><small>اختيارية · ترفع ترتيبك لدى العملاء</small></div><span class="tz-docact"><label class="tz-btn tz-btn-secondary tz-btn-sm m-0"><i class="bi bi-plus-lg" aria-hidden="true"></i>أضف<input class="visually-hidden" type="file" multiple></label></span></li>
                </ul>
              </section>
              <div class="form-check mt-2"><input class="form-check-input" type="checkbox" id="agree" required><label class="form-check-label" for="agree">أقرّ بأن البيانات والوثائق صحيحة ومطابقة للسجلات الرسمية، وأوافق على <a href="#">شروط استخدام المنصة للموردين</a>.</label></div>"""
    side = tip("ماذا يحدث بعد الإرسال؟", """<ol class="tz-timeline mb-0"><li class="is-now">تراجع إدارة المنصة الوثائق<time>خلال يومي عمل</time></li><li>نُبلغك بالنتيجة بالبريد والإشعارات<time>—</time></li><li>تظهر شارة «مورد موثّق» على ملفك<time>فور الموافقة</time></li></ol>""", "bi-hourglass-split") + "\n" + HELP
    dlg = """<div class="tz-dialog" id="submit-profile" role="dialog" aria-modal="true" aria-labelledby="sp-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="sp-t">إرسال الملف للتوثيق؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">ستراجع إدارة المنصة بياناتك ووثائقك خلال يومي عمل. يمكنك استخدام المنصة كالمعتاد أثناء المراجعة، لكن لا يمكن تعديل الاسم والسجل التجاري والآيبان حتى تنتهي.</div>
  <footer><a class="tz-btn tz-btn-primary" href="profile-submitted.html"><i class="bi bi-send" aria-hidden="true"></i>أرسل للتوثيق</a><a class="tz-btn tz-btn-secondary" href="#">عد للمراجعة</a></footer></div></div>
"""
    b = ('      <div class="tz-actionbar2"><p><i class="bi bi-check-circle-fill text-success" aria-hidden="true"></i> كل شيء جاهز · أكّد الإقرار ثم أرسل</p><div class="d-flex flex-wrap">'
         '<a class="tz-btn tz-btn-secondary" href="profile-step-3.html"><i class="bi bi-arrow-right" aria-hidden="true"></i>السابق</a>'
         '<a class="tz-btn tz-btn-primary" href="#submit-profile"><i class="bi bi-send" aria-hidden="true"></i>أرسل للتوثيق</a></div></div>')
    return wizard(4, "المراجعة والإرسال", "تأكد من بياناتك وارفع الوثائق الرسمية، ثم أرسل الملف لإدارة المنصة.", "bi-patch-check", form, b, side, dlg)

def page_submitted():
    body = demo("profile-submitted.html") + profile_head(C("wait", '<i class="bi bi-hourglass-split" aria-hidden="true"></i> قيد التوثيق'),
        '<a class="tz-btn tz-btn-secondary" href="profile-step-4.html"><i class="bi bi-eye" aria-hidden="true"></i>عرض ما أرسلته</a>') + """      <section class="tz-result is-pending mb-4"><i class="bi bi-send-check" aria-hidden="true"></i><div><h2>أُرسل ملفك للتوثيق</h2><p>أُرسل في 5 ديسمبر 2026 · رقم الطلب <span dir="ltr">VR-20871</span>. نتوقع الرد خلال يومي عمل، وسنبلغك بالبريد والإشعارات.</p></div></section>
      <div class="row g-4">
        <div class="col-xl-8">
          <section class="tz-panel mb-4"><div class="tz-panel-head"><h2 class="tz-h2">مراحل التوثيق</h2></div><div class="tz-panel-body">
            <ol class="tz-steps mb-4"><li class="is-done"><span>إكمال الملف</span></li><li class="is-done"><span>إرسال الوثائق</span></li><li class="is-current" aria-current="step"><span>مراجعة الإدارة</span></li><li><span>مورد موثّق</span></li></ol>
            <ul class="tz-docs">
              <li><span class="tz-docicon is-warn"><i class="bi bi-file-earmark-text" aria-hidden="true"></i></span><div><b>صورة السجل التجاري</b><small>تطابق الاسم ورقم السجل مع وزارة التجارة</small></div><span class="tz-docact">""" + C("wait", "قيد المراجعة") + """</span></li>
              <li><span class="tz-docicon is-ok"><i class="bi bi-receipt" aria-hidden="true"></i></span><div><b>شهادة ضريبة القيمة المضافة</b><small>تم التحقق آليًا من هيئة الزكاة والضريبة والجمارك</small></div><span class="tz-docact">""" + C("ok", "تم التحقق") + """</span></li>
              <li><span class="tz-docicon is-warn"><i class="bi bi-bank" aria-hidden="true"></i></span><div><b>خطاب الآيبان</b><small>مطابقة اسم صاحب الحساب</small></div><span class="tz-docact">""" + C("wait", "قيد المراجعة") + """</span></li>
            </ul>
          </div></section>
        </div>
        <aside class="col-xl-4">
""" + tip("أثناء المراجعة", '<ul class="tz-small tz-ink-2 mb-0 ps-3"><li>يمكنك إضافة المنتجات والرد على الطلبات كالمعتاد.</li><li>لا يمكن تعديل الاسم والسجل التجاري والآيبان مؤقتًا.</li><li>إن احتجنا وثيقة إضافية سنطلبها منك هنا.</li></ul>', "bi-info-circle") + "\n" + HELP + """
        </aside>
      </div>
"""
    return meta("ملف المنشأة — قيد التوثيق", [["ملف المنشأة", "profile.html"]]) + body

for name, fn in [("profile.html", page_complete), ("profile-incomplete.html", page_incomplete), ("profile-step-1.html", step1),
                 ("profile-step-2.html", step2), ("profile-step-3.html", step3), ("profile-step-4.html", step4), ("profile-submitted.html", page_submitted)]:
    (OUT / name).write_text(fn(), encoding="utf-8")
print("ok")
