"""Generates the static commission pages into src/pages/ (run before build.py)."""
import json
from pathlib import Path
import sys as _sys; _sys.path.insert(0, str(Path(__file__).parent)); from stats import ledger
OUT = Path(__file__).resolve().parent.parent / "src" / "pages"
RATE = 0.01
C = lambda k, t: f'<span class="tz-chip tz-chip-{k}">{t}</span>'
m = lambda x: f"{x:,.2f}"
def meta(title, crumbs): return "<!--META " + json.dumps({"title": title, "nav": "commission", "crumbs": crumbs}, ensure_ascii=False) + "-->\n"

# monthly statements: (period, invoice, sales, due, status, paid_on)
STMTS = [("نوفمبر 2026", "CM-2611-0418", 482500, "10 ديسمبر 2026", "due", ""),
         ("أكتوبر 2026", "CM-2610-0377", 356200, "10 نوفمبر 2026", "paid", "8 نوفمبر 2026"),
         ("سبتمبر 2026", "CM-2609-0341", 298750, "10 أكتوبر 2026", "paid", "4 أكتوبر 2026"),
         ("أغسطس 2026", "CM-2608-0302", 410000, "10 سبتمبر 2026", "paid", "12 سبتمبر 2026"),
         ("يوليو 2026", "CM-2607-0266", 274300, "10 أغسطس 2026", "paid", "9 أغسطس 2026")]
DUE = STMTS[0][2] * RATE
CUR_SALES = 92690
PAID_YEAR = 38410.50

def stmt_row(p, inv, sales, due, st, paid):
    chip = {"due": C("wait", "مستحقة"), "paid": C("ok", "مدفوعة")}[st]
    late = ' · متأخرة يومين' if p == "أغسطس 2026" else ""
    acts = (f'<a class="tz-act is-primary" href="commission-pay.html" aria-label="ادفع فاتورة {p}"><i class="bi bi-credit-card" aria-hidden="true"></i></a>' if st == "due" else "") + \
           f'<a class="tz-act" href="#inv-{inv}" aria-label="عرض فاتورة {p}"><i class="bi bi-eye" aria-hidden="true"></i></a>' \
           f'<a class="tz-act" href="#" aria-label="تنزيل فاتورة {p} PDF"><i class="bi bi-download" aria-hidden="true"></i></a>'
    return f"""                <tr data-f="{ {"due": "1", "paid": "2"}[st] }">
                  <td class="is-main text-nowrap"><b class="d-block fw-semibold">{p}</b><span class="tz-row-sub" dir="ltr">{inv}</span></td>
                  <td data-label="المبيعات المصرّح بها" class="is-num">{m(sales)}</td>
                  <td data-label="العمولة (1٪)" class="is-num fw-semibold">{m(sales*RATE)}</td>
                  <td data-label="الاستحقاق" class="tz-small text-nowrap">{due}</td>
                  <td data-label="الحالة">{chip}<span class="d-block tz-xs tz-muted mt-1">{("دُفعت " + paid) if paid else "بعد 5 أيام"}{late}</span></td>
                  <td class="tz-acts-cell"><span class="tz-acts">{acts}</span></td>
                </tr>"""

DECLARED = [("5 ديسمبر 2026", "محادثة #24031", "مفتاح إنارة مزدوج 16 أمبير", 60, "علبة", 210.00),
            ("3 ديسمبر 2026", "طلب SQ-1013", "تجهيزات كهربائية — الجبيل", 1, "طلب", 79990.00),
            ("2 ديسمبر 2026", "محادثة #23990", "كشاف LED صناعي 150 واط", 30, "قطعة", 310.00)]

def invoice_dialog(p, inv, sales, due, st, paid):
    """Invoice details dialog, reused wherever an invoice is referenced."""
    return f"""<div class="tz-dialog" id="inv-{inv}" role="dialog" aria-modal="true" aria-labelledby="inv-{inv}-t"><div class="tz-dialog-box">
  <header><div><h2 class="tz-h2" id="inv-{inv}-t">فاتورة عمولة {p}</h2><p class="tz-xs tz-muted mb-0" dir="ltr" style="text-align:right">{inv}</p></div><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><dl class="tz-dl"><dt>المبيعات المصرّح بها</dt><dd class="tz-num">{m(sales)} ر.س</dd><dt>نسبة العمولة</dt><dd>1٪</dd><dt>قيمة العمولة</dt><dd class="tz-num fw-semibold">{m(sales*RATE)} ر.س</dd><dt>تاريخ الاستحقاق</dt><dd>{due}</dd><dt>الحالة</dt><dd>{"مدفوعة " + paid if paid else "غير مدفوعة"}</dd></dl></div>
  <footer>{'<a class="tz-btn tz-btn-primary" href="commission-pay.html">ادفع الآن</a>' if st=="due" else ""}<a class="tz-btn tz-btn-secondary" href="#"><i class="bi bi-download" aria-hidden="true"></i>تنزيل PDF</a></footer></div></div>"""

