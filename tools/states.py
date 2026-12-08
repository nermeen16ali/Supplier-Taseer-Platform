"""Section 8 UI states, injected at build time (sources stay clean).

Demo switching is CSS-only via :target. A dashed "حالات هذه الصفحة" bar lists each page's states:
  · list states (loading / empty / no results / connection error / file errors) replace the page content;
  · #invalid shows the validation example on a form;
  · #as-editor shows the no-permission view of team management;
  · #pay-* switch the payment status;
  · toasts (#saved, #added, ...) appear after a form is submitted.
BACKEND: render the real state instead of the demo bar; the bar is for the prototype only."""
import re

def _skel_rows(n=4):
    row = ('<div class="tz-skel-row"><div class="tz-skel" style="width:40px;height:40px;border-radius:10px"></div>'
           '<div class="flex-grow-1"><div class="tz-skel mb-2" style="width:{w}%"></div><div class="tz-skel" style="width:{v}%;height:10px"></div></div>'
           '<div class="tz-skel d-none d-md-block" style="width:90px;height:28px;border-radius:999px"></div></div>')
    ws = [(62, 38), (48, 30), (70, 44), (55, 26), (40, 34)]
    return "".join(row.format(w=w, v=v) for w, v in ws[:n])

def loading(label):
    return (f'<section class="tz-panel" aria-busy="true" aria-label="{label}"><div class="tz-panel-head"><div class="tz-skel" style="width:180px;height:16px"></div>'
            f'<div class="tz-skel" style="width:120px;height:34px;border-radius:10px"></div></div><div class="tz-panel-body">{_skel_rows()}</div>'
            f'<p class="visually-hidden" role="status">{label}</p></section>')

def empty(icon, title, text, cta="", tone=""):
    st = {"bad": ' style="background:var(--tz-danger-soft);color:var(--tz-danger-fg)"',
          "mute": ' style="background:var(--tz-paper);color:var(--tz-ink-2)"'}.get(tone, "")
    return (f'<section class="tz-panel"><div class="tz-empty"><span class="tz-empty-icon"{st}><i class="bi {icon}" aria-hidden="true"></i></span>'
            f'<h3>{title}</h3><p>{text}</p>{cta}</div></section>')

def btn(text, href, kind="primary", icon=""):
    i = f'<i class="bi {icon}" aria-hidden="true"></i>' if icon else ""
    return f'<a class="tz-btn tz-btn-{kind}" href="{href}">{i}{text}</a>'

def error(what, page):
    return empty("bi-wifi-off", f"تعذّر تحميل {what}", "انقطع الاتصال بالخادم. تحقق من اتصالك بالإنترنت ثم أعد المحاولة. لن تفقد أي بيانات حفظتها.",
                 btn("أعد المحاولة", page, "secondary", "bi-arrow-clockwise"), "bad")

def file_error(title, text):
    return (f'<section class="tz-panel"><div class="tz-panel-body">'
            f'<div class="tz-notice tz-notice-error mb-3" role="alert"><i class="bi bi-exclamation-octagon" aria-hidden="true"></i><p><strong>{title}</strong> {text}</p></div>'
            f'<div class="tz-empty py-3"><span class="tz-empty-icon" style="background:var(--tz-danger-soft);color:var(--tz-danger-fg)"><i class="bi bi-file-earmark-x" aria-hidden="true"></i></span>'
            f'<h3>لم يُرفع الملف</h3><p>صحّح الملف ثم ارفعه من جديد. القالب يضمن ترتيب الأعمدة الصحيح.</p>'
            f'<div class="d-flex gap-2 justify-content-center flex-wrap">{btn("ارفع ملفًا آخر", "product-import.html#upload", "primary", "bi-upload")}'
            f'{btn("نزّل القالب (xlsx)", "#", "secondary", "bi-download")}</div></div></div></section>')

