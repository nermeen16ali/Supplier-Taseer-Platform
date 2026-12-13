"""Generates the help-centre support pages (run before build.py)."""
import json
import sys as _sys; _sys.path.insert(0, __import__("os").path.dirname(__file__))
from gen_commission import STMTS as _STMTS, invoice_dialog as _invoice_dialog
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src" / "pages"
C = lambda k, t: f'<span class="tz-chip tz-chip-{k}">{t}</span>'
def meta(title, crumbs): return "<!--META " + json.dumps({"title": title, "nav": "help", "crumbs": [["مركز المساعدة", "user-guide.html"]] + crumbs}, ensure_ascii=False) + "-->\n"

def hubnav(cur):
    on = ' class="is-on" aria-current="page"'
    return f"""      <nav class="tz-hubnav" aria-label="مركز المساعدة">
        <a href="user-guide.html"{on if cur=="guide" else ""}><i class="bi bi-journal-text" aria-hidden="true"></i>دليل الاستخدام</a>
        <a href="support.html"{on if cur=="tickets" else ""}><i class="bi bi-headset" aria-hidden="true"></i>طلبات الدعم <span class="tz-count">2</span></a>
        <label class="tz-hubnav-chat" for="help-open"><i class="bi bi-chat-dots" aria-hidden="true"></i>محادثة فورية</label>
      </nav>
"""

CATS = [("acc", "bi-patch-check", "الحساب والتوثيق", "ملف المنشأة، الوثائق، الدخول"),
        ("bill", "bi-receipt", "العمولة والفوترة", "الفواتير، الدفع، التصريح بالمبيعات"),
        ("deal", "bi-chat-left-text", "عميل أو محادثة", "طلب تسعير، سلوك عميل، مراحل المحادثة"),
        ("opp", "bi-briefcase", "المناقصات والطلبات الخاصة", "المواعيد، المستندات، النتائج"),
        ("tech", "bi-bug", "مشكلة تقنية", "خطأ في صفحة، الاستيراد، الصور")]
CAT = {k: (ic, n) for k, ic, n, _ in CATS}
ST = {"wait": ("wait", "بانتظار ردك"), "work": ("work", "قيد المعالجة"), "done": ("ok", "تم الحل"), "closed": ("mute", "مغلق")}
TICKETS = [("SR-1087", "acc", "رفض توثيق الحساب: خطاب الآيبان غير واضح", "wait", "منذ ساعتين", "3 ديسمبر", 4),
           ("SR-1081", "bill", "استفسار عن مبيعات مصرّح بها مرتين في فاتورة أكتوبر", "work", "أمس", "1 ديسمبر", 2),
           ("SR-1074", "tech", "لا تظهر صور المنتجات بعد استيراد ملف Excel", "done", "22 نوفمبر", "20 نوفمبر", 5),
           ("SR-1069", "opp", "طلب تمديد موعد الاستفسارات في مناقصة TN-064", "closed", "14 نوفمبر", "12 نوفمبر", 3)]

def tslug(tid): return "support-ticket.html" if tid == "SR-1087" else f"support-ticket-{tid[3:]}.html"