def overview():
    rows = "\n".join(stmt_row(*s) for s in STMTS)
    decl = "\n".join(f"""                <tr><td class="is-main"><b class="d-block fw-medium">{p}</b><span class="tz-row-sub">{src} · {d}</span></td><td data-label="الكمية" class="is-num">{q:,} {u}</td><td data-label="قيمة البيع" class="is-num">{m(q*pr)}</td><td data-label="العمولة" class="is-num">{m(q*pr*RATE)}</td></tr>""" for d, src, p, q, u, pr in DECLARED)
    dlgs = "\n".join(invoice_dialog(*s_) for s_ in STMTS)
    return meta("عمولة تسعير", [["عمولة تسعير", "commission.html"]]) + f"""      <div class="tz-page-head">
        <div><h1 class="tz-h1">عمولة منصة تسعير</h1><p>عمولة تسعير 1٪ من قيمة مبيعاتك التي تتم عبر المنصة. صرّح بمبيعاتك خلال الشهر، وتصلك فاتورة في أول الشهر التالي تُدفع قبل يوم 10.</p></div>
        <a class="tz-btn tz-btn-secondary" href="commission-declare.html"><i class="bi bi-plus-lg" aria-hidden="true"></i>صرّح بمبيعات</a>
      </div>
      <section class="tz-due-banner mb-4">
        <span class="tz-due-ic" aria-hidden="true"><i class="bi bi-receipt-cutoff"></i></span>
        <div class="tz-due-txt"><small>فاتورة عمولة نوفمبر 2026 مستحقة</small><b class="tz-num">{m(DUE)} <span>ر.س</span></b><p>آخر موعد للدفع <strong>10 ديسمبر 2026</strong> (بعد 5 أيام). تأخر الدفع يوقف استلام طلبات التسعير الخاصة والمناقصات مؤقتًا.</p></div>
        <div class="tz-due-cta"><a class="tz-btn tz-btn-primary" href="commission-pay.html"><i class="bi bi-credit-card" aria-hidden="true"></i>ادفع الآن</a><a class="tz-link-btn" href="#inv-CM-2611-0418">تفاصيل الفاتورة</a></div>
      </section>
{ledger([
        ("bi-hourglass-split", "مستحق الآن", m(DUE), "ر.س · آخر موعد 10 ديسمبر"),
        ("bi-calendar-range", "عمولة ديسمبر حتى الآن", m(CUR_SALES*RATE), "ر.س · تُفوتر 1 يناير"),
        ("bi-check2-circle", "المدفوع في 2026", m(PAID_YEAR), "ر.س"),
        ("bi-percent", "نسبة العمولة", "1%", "من قيمة المبيعات · ثابتة"),
    ], "ملخص العمولة")}
      <section class="tz-panel tz-ftabs mb-4">
        <div class="tz-panel-head"><h2 class="tz-h2">الفواتير الشهرية</h2><button class="tz-btn tz-btn-secondary tz-btn-sm" type="button"><i class="bi bi-file-earmark-spreadsheet" aria-hidden="true"></i>كشف حساب</button></div>
        <input class="tz-f" type="radio" name="f" id="f0" checked>
        <input class="tz-f" type="radio" name="f" id="f1">
        <input class="tz-f" type="radio" name="f" id="f2">
        <div class="tz-ftabs-nav" role="tablist" aria-label="حالة الفاتورة">
          <label for="f0">الكل <span class="tz-count">5</span></label>
          <label for="f1">مستحقة <span class="tz-count">1</span></label>
          <label for="f2">مدفوعة <span class="tz-count">4</span></label>
        </div>
        <div class="tz-table-wrap tz-fbody">
          <table class="tz-table is-stack tz-stmt">
            <thead><tr><th>الفترة</th><th class="is-num">المبيعات المصرّح بها (ر.س)</th><th class="is-num">العمولة (ر.س)</th><th>الاستحقاق</th><th>الحالة</th><th class="tz-th-acts">الإجراءات</th></tr></thead>
            <tbody>
{rows}
            </tbody>
          </table>
        </div>
      </section>
      <div class="row g-4">
        <div class="col-xl-8">
          <section class="tz-panel">
            <div class="tz-panel-head"><div><h2 class="tz-h2">مبيعات ديسمبر 2026</h2><p>الفترة الحالية · تُجمع في فاتورة 1 يناير 2027</p></div><a class="tz-btn tz-btn-primary tz-btn-sm" href="commission-declare.html"><i class="bi bi-plus-lg" aria-hidden="true"></i>صرّح بمبيعات</a></div>
            <div class="tz-notice tz-notice-warn m-3 mb-0"><i class="bi bi-bell" aria-hidden="true"></i><p><strong>صفقتان مؤكدتان بانتظار التصريح</strong> من محادثاتك التي وصلت إلى مرحلة «تأكيد الاتفاق». <a href="commission-declare.html">راجعهما الآن</a></p></div>
            <div class="tz-table-wrap">
              <table class="tz-table is-stack">
                <thead><tr><th>المنتج والمصدر</th><th class="is-num">الكمية</th><th class="is-num">قيمة البيع (ر.س)</th><th class="is-num">العمولة (ر.س)</th></tr></thead>
                <tbody>
{decl}
                </tbody>
                <tfoot><tr><td>الإجمالي حتى الآن</td><td></td><td class="is-num">{m(CUR_SALES)}</td><td class="is-num">{m(CUR_SALES*RATE)}</td></tr></tfoot>
              </table>
            </div>
          </section>
        </div>
        <aside class="col-xl-4">
          <section class="tz-panel tz-pcard mb-4"><div class="tz-panel-body">
            <h2 class="tz-h3 mb-3"><i class="bi bi-calculator" aria-hidden="true"></i> كيف تُحتسب العمولة؟</h2>
            <div class="tz-formula"><span>قيمة البيع</span><i>×</i><span>1٪</span><i>=</i><span>العمولة</span></div>
            <p class="tz-small tz-ink-2 mt-3 mb-2">مثال: بيع 1,200 متر كابل بسعر 38.50 ر.س = 46,200.00 ر.س، والعمولة 462.00 ر.س.</p>
            <p class="tz-xs tz-muted mb-0">تُحتسب على قيمة البيع المتفق عليها مع العميل، لا على الربح.</p>
          </div></section>
          <section class="tz-panel tz-pcard mb-4"><div class="tz-panel-body">
            <h2 class="tz-h3 mb-3"><i class="bi bi-calendar-check" aria-hidden="true"></i> دورة الفوترة</h2>
            <ol class="tz-timeline mb-0"><li class="is-key is-past">طوال الشهر: صرّح بكل بيع<time>أو أكّد الصفقات المقترحة</time></li><li class="is-now">يوم 1: تصدر الفاتورة<time>بالبريد والإشعارات</time></li><li>قبل يوم 10: ادفع<time>مدى، بطاقة، Apple Pay، أو تحويل بنكي</time></li></ol>
          </div></section>
          <section class="tz-panel tz-pcard"><div class="tz-panel-body">
            <h2 class="tz-h3 mb-2"><i class="bi bi-credit-card-2-front" aria-hidden="true"></i> الدفع التلقائي</h2>
            <p class="tz-small tz-ink-2 mb-3">احفظ بطاقة لتُخصم الفاتورة تلقائيًا يوم 5 من كل شهر، ولا تقلق بشأن المواعيد.</p>
            <div class="form-check form-switch tz-switch-row"><input class="form-check-input" type="checkbox" role="switch" id="autopay"><label class="form-check-label" for="autopay">فعّل الدفع التلقائي</label></div>
          </div></section>
        </aside>
      </div>

<!--DIALOGS-->
{dlgs}
"""