LIST_STATES = {
    "products.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل منتجاتك")),
                      ("empty", "لا توجد منتجات", empty("bi-box-seam", "أضف أول منتج لتبدأ باستقبال الطلبات", "تصلك طلبات التسعير على المنتجات الموجودة في كتالوجك فقط.",
                                                        btn("أضف منتجًا", "product-add.html", "primary", "bi-plus-lg"))),
                      ("no-results", "بحث بلا نتائج", empty("bi-search", "لا توجد منتجات تطابق «محوّل 500»", "جرّب كلمة أخرى أو أزل بعض عوامل التصفية.", btn("امسح البحث", "products.html", "secondary"))),
                      ("error", "تعذّر الاتصال", error("منتجاتك", "products.html"))],
    "product-catalog.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل كتالوج المنصة")),
                             ("no-results", "بحث بلا نتائج", empty("bi-search", "لم نجد «محوّل 500» في كتالوج المنصة", "جرّب اسمًا آخر، أو أضف المنتج بنفسك.",
                                                                  btn("أضفه يدويًا", "product-add.html", "primary", "bi-pencil-square"))),
                             ("error", "تعذّر الاتصال", error("الكتالوج", "product-catalog.html"))],
    "requests.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل الطلبات الواردة")),
                      ("empty", "لا توجد طلبات بعد", empty("bi-inbox", "لم تصلك طلبات تسعير بعد", "تصل الطلبات عندما يطلب العملاء منتجات من كتالوجك. كلما زادت منتجاتك زادت فرصك.",
                                                           btn("أضف منتجات", "product-add.html", "primary", "bi-plus-lg"))),
                      ("no-results", "بحث بلا نتائج", empty("bi-search", "لا توجد طلبات تطابق التصفية", "غيّر الفترة أو الحالة أو أزل عوامل التصفية.", btn("امسح التصفية", "requests.html", "secondary"))),
                      ("error", "تعذّر الاتصال", error("الطلبات", "requests.html"))],
    "quotations.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل طلبات التسعير الخاصة")),
                        ("empty", "لا توجد طلبات", empty("bi-stars", "لا توجد طلبات تسعير خاصة حاليًا", "تصلك هنا الطلبات التي ترسلها إدارة المنصة إليك مباشرة، وسننبهك فور وصول طلب.", tone="mute")),
                        ("error", "تعذّر الاتصال", error("الطلبات الخاصة", "quotations.html"))],
    "tenders.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل المناقصات")),
                     ("empty", "لا توجد مناقصات", empty("bi-briefcase", "لا توجد مناقصات مسندة إليك حاليًا", "تُسند المناقصات من إدارة المنصة حسب نشاطك ومنطقة تغطيتك. أكمل ملف منشأتك لتزيد فرصك.",
                                                         btn("ملف المنشأة", "profile.html", "secondary"), "mute")),
                     ("error", "تعذّر الاتصال", error("المناقصات", "tenders.html"))],
    "conversations.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل المحادثات")),
                           ("empty", "لا توجد محادثات", empty("bi-chat-dots", "لا توجد محادثات بعد", "تبدأ المحادثة عندما يفتحها العميل من طلب تسعير، أو عندما تفتحها أنت من تفاصيل الطلب.",
                                                              btn("الطلبات الواردة", "requests.html", "secondary"), "mute")),
                           ("error", "تعذّر الاتصال", error("المحادثات", "conversations.html"))],
    "notifications.html": [("empty", "لا توجد إشعارات", empty("bi-bell", "لا إشعارات جديدة", "ستظهر هنا الطلبات والفرص الجديدة وتحديثات المحادثات.", tone="mute")),
                           ("error", "تعذّر الاتصال", error("الإشعارات", "notifications.html"))],
    "support.html": [("empty", "لا توجد طلبات دعم", empty("bi-headset", "لم تفتح أي طلب دعم بعد", "إن واجهتك مشكلة، ابحث في دليل الاستخدام أولًا أو افتح طلبًا وسنرد خلال ساعات العمل.",
                                                         btn("طلب دعم جديد", "support-new.html", "primary", "bi-plus-lg"))),
                     ("error", "تعذّر الاتصال", error("طلبات الدعم", "support.html"))],
    "analytics.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل التقارير")),
                       ("empty", "لا توجد بيانات كافية", empty("bi-bar-chart-line", "لا توجد بيانات كافية بعد", "تظهر التحليلات بعد أن تصلك طلبات وتظهر منتجاتك في تقارير التسعير.", tone="mute")),
                       ("error", "تعذّر الاتصال", error("التقارير", "analytics.html"))],
    "index.html": [("loading", "جارٍ التحميل", loading("جارٍ تحميل لوحة التحكم")),
                   ("error", "تعذّر الاتصال", error("لوحة التحكم", "index.html"))],
    "product-import.html": [("file-type", "صيغة غير مدعومة", file_error("صيغة الملف غير مدعومة.", "ارفع ملف Excel بصيغة ‎.xlsx‎ أو ‎.xls‎ فقط، أو CSV.")),
                            ("file-size", "ملف كبير", file_error("الملف أكبر من 10 ميجابايت.", "قسّمه إلى ملفين أو أكثر وارفع كل ملف على حدة.")),
                            ("file-columns", "أعمدة ناقصة", file_error("الملف لا يطابق القالب.", "عمودا «اسم المنتج» و«وحدة القياس» غير موجودين. استخدم قالب تسعير دون تغيير عناوين الأعمدة.")),
                            ("error", "تعذّر الرفع", file_error("انقطع الاتصال أثناء الرفع.", "لم يُحفظ أي منتج. تحقق من اتصالك ثم ارفع الملف مرة أخرى."))],
}