def row(tid, cat, subj, st, upd, created, n):
    ic, cn = CAT[cat]; k, sl = ST[st]
    f = "1" if st in ("wait", "work") else "2"
    href = tslug(tid)
    hint = '<span class="tz-xs text-warning-emphasis d-block mt-1"><i class="bi bi-reply" aria-hidden="true"></i> الدعم ينتظر ردك</span>' if st == "wait" else ""
    return f"""                <tr data-f="{f}"{' class="is-attn"' if st=="wait" else ""}>
                  <td class="is-main"><a class="tz-row-link" href="{href}">{subj}<span class="tz-row-sub"><span dir="ltr">{tid}</span> · {n} رسائل</span></a>{hint}</td>
                  <td data-label="التصنيف" class="tz-small text-nowrap"><i class="bi {ic} tz-muted" aria-hidden="true"></i> {cn}</td>
                  <td data-label="الحالة">{C(k, sl)}</td>
                  <td data-label="آخر تحديث" class="tz-small text-nowrap">{upd}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-act" href="{href}" aria-label="عرض الطلب {tid}"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""

def tickets():
    rows = "\n".join(row(*t) for t in TICKETS)
    return meta("طلبات الدعم", [["طلبات الدعم", "support.html"]]) + hubnav("tickets") + f"""      <div class="tz-page-head">
        <div><h1 class="tz-h1">طلبات الدعم</h1><p>للمشكلات التي تحتاج متابعة: التوثيق، الفواتير، العملاء، أو الأخطاء التقنية. لسؤال سريع استخدم <label class="tz-link-btn" for="help-open">المحادثة الفورية</label>.</p></div>
        <a class="tz-btn tz-btn-primary" href="support-new.html"><i class="bi bi-plus-lg" aria-hidden="true"></i>طلب دعم جديد</a>
      </div>
      <div class="tz-notice tz-notice-warn mb-4"><i class="bi bi-reply" aria-hidden="true"></i><p><strong>طلب واحد ينتظر ردك.</strong> سيُغلق تلقائيًا إن لم ترد خلال 3 أيام. <a href="support-ticket.html">افتح SR-1087</a></p></div>
      <section class="tz-panel tz-ftabs">
        <input class="tz-f" type="radio" name="f" id="f0">
        <input class="tz-f" type="radio" name="f" id="f1" checked>
        <input class="tz-f" type="radio" name="f" id="f2">
        <div class="tz-ftabs-nav" role="tablist" aria-label="حالة الطلب">
          <label for="f1">المفتوحة <span class="tz-count">2</span></label>
          <label for="f2">المغلقة <span class="tz-count">2</span></label>
          <label for="f0">الكل <span class="tz-count">4</span></label>
        </div>
        <div class="tz-table-wrap tz-fbody">
          <table class="tz-table is-stack">
            <thead><tr><th>الموضوع</th><th>التصنيف</th><th>الحالة</th><th>آخر تحديث</th><th class="tz-th-acts">الإجراءات</th></tr></thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>
      </section>
      <p class="tz-xs tz-muted mt-3"><i class="bi bi-clock" aria-hidden="true"></i> نرد على الطلبات عادةً خلال 4 ساعات عمل (الأحد – الخميس، 9ص – 5م).</p>