SUGGESTED = [("محادثة #24081", "3 ديسمبر 2026", "كابل نحاس 4×16 مم XLPE", 1200, "متر", 38.50, True),
             ("محادثة #24052", "4 ديسمبر 2026", "لوحة توزيع رئيسية 24 خط", 6, "قطعة", 2450.00, True)]
MANUAL = [("قاطع تفاضلي 40 أمبير", 40, 145.00)]

def declare():
    sug = "\n".join(f"""              <label class="tz-deal" for="d{i}">
                <input class="form-check-input" type="checkbox" id="d{i}"{" checked" if ck else ""}>
                <div class="tz-deal-main"><b>{p}</b><small><i class="bi bi-chat-left-text" aria-hidden="true"></i> {src} · اتفاق مؤكد {d}</small></div>
                <div class="tz-deal-q"><small>الكمية</small><input class="form-control form-control-sm tz-ltr" value="{q}" dir="ltr" inputmode="numeric" aria-label="الكمية المباعة فعلًا من {p}"><span>{u}</span></div>
                <div class="tz-deal-p"><small>سعر الوحدة</small><b class="tz-num">{m(pr)}</b></div>
                <div class="tz-deal-t"><small>القيمة</small><b class="tz-num">{m(q*pr)}</b></div>
              </label>""" for i, (src, d, p, q, u, pr, ck) in enumerate(SUGGESTED, 1))
    s_tot = sum(q*pr for *_, q, u, pr, ck in [(a, b, c, q, u, pr, ck) for a, b, c, q, u, pr, ck in SUGGESTED])
    man = "\n".join(f"""                <tr>
                  <td><select class="form-select form-select-sm" aria-label="المنتج"><option>{p}</option><option>كابل 3×2.5 مم</option><option>كشاف LED صناعي 150 واط</option></select></td>
                  <td><input class="form-control form-control-sm tz-ltr" value="{q}" dir="ltr" inputmode="numeric" aria-label="عدد الوحدات"></td>
                  <td><div class="input-group input-group-sm tz-suffix"><input class="form-control tz-ltr" value="{pr:.2f}" dir="ltr" inputmode="decimal" aria-label="سعر البيع للوحدة"><span class="input-group-text">ر.س</span></div></td>
                  <td class="is-num fw-semibold">{m(q*pr)}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><button class="tz-act is-danger" type="button" aria-label="حذف السطر"><i class="bi bi-trash3" aria-hidden="true"></i></button></span></td>
                </tr>""" for p, q, pr in MANUAL)
    m_tot = sum(q*pr for _, q, pr in MANUAL)
    total = s_tot + m_tot
    return meta("التصريح بالمبيعات — عمولة تسعير", [["عمولة تسعير", "commission.html"], ["التصريح بالمبيعات", "commission-declare.html"]]) + f"""      <div class="tz-page-head">
        <div><h1 class="tz-h1">التصريح بالمبيعات</h1><p>أكّد الصفقات التي تمت عبر المنصة خلال ديسمبر 2026، أو أضف بيعًا يدويًا. تُضاف العمولة إلى فاتورة 1 يناير 2027.</p></div>
      </div>
      <div class="row g-4">
        <div class="col-xl-8">
          <section class="tz-panel mb-4">
            <div class="tz-panel-head"><div><h2 class="tz-h2">صفقات مؤكدة بانتظار التصريح <span class="tz-count">2</span></h2><p>اقترحناها من محادثاتك التي وصلت إلى مرحلة «تأكيد الاتفاق والتعهد». عدّل الكمية إن بعت أقل أو أكثر مما اتُّفق عليه.</p></div></div>
            <div class="tz-panel-body d-grid gap-2">
{sug}
              <button class="tz-link-btn mt-1" type="button"><i class="bi bi-x-circle" aria-hidden="true"></i>صفقة لم تتم؟ أبلغنا</button>
            </div>
          </section>
          <section class="tz-panel">
            <div class="tz-panel-head"><div><h2 class="tz-h2">بيع يدوي</h2><p>لبيع تم عبر المنصة ولم يظهر في الصفقات المقترحة.</p></div></div>
            <div class="tz-table-wrap">
              <table class="tz-table tz-manual">
                <thead><tr><th>المنتج</th><th style="width:110px">عدد الوحدات</th><th style="width:170px">سعر البيع للوحدة</th><th class="is-num">قيمة البيع (ر.س)</th><th class="tz-th-acts">الإجراءات</th></tr></thead>
                <tbody>
{man}
                </tbody>
              </table>
            </div>
            <div class="tz-panel-body pt-2"><button class="tz-btn tz-btn-secondary tz-btn-sm" type="button"><i class="bi bi-plus-lg" aria-hidden="true"></i>أضف سطرًا</button></div>
          </section>
        </div>
        <aside class="col-xl-4">
          <section class="tz-panel tz-sum-sticky">
            <div class="tz-panel-head"><h2 class="tz-h2">ملخص التصريح</h2></div>
            <div class="tz-panel-body">
              <dl class="tz-sum">
                <div><dt>صفقات مؤكدة (2)</dt><dd class="tz-num">{m(s_tot)}</dd></div>
                <div><dt>بيع يدوي (1)</dt><dd class="tz-num">{m(m_tot)}</dd></div>
                <div class="is-sub"><dt>إجمالي قيمة المبيعات</dt><dd class="tz-num">{m(total)}</dd></div>
                <div><dt>نسبة العمولة</dt><dd>1٪</dd></div>
                <div class="is-total"><dt>عمولة هذا التصريح</dt><dd class="tz-num">{m(total*RATE)} <span>ر.س</span></dd></div>
              </dl>
              <p class="tz-xs tz-muted mt-3">تُضاف إلى فاتورة ديسمبر، وإجماليها بعد هذا التصريح: <strong class="tz-num">{m((CUR_SALES+total)*RATE)} ر.س</strong>. لا تدفع الآن.</p>
              <div class="form-check mb-3"><input class="form-check-input" type="checkbox" id="decl-ok" required><label class="form-check-label tz-small" for="decl-ok">أقرّ بأن هذه المبيعات صحيحة وكاملة. قد تطابقها المنصة مع سجلات المحادثات.</label></div>
              <a class="tz-btn tz-btn-primary w-100" href="#decl-confirm"><i class="bi bi-send" aria-hidden="true"></i>أرسل التصريح</a>
              <a class="tz-btn tz-btn-secondary w-100 mt-2" href="commission.html"><i class="bi bi-x-lg" aria-hidden="true"></i>إلغاء</a>
            </div>
          </section>
        </aside>
      </div>

<!--DIALOGS-->
<div class="tz-dialog" id="decl-confirm" role="dialog" aria-modal="true" aria-labelledby="dc-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="dc-t">إرسال تصريح بـ {m(total)} ر.س؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">ستُضاف عمولة <strong class="tz-num">{m(total*RATE)} ر.س</strong> إلى فاتورة ديسمبر التي تصدر في 1 يناير 2027. يمكنك تعديل التصريح حتى نهاية الشهر.</div>
  <footer><a class="tz-btn tz-btn-primary" href="commission.html">أرسل التصريح</a><a class="tz-btn tz-btn-secondary" href="#">عد للتعديل</a></footer></div></div>
"""