# validation examples: page -> (summary, [(field id, message)])
VALIDATION = {
    "product-add.html": ("أكمل 3 حقول مطلوبة قبل المتابعة.", [("p-name-ar", "أدخل اسم المنتج بالعربية."), ("p-sector", "اختر القطاع."), ("p-cat", "اختر فئة المنتج.")]),
    "support-new.html": ("أكمل حقلين قبل إرسال الطلب.", [("n-subj", "اكتب موضوعًا قصيرًا للطلب."), ("n-desc", "صف المشكلة في 20 حرفًا على الأقل.")]),
    "profile-step-1.html": ("صحّح حقلين قبل الحفظ.", [("c-cr", "رقم السجل التجاري يتكون من 10 أرقام."), ("c-zip", "الرمز البريدي 5 أرقام.")]),
}

# toasts shown when a submitted form lands on page#id
TOASTS = {
    "settings.html": [("saved", "حُفظت التغييرات."), ("invited", "أُرسلت الدعوة. تنتهي بعد 7 أيام."), ("member-saved", "حُفظ دور العضو وصلاحياته.")],
    "products.html": [("added", "أُضيف المنتج إلى كتالوجك وأصبح يستقبل طلبات التسعير.")],
    "support-ticket.html": [("created", "أُرسل طلبك. سنرد خلال ساعات العمل، ويصلك إشعار بالرد.")],
    "support-ticket-1081.html": [("reply-sent", "أُرسل ردك.")],
    "support-ticket-1069.html": [("reply-sent", "أُرسل ردك.")],
    "support-ticket-1074.html": [("reply-sent", "أُرسل ردك.")],
}
FORM_ACTIONS = {  # (page, old form opening fragment, new action)
    "settings.html": [('<form class="tz-rtabs-panel tz-p1" action="#"', "#saved"), ('<form class="tz-rtabs-panel tz-p2" action="#"', "#saved"),
                      ('<form class="tz-form-section" action="#" method="post" aria-labelledby="alerts-h"', "#saved"),
                      ('<form class="tz-dialog-box is-form is-wide" action="#"', "#invited"), ('<form class="tz-dialog-box is-form" action="#" method="post">\n  <header><div><h2 class="tz-h2" id="em-t"', "#member-saved")],
    "product-add-4.html": [('<form class="tz-panel tz-wiz" action="products.html"', "products.html#added")],
    "product-add-etimad-2.html": [('<form class="tz-panel tz-wiz" action="products.html"', "products.html#added")],
    "product-add-local-content-2.html": [('<form class="tz-panel tz-wiz" action="products.html"', "products.html#added")],
    "support-new.html": [('<form class="tz-panel" action="#" method="post" aria-labelledby="nf-h"', "support-ticket.html#created")],
    "support-ticket-1081.html": [('<form class="tz-th-reply" action="#"', "#reply-sent")],
    "support-ticket-1069.html": [('<form class="tz-th-reply" action="#"', "#reply-sent")],
    "support-ticket-1074.html": [('<form class="tz-th-reply" action="#"', "#reply-sent")],
}