"""

def new():
    cats = "".join(f'<label class="tz-perm" for="c-{k}"><input class="form-check-input" type="radio" name="cat" id="c-{k}"{" checked" if k=="bill" else ""}><span><b><i class="bi {ic}" aria-hidden="true"></i> {n}</b><small>{d}</small></span></label>' for k, ic, n, d in CATS)
    return meta("طلب دعم جديد", [["طلبات الدعم", "support.html"], ["طلب جديد", "support-new.html"]]) + hubnav("tickets") + f"""      <div class="tz-page-head">
        <div><h1 class="tz-h1">طلب دعم جديد</h1><p>صف المشكلة بوضوح ليصل ردنا أسرع. سنبلغك بكل رد بالبريد والإشعارات.</p></div>
      </div>
      <div class="row g-4">
        <div class="col-xl-8">
          <form class="tz-panel" action="#" method="post" aria-labelledby="nf-h" enctype="multipart/form-data">
            <div class="tz-panel-head"><h2 class="tz-h2" id="nf-h">تفاصيل الطلب</h2></div>
            <div class="tz-panel-body">
              <fieldset class="mb-4"><legend class="form-label">بماذا يتعلق طلبك؟<span class="tz-req">*</span></legend><div class="tz-perms is-2">{cats}</div></fieldset>
              <div class="row g-3">
                <div class="col-md-6"><label class="form-label" for="n-rel">العنصر المرتبط<span class="tz-opt">اختياري</span></label><select class="form-select" id="n-rel"><option>فاتورة نوفمبر 2026 · CM-2611-0418</option><option>فاتورة أكتوبر 2026 · CM-2610-0377</option><option>لا يرتبط بعنصر محدد</option></select><div class="form-text">تتغير القائمة حسب التصنيف.</div></div>
                <div class="col-md-6"><label class="form-label" for="n-subj">الموضوع<span class="tz-req">*</span></label><input class="form-control" id="n-subj" value="مبلغ العمولة أعلى من مبيعاتي المصرّح بها" maxlength="100" required></div>
                <div class="col-12"><label class="form-label" for="n-desc">وصف المشكلة<span class="tz-req">*</span></label><textarea class="form-control" id="n-desc" rows="5" required placeholder="ماذا حدث؟ ماذا توقعت؟ ومتى بدأت المشكلة؟"></textarea><div class="form-text">اذكر الأرقام المرجعية (رقم الطلب، الفاتورة، المناقصة) إن وُجدت.</div></div>
                <div class="col-12"><span class="form-label d-block">المرفقات<span class="tz-opt">اختياري</span></span>
                  <label class="tz-dropzone d-block" for="n-files" style="padding:1.1rem"><i class="bi bi-paperclip" aria-hidden="true"></i><p><strong>أرفق لقطة شاشة أو ملفًا</strong> · PNG أو JPG أو PDF حتى 10 ميجابايت، 5 ملفات كحد أقصى</p><input class="visually-hidden" type="file" id="n-files" multiple accept=".png,.jpg,.jpeg,.pdf"></label></div>
              </div>
            </div>
            <div class="tz-panel-foot d-flex gap-2"><a class="tz-btn tz-btn-primary" href="#sent"><i class="bi bi-send" aria-hidden="true"></i>أرسل الطلب</a><a class="tz-btn tz-btn-secondary" href="support.html"><i class="bi bi-x-lg" aria-hidden="true"></i>إلغاء</a></div>
          </form>
        </div>
        <aside class="col-xl-4">
          <section class="tz-panel tz-pcard mb-4"><div class="tz-panel-body">
            <h2 class="tz-h3 mb-2"><i class="bi bi-lightbulb" aria-hidden="true"></i> قد تجد الإجابة هنا</h2>
            <p class="tz-small tz-muted mb-2">مقالات مرتبطة بـ «العمولة والفوترة»:</p>
            <ul class="tz-sugg"><li><a href="user-guide.html#commission">كيف تُحتسب عمولة تسعير؟</a></li><li><a href="user-guide.html#commission">دورة الفوترة ومواعيد الدفع</a></li><li><a href="user-guide.html#faq">هل تُحتسب العمولة على الربح؟</a></li></ul>
          </div></section>
          <section class="tz-panel tz-pcard"><div class="tz-panel-body">
            <h2 class="tz-h3 mb-2"><i class="bi bi-clock-history" aria-hidden="true"></i> متى نرد؟</h2>
            <p class="tz-small tz-ink-2 mb-0">خلال 4 ساعات عمل عادةً. طلبات الفوترة والتوثيق لها أولوية لأنها قد توقف حسابك.</p>
          </div></section>
        </aside>
      </div>

<!--DIALOGS-->
<div class="tz-dialog" id="sent" role="dialog" aria-modal="true" aria-labelledby="sent-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="sent-t">أُرسل طلبك</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><p>رقم الطلب <strong dir="ltr">SR-1092</strong>. سنرد عادةً خلال 4 ساعات عمل، وستصلك رسالة بالبريد والإشعارات عند الرد.</p></div>
  <footer><a class="tz-btn tz-btn-primary" href="support.html">عرض طلباتي</a><a class="tz-btn tz-btn-secondary" href="index.html">العودة للرئيسية</a></footer></div></div>