def pay():
    methods = [("pm1", "bi-credit-card", "مدى", "بطاقة الصراف السعودية", True), ("pm2", "bi-credit-card-2-front", "بطاقة ائتمانية", "Visa أو Mastercard", False),
               ("pm3", "bi-apple", "Apple Pay", "من جهاز Apple الخاص بك", False), ("pm4", "bi-bank", "تحويل بنكي", "يُعتمد خلال يوم عمل بعد وصول الحوالة", False)]
    mh = "".join(f'<label class="tz-perm" for="{i}"><input class="form-check-input" type="radio" name="pm" id="{i}"{" checked" if c else ""}><span><b><i class="bi {ic}" aria-hidden="true"></i> {t}</b><small>{d}</small></span></label>' for i, ic, t, d, c in methods)
    return meta("دفع فاتورة العمولة", [["عمولة تسعير", "commission.html"], ["الدفع", "commission-pay.html"]]) + f"""      <div class="tz-page-head">
        <div><h1 class="tz-h1">دفع فاتورة العمولة</h1><p>فاتورة نوفمبر 2026 · <span dir="ltr">CM-2611-0418</span> · آخر موعد 10 ديسمبر 2026</p></div>
        <a class="tz-btn tz-btn-secondary" href="commission.html"><i class="bi bi-arrow-right" aria-hidden="true"></i>رجوع</a>
      </div>
      <div class="row g-4">
        <div class="col-xl-7">
          <form class="tz-panel" action="#" method="post" aria-labelledby="pm-h">
            <div class="tz-panel-head"><h2 class="tz-h2" id="pm-h">طريقة الدفع</h2></div>
            <div class="tz-panel-body">
              <fieldset><legend class="visually-hidden">اختر طريقة الدفع</legend><div class="tz-perms is-2">{mh}</div></fieldset>
              <div class="tz-saved-card mt-3"><i class="bi bi-credit-card" aria-hidden="true"></i><div><b>مدى المحفوظة · <span dir="ltr">•••• 4417</span></b><small>تنتهي 09/28</small></div><a class="tz-link-btn" href="#">تغيير</a></div>
              <div class="form-check mt-3"><input class="form-check-input" type="checkbox" id="pay-auto"><label class="form-check-label" for="pay-auto">استخدم هذه البطاقة للدفع التلقائي للفواتير القادمة</label></div>
              <div class="tz-notice tz-notice-neutral mt-4 mb-0"><i class="bi bi-shield-lock" aria-hidden="true"></i><p>ستُكمل الدفع في بوابة الدفع الآمنة. لا تحتفظ منصة تسعير ببيانات بطاقتك.</p></div>
            </div>
          </form>
        </div>
        <aside class="col-xl-5">
          <section class="tz-panel tz-sum-sticky">
            <div class="tz-panel-head"><h2 class="tz-h2">ملخص الفاتورة</h2><a class="tz-act" href="#" aria-label="تنزيل الفاتورة PDF"><i class="bi bi-download" aria-hidden="true"></i></a></div>
            <div class="tz-panel-body">
              <dl class="tz-sum">
                <div><dt>المبيعات المصرّح بها (نوفمبر)</dt><dd class="tz-num">{m(482500)}</dd></div>
                <div><dt>عدد الصفقات</dt><dd>14</dd></div>
                <div><dt>نسبة العمولة</dt><dd>1٪</dd></div>
                <div class="is-total"><dt>المبلغ المطلوب</dt><dd class="tz-num">{m(DUE)} <span>ر.س</span></dd></div>
              </dl>
              <a class="tz-btn tz-btn-primary w-100 mt-4" href="commission-paid.html"><i class="bi bi-lock" aria-hidden="true"></i>ادفع {m(DUE)} ر.س</a>
              <p class="tz-xs tz-muted text-center mt-2 mb-0">ستصلك فاتورة ضريبية وإيصال بالبريد فور الدفع.</p>
            </div>
          </section>
        </aside>
      </div>
"""