def _bar(items, label="حالات هذه الصفحة في النموذج:"):
    links = "".join(f'<a href="{h}">{t}</a>' for t, h in items)
    return f'      <nav class="tz-demo-bar tz-state-bar" aria-label="حالات الواجهة"><strong><i class="bi bi-layers" aria-hidden="true"></i> {label}</strong>{links}</nav>\n'

def _after_head(body):
    """index just after the first .tz-page-head block (or 0)."""
    i = body.find('<div class="tz-page-head')
    if i < 0:
        return 0
    depth = 0
    for m in re.finditer(r"<div\b|</div>", body[i:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return i + m.end() + 1
    return 0

def apply(out_name, body):
    # 1) list / page states
    if out_name in LIST_STATES:
        sts = LIST_STATES[out_name]
        k = _after_head(body)
        blocks = "".join(f'      <div class="tz-state" id="st-{key}">{html}</div>\n' for key, _, html in sts)
        bar = _bar([("الوضع الطبيعي", "#")] + [(lab, f"#st-{key}") for key, lab, _ in sts])
        rest = body[k:]
        d = rest.find("<!--DIALOGS-->")
        main, tail = (rest, "") if d < 0 else (rest[:d], rest[d:])
        body = body[:k] + bar + blocks + '      <div class="tz-state-host">\n' + main.rstrip() + "\n      </div>\n" + tail
    # 2) validation example
    if out_name in VALIDATION:
        summary, fields = VALIDATION[out_name]
        k = _after_head(body)
        body = (body[:k] + _bar([("الوضع الطبيعي", "#"), ("حقول مطلوبة ناقصة", "#invalid")]) +
                f'      <span id="invalid" class="tz-anchor"></span><div class="tz-notice tz-notice-error tz-vd-sum mb-3" role="alert"><i class="bi bi-exclamation-octagon" aria-hidden="true"></i><p><strong>{summary}</strong> الحقول المطلوب تصحيحها مميزة بالأحمر.</p></div>\n'
                + body[k:])
        for fid, msg in fields:
            m = re.search(rf'<(input|select|textarea)\b[^>]*\bid="{fid}"[^>]*>', body)
            if not m:
                continue
            tag = m.group(0).replace('class="', 'class="tz-vd ', 1).replace(">", f' aria-describedby="{fid}-err">', 1) if 'aria-describedby' not in m.group(0) else m.group(0).replace('class="', 'class="tz-vd ', 1)
            end = m.end()
            if m.group(1) in ("select", "textarea"):
                end = body.index(f"</{m.group(1)}>", end) + len(m.group(1)) + 3
            seg = body[m.start():end].replace(m.group(0), tag, 1)
            body = body[:m.start()] + seg + f'<div class="tz-error-text tz-vd-msg" id="{fid}-err"><i class="bi bi-exclamation-circle" aria-hidden="true"></i> {msg}</div>' + body[end:]
    # 3) form actions → success toasts
    body = actions(out_name, body)
    if out_name in TOASTS:
        t = "".join(f'<div class="tz-toast-t" id="{tid}" role="status"><i class="bi bi-check-circle-fill" aria-hidden="true"></i><span>{msg}</span>'
                    f'<a class="tz-toast-x" href="#_" aria-label="إغلاق">×</a></div>' for tid, msg in TOASTS[out_name])
        d = body.find("<!--DIALOGS-->")
        body = (body + "\n" + t) if d < 0 else body[:d] + t + "\n" + body[d:]
    # 4) no-permission view of team management
    if out_name == "settings.html":
        body = body.replace('<div class="tz-rtabs-panel tz-p4">',
            '<div class="tz-rtabs-panel tz-p4">\n          <span id="as-editor" class="tz-anchor"></span>'
            '<nav class="tz-demo-bar tz-state-bar mx-3 mt-3 mb-0" aria-label="حالات الواجهة"><strong><i class="bi bi-layers" aria-hidden="true"></i> حالات هذا القسم في النموذج:</strong><a href="#">كمالك الحساب</a><a href="#as-editor">كعضو بدور «محرر»</a></nav>'
            '<div class="tz-notice tz-notice-info tz-perm-note mx-3 mt-3" role="status"><i class="bi bi-shield-lock" aria-hidden="true"></i><p><strong>إدارة الفريق متاحة للمالك والمدير فقط.</strong> يمكنك رؤية الأعضاء، ولدعوة عضو أو تعديل صلاحية اطلب ذلك من نرمين علي (مالك الحساب).</p></div>', 1)
    # 5) payment status (request details) and payment outcome (commission payment)
    if out_name == "request-details.html":
        chips = ('<span class="tz-paychips"><span class="tz-chip tz-chip-mute is-default">لم يبدأ</span><span class="tz-chip tz-chip-wait is-pay-wait">بانتظار التأكيد</span>'
                 '<span class="tz-chip tz-chip-ok is-pay-paid">مدفوع</span><span class="tz-chip tz-chip-bad is-pay-failed">فشل</span><span class="tz-chip tz-chip-mute is-pay-cancelled">ملغى</span></span>')
        body = body.replace('<dd><span class="tz-chip tz-chip-mute">لم يبدأ</span></dd>', f"<dd>{chips}</dd>", 1)
        k = _after_head(body)
        anchors = "".join(f'<span id="pay-{x}" class="tz-anchor"></span>' for x in ("wait", "paid", "failed", "cancelled"))
        body = body[:k] + _bar([("لم يبدأ", "#"), ("بانتظار التأكيد", "#pay-wait"), ("مدفوع", "#pay-paid"), ("فشل", "#pay-failed"), ("ملغى", "#pay-cancelled")], "حالة الدفع في النموذج:") + "      " + anchors + "\n" + body[k:]
    if out_name == "commission-pay.html":
        k = _after_head(body)
        body = (body[:k] + _bar([("الوضع الطبيعي", "#"), ("بانتظار التأكيد", "#pay-pending"), ("فشل الدفع", "#pay-failed")]) +
                '      <span id="pay-pending" class="tz-anchor"></span><span id="pay-failed" class="tz-anchor"></span>\n'
                '      <div class="tz-notice tz-notice-warn tz-pay-note is-pending mb-3" role="status"><i class="bi bi-hourglass-split" aria-hidden="true"></i><p><strong>بانتظار تأكيد الدفع.</strong> أرسلنا العملية إلى مزوّد الدفع، وقد يستغرق التأكيد بضع دقائق. لا تدفع مرة أخرى؛ سنحدّث الحالة ونرسل لك الإيصال تلقائيًا.</p></div>\n'
                '      <div class="tz-notice tz-notice-error tz-pay-note is-failed mb-3" role="alert"><i class="bi bi-x-octagon" aria-hidden="true"></i><p><strong>تعذّر إتمام الدفع، ولم يُخصم أي مبلغ.</strong> رفض مزوّد الدفع العملية. تحقق من بيانات الدفع أو اختر طريقة أخرى ثم أعد المحاولة.</p></div>\n'
                + body[k:])
    return body


def actions(out_name, html):
    """Point submitted forms at the page#toast that confirms them (works for the body and the dialogs)."""
    for frag, act in FORM_ACTIONS.get(out_name, []):
        if frag in html:
            html = html.replace(frag, re.sub(r'action="[^"]*"', f'action="{act}"', frag, count=1), 1)
    return html