"""

def _m(who, name, time, body, att=""):
    cls = "is-me" if who == "me" else "is-agent"
    av = '<span class="tz-avatar">ر</span>' if who == "me" else f'<span class="tz-avatar is-brass">{name[0]}</span>'
    a = f'<div class="tz-th-att">{att}</div>' if att else ""
    return f'<li class="tz-th-msg {cls}">{av}<div><div class="tz-th-meta"><b>{name}</b><time>{time}</time></div><div class="tz-th-body">{body}{a}</div></div></li>'
def _ev(icon, text): return f'<li class="tz-th-ev"><i class="bi {icon}" aria-hidden="true"></i>{text}</li>'
def _att(n, s, kind="pdf"):
    ic = "bi-file-earmark-pdf" if kind == "pdf" else "bi-file-earmark-image"
    return f'<a class="tz-att" href="#"><i class="bi {ic}" aria-hidden="true"></i><span>{n}<small>{s}</small></span></a>'
ME = "نرمين علي · مؤسسة الرواد"

def _rel_dialogs(tid):
    """Dialogs for related records opened from a ticket, so they show in place."""
    return "".join("\n" + _invoice_dialog(*x) for x in _STMTS if x[1] == "CM-2610-0377") if tid == "SR-1081" else ""

THREADS = {
 "SR-1087": dict(agent="سارة · فريق الدعم", rel=('<a href="profile-submitted.html">طلب التوثيق VR-20871</a>'), created="3 ديسمبر 2026", upd="منذ ساعتين", items=[
    _ev("bi-plus-circle", "فتحت الطلب · 3 ديسمبر 10:12ص"),
    _m("me", ME, "3 ديسمبر 10:12ص", "<p>وصلني إشعار برفض توثيق الحساب بسبب خطاب الآيبان. الخطاب صادر من مصرف الراجحي ومختوم. ما المشكلة تحديدًا؟</p>", _att("IBAN_letter.pdf", "220 كيلوبايت")),
    _ev("bi-person-check", "استلمت سارة من فريق الدعم الطلب · 10:40ص"),
    _m("agent", "سارة · فريق الدعم", "3 ديسمبر 11:05ص", "<p>أهلًا نرمين، شكرًا لتواصلك. راجعت الملف: الخطاب صحيح، لكن الصورة مقصوصة ولا يظهر فيها رقم الآيبان كاملًا ولا الختم.</p><p>أرجو رفع نسخة PDF كاملة من تطبيق البنك، وسأعيد المراجعة فور وصولها.</p>"),
    _ev("bi-hourglass-split", "تغيّرت الحالة إلى «بانتظار ردك» · 11:05ص")]),
 "SR-1081": dict(agent="خالد · فريق الفوترة", rel='<a href="#inv-CM-2610-0377">فاتورة أكتوبر CM-2610-0377</a>', created="1 ديسمبر 2026", upd="أمس", items=[
    _ev("bi-plus-circle", "فتحت الطلب · 1 ديسمبر 2:30م"),
    _m("me", ME, "1 ديسمبر 2:30م", "<p>في فاتورة أكتوبر ظهر بيع «لوحات توزيع فرعية» بقيمة 12,420 ر.س مرتين. صرّحت به مرة واحدة فقط في 14 أكتوبر.</p>", _att("statement_oct.png", "180 كيلوبايت", "img")),
    _ev("bi-person-check", "استلم خالد من فريق الفوترة الطلب · 1 ديسمبر 3:10م"),
    _m("agent", "خالد · فريق الفوترة", "4 ديسمبر 10:20ص", "<p>شكرًا نرمين. تأكدنا من وجود تكرار في سجل التصريحات لهذا البيع، ونراجع الآن أثره على الفاتورة.</p><p>إن ثبت التكرار سنخصم 124.20 ر.س من فاتورة ديسمبر تلقائيًا، ولا تحتاجين لأي إجراء.</p>"),
    _ev("bi-gear", "تغيّرت الحالة إلى «قيد المعالجة» · 4 ديسمبر 10:20ص")]),
 "SR-1074": dict(agent="عمر · الدعم التقني", rel='<a href="product-import.html">استيراد products-nov.xlsx</a>', created="20 نوفمبر 2026", upd="22 نوفمبر", items=[
    _ev("bi-plus-circle", "فتحت الطلب · 20 نوفمبر 9:15ص"),
    _m("me", ME, "20 نوفمبر 9:15ص", "<p>استوردت 58 منتجًا من ملف Excel، لكن الصور لا تظهر في صفحات المنتجات. روابط الصور موجودة في عمود «رابط الصورة».</p>"),
    _m("agent", "عمر · الدعم التقني", "21 نوفمبر 11:40ص", "<p>وجدنا السبب: الروابط تشير إلى Google Drive بصلاحية خاصة، فلا تستطيع المنصة تحميلها.</p><p>أعدنا تحميل الصور من الملف المضغوط الذي أرسلتِه، وهي تظهر الآن في المنتجات الـ 58.</p>"),
    _m("me", ME, "21 نوفمبر 1:05م", "<p>ظهرت الآن، شكرًا جزيلًا.</p>"),
    _ev("bi-check2-circle", "حُلّ الطلب · 22 نوفمبر 9:00ص")]),
 "SR-1069": dict(agent="سارة · فريق الدعم", rel='<a href="tn-064-submitted.html">مناقصة TN-064</a>', created="12 نوفمبر 2026", upd="14 نوفمبر", items=[
    _ev("bi-plus-circle", "فتحت الطلب · 12 نوفمبر 4:20م"),
    _m("me", ME, "12 نوفمبر 4:20م", "<p>نحتاج يومين إضافيين قبل موعد الاستفسارات في مناقصة TN-064 لمراجعة المخططات مع المورد الرئيسي. هل التمديد ممكن؟</p>"),
    _m("agent", "سارة · فريق الدعم", "13 نوفمبر 10:00ص", "<p>راجعنا الطلب مع إدارة المناقصات: لا يمكن تمديد الموعد لمورد واحد حفاظًا على تكافؤ الفرص.</p><p>يمكنكم إرسال الاستفسارات المتاحة الآن، وستُنشر الإجابات لكل المشاركين.</p>"),
    _ev("bi-check2-circle", "حُلّ الطلب · 13 نوفمبر 10:05ص"),
    _ev("bi-lock", "أغلقت الطلب وقيّمته «جيدة» · 14 نوفمبر 9:30ص")]),
}

def thread(tid):
    t = next(x for x in TICKETS if x[0] == tid); _, cat, subj, st, upd, created, n = t
    d = THREADS[tid]; ic, cn = CAT[cat]; k, sl = ST[st]
    items = "\n            ".join(d["items"])
    reply_txt = {"wait": "أرفقت النسخة الكاملة من تطبيق البنك. شكرًا.", "work": ""}
    if st in ("wait", "work"):
        ph = "اكتب ردك لفريق الدعم…" if st == "wait" else "أضف معلومة جديدة إن احتجت. لا يلزمك الرد الآن."
        att = f'<div class="tz-th-att mt-2">{_att("IBAN_letter_full.pdf", "410 كيلوبايت · جاهز للإرسال")}</div>' if st == "wait" else ""
        bottom = f"""            <form class="tz-th-reply" action="#" method="post" aria-label="الرد على الطلب">
              <label class="visually-hidden" for="r-msg">ردك</label>
              <textarea class="form-control" id="r-msg" rows="3" placeholder="{ph}">{reply_txt[st]}</textarea>{att}
              <div class="d-flex flex-wrap gap-2 justify-content-between align-items-center mt-3">
                <label class="tz-btn tz-btn-secondary m-0" for="r-file"><i class="bi bi-paperclip" aria-hidden="true"></i>أرفق ملفًا<input class="visually-hidden" type="file" id="r-file" multiple></label>
                <button class="tz-btn tz-btn-primary" type="submit"><i class="bi bi-send" aria-hidden="true"></i>{"أرسل الرد" if st=="wait" else "أضف الرد"}</button>
              </div>
            </form>"""
    elif st == "done":
        bottom = """            <div class="tz-th-reply tz-th-state">
              <i class="bi bi-check2-circle text-success" aria-hidden="true"></i>
              <div><b>حدّد فريق الدعم الطلب كمحلول</b><p>إن كانت مشكلتك قد حُلّت أغلق الطلب وقيّم الخدمة، وإلا أعد فتحه وأخبرنا بما تبقى.</p></div>
              <div class="d-flex flex-wrap gap-2"><a class="tz-btn tz-btn-primary tz-btn-sm" href="#close-ticket"><i class="bi bi-check2" aria-hidden="true"></i>نعم، أغلق الطلب</a><a class="tz-btn tz-btn-secondary tz-btn-sm" href="#reopen"><i class="bi bi-arrow-counterclockwise" aria-hidden="true"></i>لم تُحل بعد</a></div>
              <p class="tz-xs tz-muted w-100 mb-0">يُغلق تلقائيًا بعد 7 أيام من الحل إن لم تقم بأي إجراء.</p>
            </div>"""
    else:
        bottom = """            <div class="tz-th-reply tz-th-state">
              <i class="bi bi-lock tz-muted" aria-hidden="true"></i>
              <div><b>الطلب مغلق</b><p>قيّمت الخدمة «جيدة» 🙂. إن تكررت المشكلة يمكنك إعادة فتحه خلال 30 يومًا من الإغلاق.</p></div>
              <a class="tz-btn tz-btn-secondary tz-btn-sm" href="#reopen"><i class="bi bi-arrow-counterclockwise" aria-hidden="true"></i>أعد فتح الطلب</a>
            </div>"""
    notice = {"wait": "", "work": '<div class="tz-notice tz-notice-info mb-4"><i class="bi bi-gear" aria-hidden="true"></i><p><strong>نعمل على طلبك.</strong> لا تحتاج لأي إجراء الآن، وسنبلغك فور وجود تحديث.</p></div>',
              "done": "", "closed": ""}[st]
    side_action = {"wait": ("حُلّت مشكلتك؟", "أغلق الطلب ليعرف الفريق أن الأمر انتهى.", '<a class="tz-btn tz-btn-secondary w-100" href="#close-ticket"><i class="bi bi-check2-circle" aria-hidden="true"></i>أغلق الطلب</a>'),
                   "work": ("لم تعد بحاجة للمساعدة؟", "يمكنك إغلاق الطلب في أي وقت.", '<a class="tz-btn tz-btn-secondary w-100" href="#close-ticket"><i class="bi bi-check2-circle" aria-hidden="true"></i>أغلق الطلب</a>'),
                   "done": None, "closed": ("مشكلة جديدة؟", "افتح طلبًا جديدًا ليصل إلى الفريق المختص.", '<a class="tz-btn tz-btn-secondary w-100" href="support-new.html"><i class="bi bi-plus-lg" aria-hidden="true"></i>طلب دعم جديد</a>')}[st]
    side2 = "" if not side_action else f"""          <section class="tz-panel tz-pcard"><div class="tz-panel-body">
            <h2 class="tz-h3 mb-2">{side_action[0]}</h2><p class="tz-small tz-ink-2 mb-3">{side_action[1]}</p>{side_action[2]}
          </div></section>"""
    foot_note = {"wait": "يُغلق الطلب تلقائيًا إن لم ترد خلال 3 أيام، ويمكنك إعادة فتحه لاحقًا.", "work": "نرد عادةً خلال 4 ساعات عمل. طلبات الفوترة تُراجع مع الفريق المالي وقد تستغرق يومي عمل.",
                 "done": "يُغلق الطلب تلقائيًا بعد 7 أيام من الحل.", "closed": "يمكن إعادة فتح الطلب خلال 30 يومًا من إغلاقه."}[st]
    dialogs = f"""<div class="tz-dialog" id="close-ticket" role="dialog" aria-modal="true" aria-labelledby="ct-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="ct-t">إغلاق الطلب {tid}</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><fieldset><legend class="form-label">كيف كانت تجربتك مع الدعم؟</legend>
    <div class="tz-rate">{''.join(f'<label for="rt{i}"><input class="visually-hidden" type="radio" name="rt" id="rt{i}"{" checked" if i==4 else ""}><span>{e}</span><small>{t}</small></label>' for i,(e,t) in enumerate([("😞","سيئة"),("🙁","مقبولة"),("😐","عادية"),("🙂","جيدة"),("😀","ممتازة")],1))}</div></fieldset>
    <label class="form-label mt-3" for="ct-n">ملاحظة<span class="tz-opt">اختياري</span></label><textarea class="form-control" id="ct-n" rows="2"></textarea></div>
  <footer><a class="tz-btn tz-btn-primary" href="support.html">أغلق الطلب</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer></div></div>