def paid():
    return meta("تم الدفع — عمولة تسعير", [["عمولة تسعير", "commission.html"], ["تم الدفع", "commission-paid.html"]]) + f"""      <section class="tz-panel tz-paid">
        <span class="tz-paid-ic" aria-hidden="true"><i class="bi bi-check-lg"></i></span>
        <h1 class="tz-h1">تم دفع {m(DUE)} ر.س</h1>
        <p>شكرًا. دُفعت فاتورة عمولة نوفمبر 2026 بنجاح، وأُرسل الإيصال إلى <span dir="ltr">sales@alrowad.sa</span>.</p>
        <dl class="tz-sum tz-paid-dl">
          <div><dt>رقم العملية</dt><dd dir="ltr">TXN-88214093</dd></div>
          <div><dt>الفاتورة</dt><dd dir="ltr">CM-2611-0418</dd></div>
          <div><dt>طريقة الدفع</dt><dd>مدى · <span dir="ltr">•••• 4417</span></dd></div>
          <div><dt>التاريخ</dt><dd>5 ديسمبر 2026 · 4:41م</dd></div>
        </dl>
        <div class="d-flex flex-wrap gap-2 justify-content-center mt-4">
          <a class="tz-btn tz-btn-secondary" href="#"><i class="bi bi-download" aria-hidden="true"></i>تنزيل الإيصال</a>
          <a class="tz-btn tz-btn-primary" href="commission.html"><i class="bi bi-arrow-right" aria-hidden="true"></i>العودة إلى عمولة تسعير</a>
        </div>
      </section>
"""

if __name__ == "__main__":
  for name, fn in [("commission.html", overview), ("commission-declare.html", declare), ("commission-pay.html", pay), ("commission-paid.html", paid)]:
    (OUT / name).write_text(fn(), encoding="utf-8")
  print("ok")