<div class="tz-dialog" id="reopen" role="dialog" aria-modal="true" aria-labelledby="ro-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="ro-t">إعادة فتح الطلب {tid}</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><label class="form-label" for="ro-m">ما الذي لم يُحل؟<span class="tz-req">*</span></label><textarea class="form-control" id="ro-m" rows="3" required placeholder="مثال: ما زالت 4 صور لا تظهر"></textarea></div>
  <footer><a class="tz-btn tz-btn-primary" href="support.html">أعد فتح الطلب</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer></div></div>
"""
    return meta(f"{tid} — طلب دعم", [["طلبات الدعم", "support.html"], [tid, tslug(tid)]]) + hubnav("tickets") + f"""      <div class="tz-page-head">
        <div><p class="tz-xs tz-muted mb-1"><span dir="ltr">{tid}</span> · <i class="bi {ic}" aria-hidden="true"></i> {cn}</p><h1 class="tz-h1 d-flex flex-wrap gap-2 align-items-center">{subj} {C(k, sl)}</h1></div>
      </div>
{notice}
      <div class="row g-4">
        <div class="col-xl-8">
          <section class="tz-panel">
            <div class="tz-panel-body">
              <ol class="tz-thread">
            {items}
              </ol>
            </div>
{bottom}
          </section>
        </div>
        <aside class="col-xl-4">
          <section class="tz-panel tz-pcard mb-4">
            <div class="tz-panel-head"><h2 class="tz-h2">تفاصيل الطلب</h2></div>
            <div class="tz-panel-body">
              <dl class="tz-sum">
                <div><dt>الحالة</dt><dd>{C(k, sl)}</dd></div>
                <div><dt>التصنيف</dt><dd>{cn}</dd></div>
                <div><dt>مرتبط بـ</dt><dd>{d["rel"]}</dd></div>
                <div><dt>المسؤول</dt><dd>{d["agent"]}</dd></div>
                <div><dt>أُنشئ</dt><dd>{d["created"]}</dd></div>
                <div><dt>آخر تحديث</dt><dd>{d["upd"]}</dd></div>
              </dl>
              <p class="tz-xs tz-muted mt-3 mb-0"><i class="bi bi-info-circle" aria-hidden="true"></i> {foot_note}</p>
            </div>
          </section>
{side2}
        </aside>
      </div>

<!--DIALOGS-->
{dialogs}{_rel_dialogs(tid)}"""

for name, fn in [("support.html", tickets), ("support-new.html", new)]:
    (OUT / name).write_text(fn(), encoding="utf-8")
for t in TICKETS:
    (OUT / tslug(t[0])).write_text(thread(t[0]), encoding="utf-8")
print("ok")
