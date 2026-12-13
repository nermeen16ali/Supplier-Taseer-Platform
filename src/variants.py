# Variant definitions for templated pages. Read by build.py.
# Every opportunity and conversation is rendered in each of its states so the
# prototype can be clicked through end-to-end without JavaScript.


def chip(kind, text):
    return f'<span class="tz-chip tz-chip-{kind}">{text}</span>'


VARIANTS = []

# =====================================================================
# Opportunities (special quotations + tenders)
# =====================================================================
TYPES = {
    "quotations": {
        "SECTION": "طلبات تسعير خاصة",
        "SINGULAR": "الطلب",
        "BOQ_LABEL": "طلب تسعير خاص",
        "TITLE": "طلبات تسعير خاصة",
        "INTRO": "طلبات تسعير خاصة تنشئها إدارة المنصة وترسلها إلى مورد واحد أو أكثر.",
    },
    "tenders": {
        "SECTION": "المناقصات",
        "SINGULAR": "المناقصة",
        "BOQ_LABEL": "مناقصة",
        "TITLE": "المناقصات",
        "INTRO": "مناقصات مسندة إليك من إدارة المنصة. انتبه لموعد القرار، فبعده لا يمكن قبول المناقصة.",
    },
}

OPPS = [
    # nav, id, title, client, city, list status, decide-by, closes, assigned, summary
    (
        "quotations",
        "SQ-1042",
        "تجهيزات كهربائية — مستودع السلي",
        "جهة لوجستية",
        "الرياض — السلي",
        "pricing",
        "1 ديسمبر",
        "2 ديسمبر",
        "24 نوفمبر",
        "تجهيز مستودع تخزين جاف بمساحة 8,000 م² بالكابلات ولوحات التوزيع والإنارة الصناعية ومستلزمات التمديد. التوريد دفعة واحدة إلى الموقع.",
    ),
    (
        "quotations",
        "SQ-1051",
        "إنارة خارجية لمواقف مستشفى",
        "جهة صحية",
        "الدمام",
        "awaiting",
        "1 ديسمبر 5:00م",
        "4 ديسمبر",
        "اليوم",
        "توريد كشافات LED وأعمدة إنارة ولوحات تحكم لمواقف السيارات الخارجية في مستشفى. التوريد على دفعة واحدة مع ضمان لا يقل عن سنتين.",
    ),
    (
        "quotations",
        "SQ-1049",
        "أنابيب ومحابس لمحطة ضخ",
        "جهة خدمية",
        "القصيم",
        "awaiting",
        "3 ديسمبر",
        "6 ديسمبر",
        "28 نوفمبر",
        "توريد أنابيب ضغط عالٍ ومحابس وقطع توصيل لمحطة ضخ مياه، مع شهادات مطابقة للمواصفات القياسية.",
    ),
    (
        "quotations",
        "SQ-1055",
        "مستلزمات كهربائية لمبنى إداري",
        "جهة إدارية",
        "جدة",
        "awaiting",
        "3 ديسمبر",
        "9 ديسمبر",
        "30 نوفمبر",
        "توريد مستلزمات كهربائية لمبنى إداري من خمسة أدوار: كابلات، لوحات توزيع، إنارة داخلية، ومفاتيح ومقابس.",
    ),
    (
        "quotations",
        "SQ-1020",
        "كابلات جهد منخفض لمدرسة",
        "جهة تعليمية",
        "جدة",
        "submitted",
        "12 نوفمبر",
        "20 نوفمبر",
        "10 نوفمبر",
        "توريد كابلات جهد منخفض ومستلزمات تمديد لمبنى مدرسي من ثلاثة أدوار.",
    ),
    (
        "quotations",
        "SQ-1013",
        "مولدات احتياطية 500 ك.ف.أ",
        "جهة صناعية",
        "الجبيل",
        "rejected",
        "8 نوفمبر",
        "15 نوفمبر",
        "6 نوفمبر",
        "توريد وتركيب مولدات احتياطية مع لوحات تحويل آلي لمنشأة صناعية.",
    ),
    (
        "tenders",
        "TN-077",
        "توريد كابلات لمشروع مجمع الملقا السكني",
        "مطور عقاري",
        "الرياض — حي الملقا",
        "awaiting",
        "غدًا 30 نوفمبر 12:00م",
        "7 ديسمبر",
        "27 نوفمبر",
        "توريد كابلات نحاس جهد منخفض وحوامل كابلات ولوحات توزيع فرعية لمجمع سكني من 120 وحدة شمال الرياض. التوريد على ثلاث دفعات خلال الربع الأول من 2027.",
    ),
    (
        "tenders",
        "TN-071",
        "شبكة تصريف أمطار — حي النرجس",
        "جهة بلدية",
        "الرياض — النرجس",
        "pricing",
        "25 نوفمبر",
        "8 ديسمبر",
        "22 نوفمبر",
        "توريد أنابيب ومناهل وقطع توصيل لشبكة تصريف أمطار بطول 3.2 كم.",
    ),
    (
        "tenders",
        "TN-064",
        "إنارة طرق داخلية — مدينة صناعية",
        "جهة صناعية",
        "ينبع",
        "submitted",
        "10 نوفمبر",
        "18 نوفمبر",
        "8 نوفمبر",
        "توريد أعمدة وكشافات إنارة طرق LED ولوحات تحكم لشبكة الطرق الداخلية.",
    ),
    (
        "tenders",
        "TN-059",
        "مواد عزل لمستودعات تبريد",
        "جهة لوجستية",
        "الدمام",
        "rejected",
        "4 نوفمبر",
        "9 نوفمبر",
        "2 نوفمبر",
        "توريد ألواح عزل حراري ومستلزمات تركيب لمستودعات تبريد.",
    ),
]


def slug(oid, state):
    return f"{oid.lower()}-{state}.html"


STATE_NAMES = [
    ("awaiting", "بانتظار القرار"),
    ("pricing", "مقبولة — قيد التسعير"),
    ("boq", "جدول الكميات (ناقص)"),
    ("boq-ready", "جدول الكميات (مكتمل)"),
    ("submitted", "تم تقديم العرض"),
    ("rejected", "معتذَر عنها"),
]


SQ_STATE_NAMES = [("awaiting", "بانتظار القرار"), ("pricing", "مقبول — قيد التسعير"), ("boq", "جدول التسعير (ناقص)"),
                  ("boq-ready", "جدول التسعير (مكتمل)"), ("submitted", "تم إرسال التسعير"), ("rejected", "مرفوض")]

def demo_bar(oid, current):
    names = SQ_STATE_NAMES if oid.startswith("SQ") else STATE_NAMES
    links = "".join(
        f'<a href="{slug(oid, s)}"{' class="is-on" aria-current="page"' if s == current else ""}>{n}</a>'
        for s, n in names
    )
    return (
        '<nav class="tz-demo-bar" aria-label="حالات النموذج"><strong><i class="bi bi-diagram-3" aria-hidden="true"></i> '
        "حالات هذه الفرصة في النموذج:</strong>" + links + "</nav>"
    )


def steps(current, rejected=False):
    names = ["استلام الفرصة", "قرارك", "تسعير جدول الكميات", "تقديم العرض"]
    out = []
    for i, n in enumerate(names):
        if rejected and i == 1:
            out.append(
                '            <li class="is-current" aria-current="step"><span>اعتذرت</span></li>'
            )
            continue
        if i < current:
            cls = ' class="is-done"'
        elif i == current:
            cls = ' class="is-current" aria-current="step"'
        else:
            cls = ""
        out.append(f"            <li{cls}><span>{n}</span></li>")
    return "\n".join(out)


def tl(items):
    key = ' class="is-key"'
    return "\n".join(
        f"                <li{key if k else ''}>{t}<time>{d}</time></li>"
        for t, d, k in items
    )


STATUS = {
    "awaiting": ("wait", "بانتظار قرارك"),
    "pricing": ("work", "قيد التسعير"),
    "submitted": ("done", "تم تقديم العرض"),
    "rejected": ("bad", "معتذَر عنها"),
}

BOQ_LOCKED = """          <section class="tz-panel">
            <div class="tz-panel-head"><div><h2 class="tz-h2">جدول الكميات</h2><p>12 بندًا</p></div></div>
            <div class="tz-panel-body">
              <div class="tz-lock"><i class="bi bi-lock" aria-hidden="true"></i>يُفتح جدول الكميات التفصيلي بعد قبولك لهذه الفرصة.</div>
            </div>
          </section>"""


def details_page(o, state):
    nav, oid, title, client, city, _, decide, closes, assigned, summary = o
    t = TYPES[nav]
    sing = t["SINGULAR"]
    v = {
        "NAV": nav,
        "SECTION": t["SECTION"],
        "SINGULAR": sing,
        "OPP_ID": oid,
        "OPP_TITLE": title,
        "CLIENT": client,
        "CITY": city,
        "ITEMS": "12",
        "CLOSES": closes,
        "ASSIGNED": assigned,
        "SUMMARY": summary,
        "BOQ": slug(oid, "boq"),
        "REJECTED": slug(oid, "rejected"),
        "OUT": slug(oid, state),
        "STATUS_CHIP": chip(*STATUS[state]),
        "DEMO_BAR": demo_bar(oid, state),
    }
    base_hist = [("أسندت إدارة المنصة الفرصة إليك", assigned, True)]
    if state == "awaiting":
        v.update(
            ACTIONS=f'<a class="tz-btn tz-btn-danger" href="#reject"><i class="bi bi-x-lg" aria-hidden="true"></i>اعتذر</a><a class="tz-btn tz-btn-primary" href="#accept"><i class="bi bi-check2" aria-hidden="true"></i>اقبل {sing}</a>',
            STEPS=steps(1),
            NOTICE=f'<div class="tz-notice tz-notice-warn mb-4"><i class="bi bi-clock-history" aria-hidden="true"></i><p><strong>آخر موعد للقرار: {decide}.</strong> راجع الملخص والمرفقات، ثم اقبل لبدء تسعير جدول الكميات أو اعتذر.</p></div>',
            BOQ_BLOCK=BOQ_LOCKED,
            DECIDE_BY=decide,
            HISTORY=tl(list(reversed(base_hist))),
        )
    elif state == "pricing":
        v.update(
            ACTIONS=f'<a class="tz-btn tz-btn-primary" href="{slug(oid, "boq")}"><i class="bi bi-table" aria-hidden="true"></i>تابع تسعير الجدول</a>',
            STEPS=steps(2),
            NOTICE=f'<div class="tz-notice tz-notice-info mb-4"><i class="bi bi-info-circle" aria-hidden="true"></i><p>قبلت هذه الفرصة. أكمل تسعير 3 بنود متبقية قبل {closes}.</p></div>',
            BOQ_BLOCK=f'''          <section class="tz-panel">
            <div class="tz-panel-head">
              <div><h2 class="tz-h2">جدول الكميات</h2><p>سعّرت 9 من 12 بندًا</p></div>
              <a class="tz-btn tz-btn-primary tz-btn-sm" href="{slug(oid, "boq")}">تابع التسعير</a>
            </div>
            <div class="tz-panel-body">
              <div class="tz-bar-track" style="height:8px"><div class="tz-bar-fill" style="width:75%"></div></div>
              <p class="tz-small tz-muted mt-2 mb-0">حُفظت آخر مسودة اليوم 3:40م.</p>
            </div>
          </section>''',
            DECIDE_BY="تم القبول",
            HISTORY=tl(
                [
                    ("حفظت مسودة التسعير", "اليوم 3:40م", False),
                    ("قبلت الفرصة", "بعد الإسناد", True),
                ]
                + base_hist
            ),
        )
    elif state == "submitted":
        v.update(
            ACTIONS='<button class="tz-btn tz-btn-secondary" type="button"><i class="bi bi-download" aria-hidden="true"></i>تصدير العرض</button>',
            STEPS=steps(4),
            NOTICE='<div class="tz-notice tz-notice-ok mb-4"><i class="bi bi-check2-circle" aria-hidden="true"></i><p><strong>وصل عرضك إلى المنصة.</strong> لا يمكن تعديل الأسعار الآن. ستُبلَّغ هنا عند أي تحديث من إدارة المنصة.</p></div>',
            BOQ_BLOCK="""          <section class="tz-panel">
            <div class="tz-panel-head"><div><h2 class="tz-h2">العرض المقدَّم</h2><p>للاطلاع فقط</p></div></div>
            <div class="tz-panel-body">
              <dl class="tz-dl"><dt>البنود المسعّرة</dt><dd>12 من 12</dd><dt>الإجمالي قبل الضريبة</dt><dd class="tz-num">187,000.00 ر.س</dd><dt>الحالة لدى المنصة</dt><dd>قيد المراجعة</dd></dl>
            </div>
          </section>""",
            DECIDE_BY="تم القبول",
            HISTORY=tl(
                [
                    ("أرسلت العرض", "قبل الإغلاق", True),
                    ("قبلت الفرصة", "بعد الإسناد", True),
                ]
                + base_hist
            ),
        )
    elif state == "rejected":
        v.update(
            ACTIONS="",
            STEPS=steps(1, rejected=True),
            NOTICE='<div class="tz-notice tz-notice-neutral mb-4"><i class="bi bi-x-circle" aria-hidden="true"></i><p><strong>اعتذرت عن هذه الفرصة.</strong> أُبلغت إدارة المنصة بسبب الاعتذار.</p></div>',
            BOQ_BLOCK="""          <section class="tz-panel">
            <div class="tz-panel-head"><h2 class="tz-h2">سبب الاعتذار</h2></div>
            <div class="tz-panel-body"><p class="mb-0">البنود خارج نشاطنا الحالي.</p></div>
          </section>""",
            DECIDE_BY="اعتذرت",
            HISTORY=tl([("اعتذرت عن الفرصة", "قبل موعد القرار", True)] + base_hist),
        )
    return {"template": "_opp-details.html", "out": slug(oid, state), "vars": v}


PRICE = '<span class="tz-price-wrap"><input class="form-control form-control-sm tz-price"{val} inputmode="decimal" aria-label="سعر وحدة البند {n}"{extra}><span class="tz-cur">ر.س</span></span>'
ROWS_MISSING = f"""                <tr class="is-missing"><td class="tz-num">10</td><td>أنبوب تمديدات PVC 25 مم<span class="tz-row-sub">طول 3 م</span></td><td class="is-num">900</td><td>قطعة</td><td>{PRICE.format(val=' placeholder="0.00"', n=10, extra="")}</td><td class="is-num tz-muted">—</td><td><input class="form-control form-control-sm" aria-label="ملاحظات البند 10"></td></tr>
                <tr class="is-missing"><td class="tz-num">11</td><td>علبة تجميع 10×10 سم</td><td class="is-num">320</td><td>قطعة</td><td>{PRICE.format(val=' placeholder="0.00"', n=11, extra="")}</td><td class="is-num tz-muted">—</td><td><input class="form-control form-control-sm" aria-label="ملاحظات البند 11"></td></tr>
                <tr class="is-missing"><td class="tz-num">12</td><td>حامل كابلات مجلفن 300 مم</td><td class="is-num">240</td><td>متر</td><td>{PRICE.format(val=' value="0"', n=12, extra=' aria-invalid="true" aria-describedby="err12" style="border-color:var(--tz-red)"')}<div class="tz-error-text" id="err12">السعر يجب أن يكون أكبر من صفر</div></td><td class="is-num tz-muted">—</td><td><input class="form-control form-control-sm" aria-label="ملاحظات البند 12"></td></tr>"""
ROWS_READY = f"""                <tr><td class="tz-num">10</td><td>أنبوب تمديدات PVC 25 مم<span class="tz-row-sub">طول 3 م</span></td><td class="is-num">900</td><td>قطعة</td><td>{PRICE.format(val=' value="9.50"', n=10, extra="")}</td><td class="is-num">8,550.00</td><td><input class="form-control form-control-sm" aria-label="ملاحظات البند 10"></td></tr>
                <tr><td class="tz-num">11</td><td>علبة تجميع 10×10 سم</td><td class="is-num">320</td><td>قطعة</td><td>{PRICE.format(val=' value="6.75"', n=11, extra="")}</td><td class="is-num">2,160.00</td><td><input class="form-control form-control-sm" aria-label="ملاحظات البند 11"></td></tr>
                <tr><td class="tz-num">12</td><td>حامل كابلات مجلفن 300 مم</td><td class="is-num">240</td><td>متر</td><td>{PRICE.format(val=' value="88.00"', n=12, extra="")}</td><td class="is-num">21,120.00</td><td><input class="form-control form-control-sm" value="توريد خلال 14 يومًا" aria-label="ملاحظات البند 12"></td></tr>"""


def boq_page(o, ready):
    nav, oid, title, _, _, _, _, closes, _, _ = o
    t = TYPES[nav]
    state = "boq-ready" if ready else "boq"
    v = {
        "NAV": nav,
        "SECTION": t["SECTION"],
        "SINGULAR": t["BOQ_LABEL"],
        "OPP_ID": oid,
        "OPP_TITLE": title,
        "DETAILS": slug(oid, "pricing"),
        "CLOSES": closes,
        "OUT": slug(oid, state),
        "SUBMITTED": slug(oid, "submitted"),
        "SAVE_HREF": slug(oid, "pricing"),
        "DEMO_BAR": demo_bar(oid, state),
        "STATUS_CHIP": chip("work", "قيد التسعير"),
    }
    if ready:
        v.update(
            NOTICE='<div class="tz-notice tz-notice-ok mb-4"><i class="bi bi-check2-circle" aria-hidden="true"></i><p><strong>سعّرت جميع البنود.</strong> راجع الأسعار والملاحظات، ثم أرسل العرض إلى المنصة.</p></div>',
            ROWS_10_12=ROWS_READY,
            TOTAL_LABEL="الإجمالي قبل الضريبة (12 من 12 بندًا)",
            TOTAL="187,000.00",
            PCT="100",
            SUBMIT_BTN='<a class="tz-btn" href="#review" style="background:#fff;color:var(--tz-primary)">راجع وأرسل العرض</a>',
        )
    else:
        v.update(
            NOTICE='<div class="tz-notice tz-notice-warn mb-4"><i class="bi bi-exclamation-triangle" aria-hidden="true"></i><p><strong>3 بنود بلا سعر.</strong> لا يمكن إرسال العرض قبل تسعير جميع البنود. البنود الناقصة مظللة أدناه.</p></div>',
            ROWS_10_12=ROWS_MISSING,
            TOTAL_LABEL="الإجمالي الحالي قبل الضريبة (9 من 12 بندًا)",
            TOTAL="155,170.00",
            PCT="75",
            SUBMIT_BTN='<span class="tz-btn is-disabled" aria-disabled="true" style="background:#fff;color:var(--tz-primary)" title="سعّر جميع البنود أولًا">راجع وأرسل العرض</span>',
        )
    return {"template": "_boq.html", "out": slug(oid, state), "vars": v}


# list pages
F_OF = {"awaiting": "1", "pricing": "2", "submitted": "3", "rejected": "4"}


def act(href, label, icon, cls=""):
    c = f"tz-act {cls}".strip()
    return f'<a class="{c}" href="{href}" aria-label="{label}"><i class="bi {icon}" aria-hidden="true"></i></a>'

def list_row(o):
    nav, oid, title, client, city, st, decide, closes, _, _ = o
    kind, text = STATUS[st]
    href = slug(oid, st)
    if st == "awaiting":
        acts = act(href, "راجع وقرّر", "bi-eye", "is-primary")
    elif st == "pricing":
        acts = act(href, "عرض التفاصيل", "bi-eye") + act(slug(oid, "boq"), "تابع التسعير", "bi-pencil-square", "is-primary")
    else:
        acts = act(href, "عرض التفاصيل", "bi-eye")
    due = f"القرار: {decide}" if st == "awaiting" else closes
    unread = ' class="tz-unread"' if st == "awaiting" else ""
    return f'''              <tr{unread} data-f="{F_OF[st]}">
                <td class="is-main"><a class="tz-row-link" href="{href}">{title}<span class="tz-row-sub">{oid}</span></a></td>
                <td data-label="الجهة">{client} · {city.split(" — ")[0]}</td>
                <td data-label="البنود" class="is-num">12</td>
                <td data-label="الحالة">{chip(kind, text)}</td>
                <td data-label="موعد الإغلاق" class="tz-small">{due}</td>
                <td class="tz-acts-cell"><span class="tz-acts">{acts}</span></td>
              </tr>'''

for nav, t in TYPES.items():
    opps = [o for o in OPPS if o[0] == nav]
    counts = {k: sum(1 for o in opps if o[5] == k) for k in F_OF}
    empty = " ".join(F_OF[k] for k, c in counts.items() if c == 0) or "none"
    noun = "فرصة" if len(opps) > 2 else "فرص"
    pager = "".join(
        f'<span class="tz-fnote" data-f="{f}">{n} من {len(opps)}</span>'
        for f, n in [("0", len(opps))] + [(F_OF[k], counts[k]) for k in F_OF]
    )
    VARIANTS.append(
        {
            "template": "_opps-list.html",
            "out": f"{nav}.html",
            "vars": {
                "TITLE": t["TITLE"],
                "NAV": nav,
                "SINGULAR": t["SINGULAR"],
                "INTRO": t["INTRO"],
                "C_ALL": str(len(opps)),
                "C_WAIT": str(counts["awaiting"]),
                "C_PRICING": str(counts["pricing"]),
                "C_SUB": str(counts["submitted"]),
                "C_REJ": str(counts["rejected"]),
                "EMPTY_F": empty,
                "PAGER": f"<span>عرض {pager}</span>",
                "ROWS": "\n".join(list_row(o) for o in opps),
            },
        }
    )

for o in OPPS:
    for st in ("awaiting", "pricing", "submitted", "rejected"):
        VARIANTS.append(details_page(o, st))
    VARIANTS.append(boq_page(o, False))
    VARIANTS.append(boq_page(o, True))

# =====================================================================
# Conversations
# =====================================================================
S1, S2, S3 = "التعارف ومناقشة المنتج", "تأكيد الاتفاق والتعهد", "إتاحة معلومات التواصل"
ICONS = {"is-yes": "✓", "is-req": "…", "is-no": "×", "": ""}


def stage(n, name, state, me, them):
    def ap(who, s):
        cls, txt = s
        return f'<div class="tz-approval {cls}"><span class="tz-ap-icon" aria-hidden="true">{ICONS[cls]}</span><span><b>{who}:</b> {txt}</span></div>'

    cur = ' aria-current="step"' if state == "current" else ""
    label = f"المرحلة {n}" + (" · الحالية" if state == "current" else "")
    return f'''        <div class="tz-track-stage is-{state}"{cur}>
          <div class="tz-track-num">{label}</div>
          <div class="tz-track-name">{name}</div>
          <div class="tz-approvals">{ap("أنت", me)}{ap("العميل", them)}</div>
        </div>'''


def msg(side, text, meta):
    return f'            <div class="tz-msg is-{side}"><div class="tz-msg-bubble">{text}</div><div class="tz-msg-meta">{meta}</div></div>'


def sysm(text, warn=False, icon="bi-info-circle", danger=False):
    cls = " is-danger" if danger else (" is-warn" if warn else "")
    return f'            <div class="tz-sys{cls}"><i class="bi {icon}" aria-hidden="true"></i>{text}</div>'


def dialog(
    id_, title, body, primary_text, primary_href, secondary="تراجع", danger=False
):
    cls = "tz-btn-danger-solid" if danger else "tz-btn-primary"
    return f'''<div class="tz-dialog" id="{id_}" role="dialog" aria-modal="true" aria-labelledby="{id_}-t">
  <div class="tz-dialog-box">
    <header><h2 class="tz-h2" id="{id_}-t">{title}</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
    <div class="tz-dialog-body">{body}</div>
    <footer><a class="tz-btn {cls}" href="{primary_href}">{primary_text}</a><a class="tz-btn tz-btn-secondary" href="#">{secondary}</a></footer>
  </div>
</div>'''


def convo_list(active):
    items = [
        (
            "24081",
            "conversation-24081-s1-incoming.html",
            "ع",
            "is-ghost",
            "ع-7731 · TR-24081",
            "هل يمكن التوريد على دفعتين؟",
            "5:22م",
            "2",
        ),
        (
            "24052",
            "conversation-24052.html",
            "ع",
            "is-ghost",
            "ع-3118 · TR-24052",
            "ما مدة الضمان على الكشافات؟",
            "أمس",
            "1",
        ),
        (
            "24031",
            "conversation-24031.html",
            "ع",
            "is-ghost",
            "ع-6209 · TR-24031",
            "بانتظار اعتماد العميل للتعهد",
            "10:14ص",
            "",
        ),
        (
            "23990",
            "conversation-23990.html",
            "م",
            "is-brass",
            "م***د ا***ي · TR-23990",
            "تمت مشاركة معلومات التواصل",
            "24 نوف",
            "",
        ),
    ]
    out = []
    for key, href, av, avc, name, snip, time, unread in items:
        act = " is-active" if key == active else ""
        cur = ' aria-current="page"' if key == active else ""
        badge = (
            f'<br><span class="tz-unread-dot">{unread}</span>'
            if unread and key != active
            else ""
        )
        out.append(f'''          <a class="tz-convo{act}" href="{href}"{cur}>
            <span class="tz-avatar is-sm {avc}">{av}</span>
            <span><span class="tz-convo-name">{name}</span><span class="tz-convo-snip">{snip}</span></span>
            <span class="tz-convo-time">{time}{badge}</span>
          </a>''')
    return "\n".join(out)


def contact_locked():
    return """          <section>
            <h2>معلومات التواصل</h2>
            <!-- BACKEND: never render contact data before Stage 3 is approved by both parties. -->
            <div class="tz-lock"><i class="bi bi-lock" aria-hidden="true"></i>تُتاح في المرحلة الثالثة بعد موافقة الطرفين.</div>
          </section>"""


def history(items):
    rows = "\n".join(
        f"              <li{' class="is-key"' if k else ''}>{t}<time>{d}</time></li>"
        for t, d, k in items
    )
    return f"""          <section>
            <h2>سجل المراحل والموافقات</h2>
            <ol class="tz-timeline">
{rows}
            </ol>
          </section>"""


# ---------------- TR-24081: the full flow ----------------
F_STATES = [
    ("s1-open", "م1: النقاش"),
    ("s1-sent", "م1: طلبتَ الانتقال"),
    ("s1-incoming", "م1: العميل طلب الانتقال"),
    ("s1-declined", "م1: العميل لم يوافق"),
    ("s2-review", "م2: مراجعة التعهد"),
    ("s2-signed", "م2: بانتظار اعتماد العميل"),
    ("s2-both", "م2: اعتمد الطرفان"),
    ("s2-sent", "م2: طلبتَ الانتقال"),
    ("s3", "م3: معلومات التواصل"),
]


def conv_demo_bar(current):
    links = "".join(
        f'<a href="conversation-24081-{s}.html"{' class="is-on" aria-current="page"' if s == current else ""}>{n}</a>'
        for s, n in F_STATES
    )
    return (
        '<nav class="tz-demo-bar" aria-label="حالات النموذج"><strong><i class="bi bi-diagram-3" aria-hidden="true"></i> '
        "حالات هذه المحادثة في النموذج:</strong>" + links + "</nav>"
    )


M1 = [
    sysm("بدأت المحادثة · المرحلة 1: التعارف ومناقشة المنتج"),
    msg(
        "them",
        "السلام عليكم، نحتاج الكابلات مطابقة لـ IEC 60502-1 مع شهادة مطابقة. هل المنتج محلي؟",
        "العميل · 26 نوفمبر 11:08ص",
    ),
    msg(
        "me",
        "وعليكم السلام. نعم، الكابل من إنتاج مصنع محلي والشهادة متوفرة ونرفقها مع التوريد.",
        "أنت · 11:20ص · قُرئت",
    ),
    msg(
        "them",
        "ممتاز. وبالنسبة للبند الثاني 4×25 مم، هل يمكن توفيره بنفس المواصفات؟",
        "العميل · 28 نوفمبر 9:40ص",
    ),
    msg(
        "me",
        "متوفر بنفس المواصفات، ومدة التوريد 10 أيام من تأكيد الطلب.",
        "أنت · 9:55ص · قُرئت",
    ),
    sysm(
        "أُخفي رقم هاتف من رسالة. مشاركة وسائل التواصل غير متاحة قبل المرحلة الثالثة.",
        False,
        "bi-shield-exclamation",
        True,
    ),
    msg("them", "هل يمكن التوريد على دفعتين خلال ديسمبر؟", "العميل · اليوم 5:20م"),
]
H1 = [("بدأت المرحلة 1", "26 نوفمبر 11:05ص", True)]

REQ_SUMMARY_24081 = """          <section>
            <h2>ملخص الطلب</h2>
            <dl class="tz-dl tz-small"><dt>البنود</dt><dd>5 بنود</dd><dt>المدينة</dt><dd>جدة</dd></dl>
            <a class="tz-link-more mt-2" href="request-details.html">تفاصيل الطلب</a>
          </section>"""

AGREEMENT_24081 = """          <section>
            <h2>ملخص الاتفاق من المرحلة 1</h2>
            <div class="tz-agreement">
              <dl class="tz-dl tz-small mb-0">
                <dt>المنتجات</dt><dd>كابلات نحاس وأنابيب PVC، 5 بنود</dd>
                <dt>الكميات</dt><dd>1,600 م كابلات، 150 أنبوبًا، 60 كوعًا، 12 عبوة لاصق</dd>
                <dt>المواصفات</dt><dd>عزل XLPE مطابق IEC 60502-1، أنابيب Class D</dd>
                <dt>التوريد</dt><dd>دفعتان خلال ديسمبر، موقع المشروع شمال جدة</dd>
              </dl>
            </div>
          </section>"""


def undertaking(me, them):
    return f"""          <section>
            <h2>التعهد</h2>
            <!-- BACKEND: undertaking wording is configured by platform admin; not finalized. -->
            <div class="tz-agreement tz-muted">يُعرض هنا نص التعهد المعتمد من إدارة المنصة. النص النهائي لم يُعتمد بعد.</div>
            <div class="tz-approvals mt-3">
              <div class="tz-approval {me[0]}"><span class="tz-ap-icon" aria-hidden="true">{ICONS[me[0]]}</span><span><b>أنت:</b> {me[1]}</span></div>
              <div class="tz-approval {them[0]}"><span class="tz-ap-icon" aria-hidden="true">{ICONS[them[0]]}</span><span><b>العميل:</b> {them[1]}</span></div>
            </div>
          </section>"""


BASE_24081 = {
    "REQ": "TR-24081",
    "REQ_TITLE": "كابلات نحاس وأنابيب PVC",
    "CUSTOMER": '<span class="tz-masked">العميل ع-7731</span>',
    "AV": "ع",
    "AV_CLASS": "is-ghost",
    "CONVO_LIST": convo_list("24081"),
    "COMPOSER_HINT": "اكتب ردك على العميل…",
    "DIALOGS": "",
    "BAR_ACTIONS": "",
}
DONE1 = stage(
    1, S1, "done", ("is-yes", "وافقت 29 نوفمبر"), ("is-yes", "وافق 29 نوفمبر")
)
LOCK2 = stage(2, S2, "locked", ("", "لم تبدأ"), ("", "لم تبدأ"))
LOCK3 = stage(3, S3, "locked", ("", "لم تبدأ"), ("", "لم تبدأ"))
REQUEST_S2_DIALOG = dialog(
    "request-move",
    "طلب الانتقال إلى مرحلة تأكيد الاتفاق؟",
    "سيُرسَل طلبك إلى العميل. تبدأ المرحلة الثانية عندما يوافق، ويمكنك متابعة النقاش في أثناء ذلك.",
    "أرسل الطلب",
    "conversation-24081-s1-sent.html",
)

states = {}
states["s1-open"] = dict(
    STAGE_LABEL="المرحلة 1",
    TRACK="\n".join(
        [
            stage(1, S1, "current", ("", "لم تطلب الانتقال"), ("", "لم يطلب الانتقال")),
            LOCK2,
            LOCK3,
        ]
    ),
    BAR_CLASS="is-calm",
    BAR_TEXT="<strong>أنتما في مرحلة مناقشة المنتج.</strong> عند الاتفاق على التفاصيل، يمكن لأي منكما طلب الانتقال إلى مرحلة تأكيد الاتفاق.",
    BAR_ACTIONS='<a class="tz-btn tz-btn-primary" href="#request-move">اطلب الانتقال للمرحلة 2</a>',
    MESSAGES="\n".join(M1),
    ASIDE="\n".join([REQ_SUMMARY_24081, contact_locked(), history(H1)]),
    DIALOGS=REQUEST_S2_DIALOG,
)
states["s1-sent"] = dict(
    STAGE_LABEL="المرحلة 1",
    TRACK="\n".join(
        [
            stage(
                1,
                S1,
                "current",
                ("is-req", "طلبت الانتقال اليوم 5:30م"),
                ("", "لم يرد بعد"),
            ),
            LOCK2,
            LOCK3,
        ]
    ),
    BAR_CLASS="is-calm",
    BAR_TEXT="<strong>طلبت الانتقال إلى المرحلة الثانية، وننتظر موافقة العميل.</strong> سنبلغك فور رده.",
    BAR_ACTIONS='<a class="tz-btn tz-btn-secondary" href="conversation-24081-s1-open.html">إلغاء الطلب</a>',
    MESSAGES="\n".join(
        M1
        + [
            sysm(
                "طلبت الانتقال إلى المرحلة 2 · اليوم 5:30م",
                False,
                "bi-arrow-left-right",
            )
        ]
    ),
    ASIDE="\n".join(
        [
            REQ_SUMMARY_24081,
            contact_locked(),
            history([("طلبت الانتقال إلى المرحلة 2", "29 نوفمبر 5:30م", False)] + H1),
        ]
    ),
)
states["s1-incoming"] = dict(
    STAGE_LABEL="المرحلة 1",
    TRACK="\n".join(
        [
            stage(
                1,
                S1,
                "current",
                ("", "لم توافق بعد"),
                ("is-req", "طلب الانتقال إلى المرحلة 2"),
            ),
            LOCK2,
            LOCK3,
        ]
    ),
    BAR_CLASS="",
    BAR_TEXT="<strong>العميل طلب الانتقال إلى مرحلة تأكيد الاتفاق.</strong> لن تبدأ المرحلة الثانية إلا بموافقتك. يمكنك متابعة النقاش أولًا إن كانت هناك تفاصيل لم تُحسم.",
    BAR_ACTIONS='<a class="tz-btn tz-btn-secondary" href="#decline-move">ليس الآن</a><a class="tz-btn tz-btn-primary" href="#approve-move">وافق على الانتقال</a>',
    MESSAGES="\n".join(
        M1
        + [
            sysm(
                "العميل طلب الانتقال إلى المرحلة 2 · اليوم 5:22م",
                False,
                "bi-arrow-left-right",
            )
        ]
    ),
    ASIDE="\n".join(
        [
            REQ_SUMMARY_24081,
            contact_locked(),
            history(
                [("العميل طلب الانتقال إلى المرحلة 2", "29 نوفمبر 5:22م", False)] + H1
            ),
        ]
    ),
    DIALOGS=dialog(
        "approve-move",
        "الانتقال إلى مرحلة تأكيد الاتفاق؟",
        "العميل وافق مسبقًا، فستبدأ المرحلة الثانية فور موافقتك. سيظهر فيها ملخص ما اتُّفق عليه ونص التعهد لاعتماده من الطرفين.",
        "وافق وانتقل",
        "conversation-24081-s2-review.html",
        "تابع النقاش",
    )
    + "\n"
    + dialog(
        "decline-move",
        "البقاء في المرحلة الأولى؟",
        '<p>سيُبلَّغ العميل بأنك لم توافق بعد. يمكن لأي منكما طلب الانتقال مجددًا لاحقًا.</p><label class="form-label" for="dm-note">رسالة للعميل<span class="tz-opt">اختياري</span></label><textarea class="form-control" id="dm-note" rows="2" placeholder="مثال: نحتاج تأكيد مواعيد الدفعات أولًا"></textarea>',
        "أرسل",
        "conversation-24081-s1-open.html",
    ),
)
states["s1-declined"] = dict(
    STAGE_LABEL="المرحلة 1",
    TRACK="\n".join(
        [
            stage(
                1, S1, "current", ("is-req", "طلبت الانتقال"), ("is-no", "لم يوافق بعد")
            ),
            LOCK2,
            LOCK3,
        ]
    ),
    BAR_CLASS="",
    BAR_TEXT="<strong>العميل لم يوافق على الانتقال الآن.</strong> كتب أنه يحتاج تأكيد مواعيد الدفعات أولًا. تابع النقاش، ثم اطلب الانتقال مجددًا.",
    BAR_ACTIONS='<a class="tz-btn tz-btn-primary" href="#request-move">اطلب الانتقال مجددًا</a>',
    MESSAGES="\n".join(
        M1
        + [
            sysm(
                "طلبت الانتقال إلى المرحلة 2 · اليوم 5:30م",
                False,
                "bi-arrow-left-right",
            ),
            sysm("العميل لم يوافق على الانتقال · اليوم 6:02م", True, "bi-x-circle"),
            msg(
                "them",
                "نحتاج تأكيد مواعيد الدفعتين أولًا قبل الانتقال.",
                "العميل · اليوم 6:03م",
            ),
        ]
    ),
    ASIDE="\n".join(
        [
            REQ_SUMMARY_24081,
            contact_locked(),
            history(
                [
                    ("العميل لم يوافق على الانتقال", "29 نوفمبر 6:02م", False),
                    ("طلبت الانتقال إلى المرحلة 2", "29 نوفمبر 5:30م", False),
                ]
                + H1
            ),
        ]
    ),
    DIALOGS=REQUEST_S2_DIALOG,
)

M2 = [
    sysm(
        "بدأت المرحلة 2: تأكيد الاتفاق والتعهد · 29 نوفمبر 5:40م",
        False,
        "bi-arrow-left-right",
    ),
    msg("them", "اطلعت على الملخص، سأراجع التعهد مع الإدارة.", "العميل · 5:48م"),
]
H2 = [
    ("بدأت المرحلة 2 بموافقة الطرفين", "29 نوفمبر 5:40م", True),
    ("وافقت على الانتقال", "29 نوفمبر 5:40م", False),
    ("العميل طلب الانتقال", "29 نوفمبر 5:22م", False),
] + H1

states["s2-review"] = dict(
    STAGE_LABEL="المرحلة 2",
    TRACK="\n".join(
        [
            DONE1,
            stage(2, S2, "current", ("", "لم تعتمد التعهد"), ("", "لم يعتمد التعهد")),
            LOCK3,
        ]
    ),
    BAR_CLASS="",
    BAR_TEXT="<strong>راجع ملخص الاتفاق والتعهد، ثم اعتمده.</strong> بعد اعتماد الطرفين يمكن طلب الانتقال إلى مرحلة إتاحة معلومات التواصل.",
    BAR_ACTIONS='<a class="tz-btn tz-btn-primary" href="#sign">اعتمد التعهد</a>',
    MESSAGES="\n".join(M1 + M2),
    ASIDE="\n".join(
        [
            AGREEMENT_24081,
            undertaking(("", "لم تعتمد بعد"), ("", "لم يعتمد بعد")),
            contact_locked(),
            history(H2),
        ]
    ),
    DIALOGS=dialog(
        "sign",
        "اعتماد التعهد؟",
        '<p>سيُسجَّل اعتمادك مع التاريخ والوقت، ولا يمكن التراجع عنه من هنا.</p><div class="form-check"><input class="form-check-input" type="checkbox" id="agree" checked><label class="form-check-label" for="agree">راجعت ملخص الاتفاق ونص التعهد</label></div>',
        "اعتمد التعهد",
        "conversation-24081-s2-signed.html",
    ),
)
states["s2-signed"] = dict(
    STAGE_LABEL="المرحلة 2",
    TRACK="\n".join(
        [
            DONE1,
            stage(
                2,
                S2,
                "current",
                ("is-yes", "اعتمدت التعهد اليوم 5:55م"),
                ("is-req", "لم يعتمد التعهد بعد"),
            ),
            LOCK3,
        ]
    ),
    BAR_CLASS="is-calm",
    BAR_TEXT="<strong>اعتمدت التعهد، وننتظر اعتماد العميل.</strong> لا يمكن طلب الانتقال إلى المرحلة الثالثة حتى يعتمد الطرفان التعهد.",
    BAR_ACTIONS='<span class="tz-btn tz-btn-primary is-disabled" aria-disabled="true">اطلب الانتقال للمرحلة 3</span>',
    MESSAGES="\n".join(
        M1 + M2 + [sysm("اعتمدت التعهد · اليوم 5:55م", False, "bi-check2-circle")]
    ),
    ASIDE="\n".join(
        [
            AGREEMENT_24081,
            undertaking(
                ("is-yes", "اعتمدت 29 نوفمبر 2026، 5:55م"),
                ("is-req", "بانتظار الاعتماد"),
            ),
            contact_locked(),
            history([("اعتمدت التعهد", "29 نوفمبر 5:55م", False)] + H2),
        ]
    ),
)
H2B = [
    ("اعتمد العميل التعهد", "29 نوفمبر 6:20م", False),
    ("اعتمدت التعهد", "29 نوفمبر 5:55م", False),
] + H2
states["s2-both"] = dict(
    STAGE_LABEL="المرحلة 2",
    TRACK="\n".join(
        [
            DONE1,
            stage(
                2,
                S2,
                "current",
                ("is-yes", "اعتمدت التعهد 5:55م"),
                ("is-yes", "اعتمد التعهد 6:20م"),
            ),
            LOCK3,
        ]
    ),
    BAR_CLASS="is-done",
    BAR_TEXT="<strong>اعتمد الطرفان التعهد.</strong> يمكنك الآن طلب الانتقال إلى مرحلة إتاحة معلومات التواصل.",
    BAR_ACTIONS='<a class="tz-btn tz-btn-primary" href="#request-s3">اطلب الانتقال للمرحلة 3</a>',
    MESSAGES="\n".join(
        M1
        + M2
        + [
            sysm("اعتمدت التعهد · اليوم 5:55م", False, "bi-check2-circle"),
            sysm("اعتمد العميل التعهد · اليوم 6:20م", False, "bi-check2-circle"),
        ]
    ),
    ASIDE="\n".join(
        [
            AGREEMENT_24081,
            undertaking(
                ("is-yes", "اعتمدت 29 نوفمبر 2026، 5:55م"),
                ("is-yes", "اعتمد 29 نوفمبر 2026، 6:20م"),
            ),
            contact_locked(),
            history(H2B),
        ]
    ),
    DIALOGS=dialog(
        "request-s3",
        "طلب إتاحة معلومات التواصل؟",
        "سيُرسَل طلبك إلى العميل. تُتاح معلومات التواصل للطرفين فور موافقته.",
        "أرسل الطلب",
        "conversation-24081-s2-sent.html",
    ),
)
states["s2-sent"] = dict(
    STAGE_LABEL="المرحلة 2",
    TRACK="\n".join(
        [
            DONE1,
            stage(
                2, S2, "done", ("is-yes", "اعتمدت التعهد"), ("is-yes", "اعتمد التعهد")
            ),
            stage(
                3, S3, "locked", ("is-req", "طلبت الانتقال 6:25م"), ("", "لم يرد بعد")
            ),
        ]
    ),
    BAR_CLASS="is-calm",
    BAR_TEXT="<strong>طلبت إتاحة معلومات التواصل، وننتظر موافقة العميل.</strong> تبقى معلومات التواصل محجوبة حتى يوافق.",
    BAR_ACTIONS="",
    MESSAGES="\n".join(
        M1
        + M2
        + [
            sysm("اعتمد الطرفان التعهد · اليوم 6:20م", False, "bi-check2-circle"),
            sysm(
                "طلبت الانتقال إلى المرحلة 3 · اليوم 6:25م",
                False,
                "bi-arrow-left-right",
            ),
        ]
    ),
    ASIDE="\n".join(
        [
            AGREEMENT_24081,
            contact_locked(),
            history([("طلبت الانتقال إلى المرحلة 3", "29 نوفمبر 6:25م", False)] + H2B),
        ]
    ),
)
states["s3"] = dict(
    STAGE_LABEL="المرحلة 3",
    CUSTOMER="خالد الحربي",
    AV="خ",
    AV_CLASS="is-brass",
    TRACK="\n".join(
        [
            DONE1,
            stage(
                2, S2, "done", ("is-yes", "اعتمدت التعهد"), ("is-yes", "اعتمد التعهد")
            ),
            stage(3, S3, "current", ("is-yes", "طلبت 6:25م"), ("is-yes", "وافق 6:40م")),
        ]
    ),
    BAR_CLASS="is-done",
    BAR_TEXT="<strong>اكتملت المراحل الثلاث.</strong> معلومات التواصل التي تسمح بها سياسة المنصة متاحة الآن للطرفين.",
    MESSAGES="\n".join(
        M1
        + M2
        + [
            sysm("اعتمد الطرفان التعهد · اليوم 6:20م", False, "bi-check2-circle"),
            sysm(
                "بدأت المرحلة 3: إتاحة معلومات التواصل · اليوم 6:40م",
                False,
                "bi-unlock",
            ),
            msg(
                "them",
                "شكرًا لكم، سأتصل بكم غدًا لترتيب الدفعة الأولى.",
                "خالد الحربي · 6:45م",
            ),
        ]
    ),
    COMPOSER_HINT="اكتب رسالة…",
    ASIDE="""          <section>
            <h2>معلومات التواصل</h2>
            <div class="tz-contact-row"><i class="bi bi-person" aria-hidden="true"></i><span>خالد الحربي<span class="tz-row-sub">شركة المدار للمقاولات</span></span></div>
            <div class="tz-contact-row"><i class="bi bi-telephone" aria-hidden="true"></i><span dir="ltr">+966 5X XXX XXXX</span></div>
            <div class="tz-contact-row"><i class="bi bi-envelope" aria-hidden="true"></i><span dir="ltr">procurement@example.com</span></div>
            <p class="tz-xs tz-muted mt-2 mb-0">أُتيحت في 29 نوفمبر 2026، 6:40م بعد موافقة الطرفين.</p>
          </section>
"""
    + history(
        [
            ("بدأت المرحلة 3 وأُتيحت معلومات التواصل", "29 نوفمبر 6:40م", True),
            ("وافق العميل على الانتقال", "29 نوفمبر 6:40م", False),
            ("طلبت الانتقال إلى المرحلة 3", "29 نوفمبر 6:25م", False),
        ]
        + H2B
    ),
)

for key, st in states.items():
    v = dict(BASE_24081)
    v.update(st)
    v["DEMO_BAR"] = conv_demo_bar(key)
    v["CHAT_CLASS"] = ""
    out = f"conversation-24081-{key}.html"
    v["OUT"] = out
    VARIANTS.append({"template": "_conversation.html", "out": out, "vars": v})
    if key == "s1-incoming":
        v2 = dict(v)
        v2["OUT"] = "conversations.html"
        v2["CHAT_CLASS"] = "is-list"
        VARIANTS.append(
            {"template": "_conversation.html", "out": "conversations.html", "vars": v2}
        )

# ---------------- other conversations (single state each) ----------------
VARIANTS.append(
    {
        "template": "_conversation.html",
        "out": "conversation-24052.html",
        "vars": {
            "OUT": "conversation-24052.html",
            "REQ": "TR-24052",
            "REQ_TITLE": "إنارة LED للمستودعات",
            "CUSTOMER": '<span class="tz-masked">العميل ع-3118</span>',
            "AV": "ع",
            "AV_CLASS": "is-ghost",
            "STAGE_LABEL": "المرحلة 1",
            "CONVO_LIST": convo_list("24052"),
            "CHAT_CLASS": "",
            "DEMO_BAR": "",
            "TRACK": "\n".join(
                [
                    stage(
                        1,
                        S1,
                        "current",
                        ("", "لم تطلب الانتقال"),
                        ("", "لم يطلب الانتقال"),
                    ),
                    LOCK2,
                    LOCK3,
                ]
            ),
            "BAR_CLASS": "is-calm",
            "BAR_TEXT": "<strong>أنتما في مرحلة مناقشة المنتج.</strong> العميل سأل عن مدة الضمان.",
            "BAR_ACTIONS": '<a class="tz-btn tz-btn-primary" href="#request-move">اطلب الانتقال للمرحلة 2</a>',
            "MESSAGES": "\n".join(
                [
                    sysm("بدأت المحادثة · المرحلة 1: التعارف ومناقشة المنتج"),
                    msg(
                        "them",
                        "نحتاج 85 كشاف LED 150 واط لمستودعين. هل يتوفر لون إضاءة أبيض بارد؟",
                        "العميل · 27 نوفمبر 2:10م",
                    ),
                    msg(
                        "me",
                        "نعم متوفر بدرجة 6500 كلفن، ويمكن التوريد خلال أسبوع.",
                        "أنت · 2:35م · قُرئت",
                    ),
                    msg("them", "ما مدة الضمان على الكشافات؟", "العميل · أمس 8:40م"),
                ]
            ),
            "COMPOSER_HINT": "اكتب ردك على العميل…",
            "ASIDE": "\n".join(
                [
                    """          <section>
            <h2>ملخص الطلب</h2>
            <dl class="tz-dl tz-small"><dt>البنود</dt><dd>3 بنود</dd><dt>المدينة</dt><dd>الدمام</dd></dl>
          </section>""",
                    contact_locked(),
                    history([("بدأت المرحلة 1", "27 نوفمبر 2:00م", True)]),
                ]
            ),
            "DIALOGS": dialog(
                "request-move",
                "طلب الانتقال إلى مرحلة تأكيد الاتفاق؟",
                "سيُرسَل طلبك إلى العميل. هذا مثال لمحادثة ثانية؛ مسار المحادثة الكامل موضّح في طلب TR-24081.",
                "اعرض المسار الكامل",
                "conversation-24081-s1-sent.html",
            ),
        },
    }
)

VARIANTS.append(
    {
        "template": "_conversation.html",
        "out": "conversation-24031.html",
        "vars": {
            "OUT": "conversation-24031.html",
            "REQ": "TR-24031",
            "REQ_TITLE": "مفاتيح ومقابس لفيلا سكنية",
            "CUSTOMER": '<span class="tz-masked">العميل ع-6209</span>',
            "AV": "ع",
            "AV_CLASS": "is-ghost",
            "STAGE_LABEL": "المرحلة 2",
            "CONVO_LIST": convo_list("24031"),
            "CHAT_CLASS": "",
            "DEMO_BAR": "",
            "TRACK": "\n".join(
                [
                    stage(
                        1,
                        S1,
                        "done",
                        ("is-yes", "وافقت 27 نوفمبر"),
                        ("is-yes", "وافق 27 نوفمبر"),
                    ),
                    stage(
                        2,
                        S2,
                        "current",
                        ("is-yes", "اعتمدت التعهد اليوم 10:14ص"),
                        ("is-req", "لم يعتمد التعهد بعد"),
                    ),
                    LOCK3,
                ]
            ),
            "BAR_CLASS": "is-calm",
            "BAR_TEXT": "<strong>اعتمدت التعهد، وننتظر اعتماد العميل.</strong> لا يمكن طلب الانتقال إلى المرحلة الثالثة حتى يعتمد الطرفان التعهد.",
            "BAR_ACTIONS": '<span class="tz-btn tz-btn-primary is-disabled" aria-disabled="true">اطلب الانتقال للمرحلة 3</span>',
            "MESSAGES": "\n".join(
                [
                    sysm(
                        "بدأت المرحلة 2: تأكيد الاتفاق والتعهد · 27 نوفمبر 4:30م",
                        False,
                        "bi-arrow-left-right",
                    ),
                    msg(
                        "them",
                        "اطلعت على الملخص، سأراجع التعهد مع الإدارة وأعتمده غدًا إن شاء الله.",
                        "العميل · 28 نوفمبر 6:10م",
                    ),
                    msg(
                        "me",
                        "تمام، بالتوفيق. أي تعديل على الكميات أبلغني قبل الاعتماد.",
                        "أنت · 6:22م · قُرئت",
                    ),
                    sysm("اعتمدت التعهد · اليوم 10:14ص", False, "bi-check2-circle"),
                ]
            ),
            "COMPOSER_HINT": "اكتب رسالة…",
            "ASIDE": "\n".join(
                [
                    """          <section>
            <h2>ملخص الاتفاق من المرحلة 1</h2>
            <div class="tz-agreement"><dl class="tz-dl tz-small mb-0"><dt>المنتجات</dt><dd>مفاتيح ومقابس، 8 بنود</dd><dt>الكميات</dt><dd>420 قطعة إجمالًا</dd><dt>التوريد</dt><dd>دفعة واحدة خلال 10 أيام</dd></dl></div>
          </section>""",
                    undertaking(
                        ("is-yes", "اعتمدت 29 نوفمبر 2026، 10:14ص"),
                        ("is-req", "بانتظار الاعتماد"),
                    ),
                    contact_locked(),
                    history(
                        [
                            ("اعتمدت التعهد", "29 نوفمبر 10:14ص", False),
                            ("بدأت المرحلة 2 بموافقة الطرفين", "27 نوفمبر 4:30م", True),
                            ("بدأت المرحلة 1", "24 نوفمبر", True),
                        ]
                    ),
                ]
            ),
            "DIALOGS": "",
        },
    }
)

VARIANTS.append(
    {
        "template": "_conversation.html",
        "out": "conversation-23990.html",
        "vars": {
            "OUT": "conversation-23990.html",
            "REQ": "TR-23990",
            "REQ_TITLE": "أسمنت بورتلاندي مقاوم",
            "CUSTOMER": "محمد العتيبي",
            "AV": "م",
            "AV_CLASS": "is-brass",
            "STAGE_LABEL": "المرحلة 3",
            "CONVO_LIST": convo_list("23990"),
            "CHAT_CLASS": "",
            "DEMO_BAR": "",
            "TRACK": "\n".join(
                [
                    stage(
                        1,
                        S1,
                        "done",
                        ("is-yes", "وافقت 20 نوفمبر"),
                        ("is-yes", "وافق 20 نوفمبر"),
                    ),
                    stage(
                        2,
                        S2,
                        "done",
                        ("is-yes", "اعتمدت التعهد 22 نوفمبر"),
                        ("is-yes", "اعتمد التعهد 23 نوفمبر"),
                    ),
                    stage(
                        3,
                        S3,
                        "current",
                        ("is-yes", "وافقت 24 نوفمبر"),
                        ("is-yes", "وافق 24 نوفمبر"),
                    ),
                ]
            ),
            "BAR_CLASS": "is-done",
            "BAR_TEXT": "<strong>اكتملت المراحل الثلاث.</strong> معلومات التواصل التي تسمح بها سياسة المنصة متاحة الآن للطرفين.",
            "BAR_ACTIONS": "",
            "MESSAGES": "\n".join(
                [
                    sysm(
                        "بدأت المرحلة 3: إتاحة معلومات التواصل · 24 نوفمبر 1:15م",
                        False,
                        "bi-unlock",
                    ),
                    msg(
                        "them",
                        "شكرًا لكم، سأتواصل معكم هاتفيًا لترتيب موعد التسليم.",
                        "محمد العتيبي · 24 نوفمبر 1:30م",
                    ),
                    msg("me", "أهلًا بك، بانتظار اتصالك.", "أنت · 1:41م · قُرئت"),
                ]
            ),
            "COMPOSER_HINT": "اكتب رسالة…",
            "ASIDE": """          <section>
            <h2>معلومات التواصل</h2>
            <div class="tz-contact-row"><i class="bi bi-person" aria-hidden="true"></i><span>محمد العتيبي<span class="tz-row-sub">مؤسسة الأفق للمقاولات</span></span></div>
            <div class="tz-contact-row"><i class="bi bi-telephone" aria-hidden="true"></i><span dir="ltr">+966 5X XXX XXXX</span></div>
            <div class="tz-contact-row"><i class="bi bi-envelope" aria-hidden="true"></i><span dir="ltr">contact@example.com</span></div>
            <p class="tz-xs tz-muted mt-2 mb-0">أُتيحت في 24 نوفمبر 2026، 1:15م بعد موافقة الطرفين.</p>
          </section>
"""
            + history(
                [
                    ("بدأت المرحلة 3 وأُتيحت معلومات التواصل", "24 نوفمبر 1:15م", True),
                    ("اعتمد الطرفان التعهد", "23 نوفمبر", False),
                    ("بدأت المرحلة 2", "20 نوفمبر", True),
                ]
            ),
            "DIALOGS": "",
        },
    }
)

# =====================================================================
# Add product: method chooser + source-based flows (Etimad / Local Content)
# =====================================================================
METHODS = [
    ("catalog", "product-catalog.html", "bi-collection", "كتالوج المنصة", "اربط منتجًا موجودًا دون نسخة مكررة."),
    ("excel", "product-import.html", "bi-file-earmark-spreadsheet", "استيراد Excel", "أضف عدة منتجات وراجع الصفوف قبل التأكيد."),
    ("etimad", "product-add-etimad.html", "bi-bank", "منصة اعتماد", "استورد بيانات المنتج برقمه في اعتماد."),
    ("local", "product-add-local-content.html", "bi-award", "المحتوى المحلي", "استورد منتجًا وطنيًا برقمه في المحتوى المحلي."),
    ("manual", "product-add.html", "bi-pencil-square", "إدخال يدوي", "للمنتجات غير الموجودة في أي مصدر."),
]

def chooser(active):
    cards = []
    for key, href, icon, title, desc in METHODS:
        if key == active:
            cards.append(f'<div class="tz-choice is-active" aria-current="page"><i class="bi {icon}" aria-hidden="true"></i><h3>{title}</h3><p>{desc}</p></div>')
        else:
            cards.append(f'<a class="tz-choice" href="{href}"><i class="bi {icon}" aria-hidden="true"></i><h3>{title}</h3><p>{desc}</p></a>')
    return '      <nav class="tz-methods" aria-label="طريقة إضافة المنتج">\n        ' + "\n        ".join(cards) + "\n      </nav>"

# remaining sections reused from the manual form (single source of truth)

def _section(src, title):
    start = src.index(f'          <header><h2 class="tz-h2">{title}</h2>')
    start = src.rindex('        <section class="tz-form-section">', 0, start)
    end = src.index('        </section>', start) + len('        </section>')
    return src[start:end]

def _rest(src):
    parts = [
        _section(src, "صور المنتج").replace("صور المنتج</h2><p>أضف حتى 8 صور", "صور المنتج</h2><p>أُضيفت صورة المصدر تلقائيًا. أضف حتى 8 صور"),
        _section(src, "السعر والمخزون"),
        _section(src, "مناطق التغطية"),
    ]
    a = src.index('          <div class="form-check form-switch">')
    a = src.rindex('        <section class="tz-form-section">', 0, a)
    b = src.index('<div class="tz-panel-foot', a)
    parts.append(src[a:b].rstrip())
    return "\n\n".join(parts)

def src_detail(n, source, p):
    return f'''            <div class="tz-src-detail tz-d{n}">
              <img class="tz-src-img" src="assets/img/products/product-example.jpg" alt="صورة المنتج من {source}" width="800" height="800">
              <div>
                <span class="tz-src-badge"><i class="bi bi-cloud-check" aria-hidden="true"></i>بيانات من {source} · للقراءة فقط</span>
                <dl class="tz-dl">
                  <dt>{p["id_label"]}</dt><dd class="tz-num" dir="ltr" style="text-align:right">{p["id"]}</dd>
                  <dt>اسم المنتج بالعربية</dt><dd>{p["name_ar"]}</dd>
                  <dt>اسم المنتج بالإنجليزية</dt><dd lang="en">{p["name_en"]}</dd>
                  <dt>الوصف بالعربية</dt><dd>{p["desc_ar"]}</dd>
                  <dt>الوصف بالإنجليزية</dt><dd lang="en">{p["desc_en"]}</dd>
                  <dt>وحدة القياس</dt><dd>{p["unit"]}</dd>
                  <dt>العلامة التجارية</dt><dd>{p["brand"]}</dd>
                  <dt>بلد المنشأ</dt><dd>{p["origin"]}</dd>
                  {p.get("extra", "")}
                </dl>
                <p class="tz-readonly-note"><i class="bi bi-info-circle" aria-hidden="true"></i>تُحدَّث هذه البيانات من {source}، ولا يمكن تعديلها هنا. آخر تحديث: 28 نوفمبر 2026.</p>
              </div>
            </div>'''

SOURCES = [
    {"out": "product-add-etimad.html", "key": "etimad", "source": "منصة اعتماد",
     "id_label": "رقم المنتج في منصة اعتماد", "example": "مثال: 100245873", "query": "100245873",
     "hint": "أدخل رقم المنتج كما يظهر في منصة اعتماد، ثم اختر المنتج من النتائج.",
     "sector": "الكهرباء", "category": "كابلات وأسلاك",
     "products": [
        {"id": "100245873-01", "name_ar": "كابل نحاس 4×16 مم² معزول XLPE", "name_en": "Copper cable 4×16 mm² XLPE insulated",
         "desc_ar": "كابل نحاس رباعي الأقطاب، عزل XLPE وغلاف PVC، للتمديدات حتى 1 كيلوفولت.",
         "desc_en": "Four-core copper cable, XLPE insulation, PVC sheath, for installations up to 1 kV.",
         "unit": "متر طولي", "brand": "الفنار", "origin": "السعودية", "meta": "100245873-01 · الفنار · متر طولي",
         "extra": '<dt>المواصفة القياسية</dt><dd dir="ltr" style="text-align:right">IEC 60502-1</dd>'},
        {"id": "100245873-02", "name_ar": "كابل نحاس 4×16 مم² مسلّح SWA", "name_en": "Copper cable 4×16 mm² armoured SWA",
         "desc_ar": "كابل نحاس رباعي الأقطاب مسلّح بأسلاك فولاذية، للدفن المباشر.",
         "desc_en": "Four-core copper cable with steel wire armour, for direct burial.",
         "unit": "متر طولي", "brand": "الفنار", "origin": "السعودية", "meta": "100245873-02 · الفنار · متر طولي",
         "extra": '<dt>المواصفة القياسية</dt><dd dir="ltr" style="text-align:right">IEC 60502-1</dd>'},
        {"id": "100245873-03", "name_ar": "كابل نحاس 4×25 مم² معزول XLPE", "name_en": "Copper cable 4×25 mm² XLPE insulated",
         "desc_ar": "كابل نحاس رباعي الأقطاب مقطع 25 مم²، عزل XLPE وغلاف PVC.", "desc_en": "Four-core copper cable, 25 mm², XLPE insulation, PVC sheath.",
         "unit": "متر طولي", "brand": "الفنار", "origin": "السعودية", "meta": "100245873-03 · الفنار · متر طولي",
         "extra": '<dt>المواصفة القياسية</dt><dd dir="ltr" style="text-align:right">IEC 60502-1</dd>'},
        {"id": "100245873-04", "name_ar": "كابل نحاس 4×16 مم² مقاوم للحريق", "name_en": "Copper cable 4×16 mm² fire resistant",
         "desc_ar": "كابل نحاس رباعي الأقطاب مقاوم للحريق ومنخفض الدخان.", "desc_en": "Four-core fire-resistant, low-smoke copper cable.",
         "unit": "متر طولي", "brand": "الرياض للكابلات", "origin": "السعودية", "meta": "100245873-04 · الرياض للكابلات · متر طولي",
         "extra": '<dt>المواصفة القياسية</dt><dd dir="ltr" style="text-align:right">IEC 60331</dd>'},
        {"id": "100245873-05", "name_ar": "كابل ألمنيوم 4×16 مم² XLPE", "name_en": "Aluminium cable 4×16 mm² XLPE",
         "desc_ar": "كابل ألمنيوم رباعي الأقطاب، عزل XLPE، بديل اقتصادي للتمديدات الطويلة.", "desc_en": "Four-core aluminium cable, XLPE insulation, an economical option for long runs.",
         "unit": "متر طولي", "brand": "الفنار", "origin": "السعودية", "meta": "100245873-05 · الفنار · متر طولي",
         "extra": '<dt>المواصفة القياسية</dt><dd dir="ltr" style="text-align:right">IEC 60502-1</dd>'},
     ]},
    {"out": "product-add-local-content.html", "key": "local", "source": "منصة المحتوى المحلي",
     "id_label": "رقم المنتج في منصة المحتوى المحلي", "example": "مثال: 7700418", "query": "7700418",
     "hint": "أدخل رقم المنتج الوطني كما يظهر في منصة المحتوى المحلي، ثم اختر المنتج من النتائج.",
     "sector": "الكهرباء", "category": "لوحات توزيع",
     "products": [
        {"id": "7700418-A", "name_ar": "لوحة توزيع فرعية 12 خط IP65", "name_en": "Sub-distribution board 12-way IP65",
         "desc_ar": "لوحة توزيع فرعية معدنية 12 خط بدرجة حماية IP65، للاستخدام الداخلي والخارجي.",
         "desc_en": "12-way metal sub-distribution board, IP65 rated, for indoor and outdoor use.",
         "unit": "قطعة", "brand": "مصنع الشرق للوحات", "origin": "السعودية", "meta": "7700418-A · قطعة",
         "extra": '<dt>الشركة المصنعة</dt><dd>مصنع الشرق للوحات الكهربائية</dd><dt>تصنيف المنتج</dt><dd><span class="tz-chip tz-chip-ok">منتج وطني</span></dd>'},
        {"id": "7700418-B", "name_ar": "لوحة توزيع فرعية 24 خط IP65", "name_en": "Sub-distribution board 24-way IP65",
         "desc_ar": "لوحة توزيع فرعية معدنية 24 خط بدرجة حماية IP65.",
         "desc_en": "24-way metal sub-distribution board, IP65 rated.",
         "unit": "قطعة", "brand": "مصنع الشرق للوحات", "origin": "السعودية", "meta": "7700418-B · قطعة",
         "extra": '<dt>الشركة المصنعة</dt><dd>مصنع الشرق للوحات الكهربائية</dd><dt>تصنيف المنتج</dt><dd><span class="tz-chip tz-chip-ok">منتج وطني</span></dd>'},
        {"id": "7700418-C", "name_ar": "لوحة توزيع فرعية 8 خطوط IP40", "name_en": "Sub-distribution board 8-way IP40",
         "desc_ar": "لوحة توزيع فرعية 8 خطوط للاستخدام الداخلي.", "desc_en": "8-way sub-distribution board for indoor use.",
         "unit": "قطعة", "brand": "مصنع الشرق للوحات", "origin": "السعودية", "meta": "7700418-C · قطعة",
         "extra": '<dt>الشركة المصنعة</dt><dd>مصنع الشرق للوحات الكهربائية</dd><dt>تصنيف المنتج</dt><dd><span class="tz-chip tz-chip-ok">منتج وطني</span></dd>'},
        {"id": "7700418-D", "name_ar": "لوحة توزيع رئيسية 36 خط IP65", "name_en": "Main distribution board 36-way IP65",
         "desc_ar": "لوحة توزيع رئيسية ثلاثية الطور 36 خط بدرجة حماية IP65.", "desc_en": "36-way three-phase main distribution board, IP65 rated.",
         "unit": "قطعة", "brand": "مصنع الشرق للوحات", "origin": "السعودية", "meta": "7700418-D · قطعة",
         "extra": '<dt>الشركة المصنعة</dt><dd>مصنع الشرق للوحات الكهربائية</dd><dt>تصنيف المنتج</dt><dd><span class="tz-chip tz-chip-ok">منتج وطني</span></dd>'},
        {"id": "7700418-E", "name_ar": "لوحة توزيع فرعية 12 خط مع قاطع رئيسي", "name_en": "12-way sub-distribution board with main breaker",
         "desc_ar": "لوحة توزيع فرعية 12 خط مزودة بقاطع رئيسي 63 أمبير.", "desc_en": "12-way sub-distribution board with a 63 A main breaker.",
         "unit": "قطعة", "brand": "الخليج للصناعات الكهربائية", "origin": "السعودية", "meta": "7700418-E · قطعة",
         "extra": '<dt>الشركة المصنعة</dt><dd>الخليج للصناعات الكهربائية</dd><dt>تصنيف المنتج</dt><dd><span class="tz-chip tz-chip-ok">منتج وطني</span></dd>'},
     ]},
]

import os as _os
_manual_path = _os.path.join(SRC_DIR, "..", "tools", "_product-add.orig.html")  # full single-page form; the manual flow itself is split into steps by tools/gen_product_add.py
_manual = open(_manual_path, encoding="utf-8").read()
_REST = _rest(_manual).replace('class="form-check form-switch"', 'class="form-check form-switch tz-switch-row"')
# the unit comes from the source and is read-only here
_REST = _REST.replace('<select class="form-select" id="p-unit" name="unit" required>', '<select class="form-select" id="p-unit" name="unit" disabled aria-describedby="p-unit-src">', 1)
_REST = _REST.replace('<option selected>متر طولي</option><option>قطعة</option><option>لفة</option><option>كيس</option><option>طن</option></select>',
                      '<option selected>متر طولي</option><option>قطعة</option><option>لفة</option><option>كيس</option><option>طن</option></select>\n              <div class="form-text" id="p-unit-src"><i class="bi bi-lock" aria-hidden="true"></i> من بيانات المصدر</div>', 1)

def _rest_for(unit):
    if unit == "متر طولي":
        return _REST
    r = _REST.replace('<option selected>متر طولي</option><option>قطعة</option>', '<option>متر طولي</option><option selected>قطعة</option>', 1)
    return r.replace("لكل متر طولي", "لكل " + unit).replace('<span class="input-group-text">متر طولي</span>', f'<span class="input-group-text">{unit}</span>')

for sdef in SOURCES:
    ps = sdef["products"]
    for p in ps:
        p["id_label"] = sdef["id_label"]
    chip = '<span class="tz-chip tz-chip-ok">منتج وطني</span>' if sdef["key"] == "local" else ""
    picks = "\n".join(f'        <input class="tz-pick" type="radio" name="source_product" id="pk{i}" value="{p["id"]}">' for i, p in enumerate(ps, 1))
    pos = ["50% 50%", "30% 60%", "70% 40%", "40% 30%", "60% 70%"]
    results = "\n".join(
        f'            <li><label class="tz-res" for="pk{i}"><span class="tz-radio" aria-hidden="true"></span>'
        f'<img src="assets/img/products/product-example-thumb.jpg" alt="" width="240" height="180" style="object-position:{pos[i-1]}">'
        f'<span><b>{p["name_ar"]}</b><small>{p["meta"]}</small></span>{chip}</label></li>'
        for i, p in enumerate(ps, 1))
    VARIANTS.append({"template": "_product-add-source.html", "out": sdef["out"], "vars": {
        "OUT": sdef["out"], "SOURCE": sdef["source"], "CHOOSER": chooser(sdef["key"]),
        "ID_LABEL": sdef["id_label"], "ID_EXAMPLE": sdef["example"], "QUERY": sdef["query"], "LOOKUP_HINT": sdef["hint"],
        "PICKS": picks, "RESULTS": results, "COUNT": str(len(ps)),
        "SECTOR": sdef["sector"], "CATEGORY": sdef["category"],
        "DETAILS": "\n".join(src_detail(i, sdef["source"], p) for i, p in enumerate(ps, 1)),
        "REST": _REST, "OUT2": sdef["out"].replace(".html", "-2.html"),
    }})
    p1 = ps[0]
    VARIANTS.append({"template": "_product-add-source-2.html", "out": sdef["out"].replace(".html", "-2.html"), "vars": {
        "OUT": sdef["out"], "OUT2": sdef["out"].replace(".html", "-2.html"), "SOURCE": sdef["source"],
        "PID": p1["id"], "PNAME": p1["name_ar"], "PMETA": p1["meta"].split(" · ", 1)[1] if " · " in p1["meta"] else p1["unit"],
        "PDETAIL": src_detail(1, sdef["source"], p1).replace('class="tz-src-detail tz-d1"', 'class="tz-src-detail is-shown"', 1),
        "SECTOR": sdef["sector"], "CATEGORY": sdef["category"], "REST": _rest_for(p1["unit"]),
    }})


# =====================================================================
# Special pricing requests (طلبات تسعير خاصة): list, pricing page, info boxes
# Content follows the client's reference design; styling follows the platform.
# =====================================================================
def _schip(kind, text):
    return f'<span class="tz-chip tz-chip-{kind}">{text}</span>'

SQ_EXTRA = {
    "SQ-1042": dict(region="الرياض - السلي", address="طريق الخرج، المنطقة الصناعية الثانية", delivery="15 ديسمبر 2026", days="14 يومًا متبقيًا",
                    req="توريد + تركيب", req_sub="يشمل الضمان لمدة سنتين", sent="24 نوفمبر 2026", edit_left="18 ساعة", decide=None),
    "SQ-1051": dict(region="الدمام - الفيصلية", address="طريق الملك فهد، مجمع المستشفى", delivery="20 ديسمبر 2026", days="19 يومًا متبقيًا",
                    req="توريد + تركيب", req_sub="ضمان سنتين على الكشافات", sent="1 ديسمبر 2026", edit_left="24 ساعة", decide=("5 ساعات", "urgent")),
    "SQ-1049": dict(region="بريدة - الصفراء", address="محطة الضخ رقم 3", delivery="28 ديسمبر 2026", days="27 يومًا متبقيًا",
                    req="توريد فقط", req_sub="التسليم في موقع المحطة", sent="28 نوفمبر 2026", edit_left="24 ساعة", decide=("30 ساعة", "soon")),
    "SQ-1055": dict(region="جدة - الروضة", address="شارع صاري، مبنى الإدارة", delivery="10 يناير 2027", days="40 يومًا متبقيًا",
                    req="توريد فقط", req_sub="التوريد على دفعتين", sent="30 نوفمبر 2026", edit_left="24 ساعة", decide=("64 ساعة", "ok")),
    "SQ-1020": dict(region="جدة - الصفا", address="مجمع المدارس", delivery="5 ديسمبر 2026", days="", req="توريد فقط", req_sub="", sent="10 نوفمبر 2026", edit_left="—", decide=None),
    "SQ-1013": dict(region="الجبيل - الصناعية", address="المدينة الصناعية الثانية", delivery="1 ديسمبر 2026", days="", req="توريد + تركيب", req_sub="", sent="6 نوفمبر 2026", edit_left="—", decide=None),
}

# BOQ items in the client's sheet format:
# (القطاع, اسم المنتج, وصف المنتج — المنشأ والمواصفة, وحدة القياس, الكمية, سعر الوحدة, ملاحظات المورد)
SQ_ITEMS = [
    ("كهرباء", "كابل نحاس 4×16 مم XLPE", "وطني · عزل XLPE، مطابق IEC 60502-1", "متر", 1200, 40.00, "يشمل التوصيل للموقع"),
    ("كهرباء", "كابل نحاس 4×25 مم XLPE", "وطني · نفس مواصفات البند 1", "متر", 400, 59.00, ""),
    ("كهرباء", "كابل 3×2.5 مم", "وطني · لفة 100 م", "لفة", 30, 190.00, ""),
    ("كهرباء", "لوحة توزيع رئيسية 24 خط", "إيطالي · IP65، ثلاثية الطور", "قطعة", 6, 2850.00, "السعر شامل التركيب"),
    ("كهرباء", "لوحة توزيع فرعية 12 خط", "إيطالي · IP65", "قطعة", 18, 830.00, "السعر شامل التركيب"),
    ("كهرباء", "قاطع تفاضلي 40 أمبير", "صيني · حساسية 30 ملي أمبير", "قطعة", 40, 170.00, ""),
    ("كهرباء", "كشاف LED صناعي 150 واط", "صيني · ضمان سنتان", "قطعة", 85, 360.00, "ضمان سنتان من الوكيل"),
    ("كهرباء", "مفتاح إنارة مزدوج 16 أمبير", "وطني · علبة 20 قطعة", "علبة", 60, 210.00, ""),
    ("كهرباء", "مقبس أرضي 13 أمبير", "وطني · علبة 10 قطع", "علبة", 50, 175.00, ""),
    ("كهرباء", "أنبوب تمديدات PVC 25 مم", "وطني · طول 3 م", "حبة", 900, 10.00, ""),
    ("كهرباء", "علبة تجميع 10×10 سم", "صيني", "حبة", 320, 6.75, ""),
    ("كهرباء", "حامل كابلات مجلفن 300 مم", "وطني · مع ملحقات التثبيت", "متر", 240, 106.00, "متوفر خلال أسبوعين"),
]

def _money(x):
    return f"{x:,.2f}"

BOQ_HEAD = ('<th>#</th><th>القطاع</th><th>اسم المنتج</th><th>وصف المنتج</th><th>وحدة القياس</th><th class="is-num">الكمية</th>')
BOQ_HEAD_PRICED = BOQ_HEAD + '<th class="is-num">سعر الوحدة</th><th class="is-num">الإجمالي (ر.س)</th><th>ملاحظات المورد</th>'
FIN_TABLE_HEAD = '<thead><tr>' + BOQ_HEAD_PRICED.replace('<th class="is-num">سعر الوحدة</th>', '<th>سعر الوحدة<span class="tz-req">*</span></th>') + '</tr></thead>'

def boq_items_table(priced):
    """Read-only BOQ in the client's format. priced=False: items and quantities only (before pricing)."""
    rows = []
    for n, (sec, name, desc, unit, q, up, note) in enumerate(SQ_ITEMS, 1):
        cells = (f'<td class="tz-num">{n}</td><td>{sec}</td><td class="fw-medium">{name}</td><td class="tz-boq-desc">{desc}</td>'
                 f'<td>{unit}</td><td class="is-num">{q:,}</td>')
        if priced:
            cells += (f'<td class="is-num">{_money(up)}</td><td class="is-num fw-medium">{_money(q * up)}</td>'
                      f'<td class="tz-boq-note">{note or "—"}</td>')
        rows.append(f"<tr>{cells}</tr>")
    foot = (f'<tfoot><tr><th colspan="7">الإجمالي قبل الضريبة (ر.س)</th><th class="is-num tz-num">{_money(SQ_TOTAL_ALL)}</th><th></th></tr></tfoot>'
            if priced else "")
    return (f'<div class="tz-table-wrap"><table class="tz-table tz-boq-ro"><thead><tr>{BOQ_HEAD_PRICED if priced else BOQ_HEAD}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody>{foot}</table></div>')

def boq_view_dialog(did, title, sub, priced=True):
    """Read-only BOQ in a dialog: with prices after submitting, without prices before/after a decision."""
    return f"""<div class="tz-dialog" id="{did}" role="dialog" aria-modal="true" aria-labelledby="{did}-t"><div class="tz-dialog-box is-form is-wide tz-boq-view">
  <header><div><h2 class="tz-h2" id="{did}-t">{title}</h2><p class="tz-small tz-ink-2 mb-0">{sub}</p></div><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">{boq_items_table(priced)}</div>
  <footer><a class="tz-btn tz-btn-secondary" href="#"><i class="bi bi-download" aria-hidden="true"></i>تنزيل نسخة</a><a class="tz-btn tz-btn-primary" href="#">إغلاق</a></footer>
</div></div>"""


def _pin(n, label, val, invalid=False):
    v = f' value="{_money(val)}"' if val is not None else ' placeholder="0.00"'
    inv = ' style="border-color:var(--tz-red)" aria-invalid="true"' if invalid else ""
    return (f'<span class="tz-price-wrap"><input class="form-control form-control-sm tz-price"{v} inputmode="decimal" '
            f'aria-label="{label} للبند {n}"{inv}></span>')

def sq_rows(ready):
    """Editable BOQ rows: platform fills the item columns, the supplier fills سعر الوحدة and ملاحظات المورد."""
    out = []
    for n, (sec, name, desc, unit, q, up, note) in enumerate(SQ_ITEMS, 1):
        missing = (not ready) and n > 9
        total = "—" if missing else _money(q * up)
        err = '<div class="tz-error-text">السعر يجب أن يكون أكبر من صفر</div>' if missing and n == 12 else ""
        nv = f' value="{note}"' if note and not missing else ""
        out.append(f"""                <tr{' class="is-missing"' if missing else ''}>
                  <td class="tz-num">{n}</td><td>{sec}</td><td class="fw-medium">{name}</td><td class="tz-boq-desc">{desc}</td>
                  <td>{unit}</td><td class="is-num">{q:,}</td>
                  <td>{_pin(n, "سعر الوحدة", None if missing else up, missing and n == 12)}{err}</td>
                  <td class="is-num{' tz-muted' if missing else ''}">{total}</td>
                  <td><input class="form-control form-control-sm tz-boq-noteinput"{nv} placeholder="اختياري" aria-label="ملاحظات المورد للبند {n}"></td>
                </tr>""")
    return "\n".join(out)

SQ_TOTAL_9 = sum(q * up for _, _, _, _, q, up, _ in SQ_ITEMS[:9])
SQ_TOTAL_ALL = sum(q * up for _, _, _, _, q, up, _ in SQ_ITEMS)

BOQ_EXCEL_ACTIONS = ('<div class="d-flex flex-wrap gap-2">'
    '<a class="tz-btn tz-btn-secondary tz-btn-sm" href="#" download><i class="bi bi-download" aria-hidden="true"></i>تنزيل الجدول (Excel)</a>'
    '<label class="tz-btn tz-btn-secondary tz-btn-sm mb-0" for="boq-upload"><i class="bi bi-upload" aria-hidden="true"></i>رفع الجدول المسعّر'
    '<input class="visually-hidden" type="file" id="boq-upload" accept=".xlsx,.xls"></label></div>')

def sq_info_boxes(oid):
    x = SQ_EXTRA[oid]
    days = f'<small class="is-warn">{x["days"]}</small>' if x["days"] else ""
    sub = f'<small>{x["req_sub"]}</small>' if x["req_sub"] else ""
    return f"""          <div class="tz-info-boxes">
            <div class="tz-info-box"><h3><i class="bi bi-geo-alt-fill" aria-hidden="true"></i>منطقة التوريد</h3><strong>{x["region"]}</strong><small>العنوان: {x["address"]}</small></div>
            <div class="tz-info-box"><h3><i class="bi bi-calendar-event-fill" aria-hidden="true"></i>الموعد المطلوب للتسليم</h3><strong>{x["delivery"]}</strong>{days}</div>
            <div class="tz-info-box"><h3><i class="bi bi-tools" aria-hidden="true"></i>متطلبات التنفيذ</h3><strong>{x["req"]}</strong>{sub}</div>
          </div>"""

def sq_pricing_page(o, ready):
    nav, oid, title, *_ = o
    state = "boq-ready" if ready else "boq"
    v = {"OUT": slug(oid, state), "OPP_ID": oid, "OPP_TITLE": title, "DETAILS": slug(oid, "pricing"),
         "DEMO_BAR": demo_bar(oid, state), "EDIT_LEFT": SQ_EXTRA[oid]["edit_left"],
         "INFO_BOXES": sq_info_boxes(oid), "ROWS": sq_rows(ready), "SUBMITTED": slug(oid, "submitted"),
         "SAVE_HREF": slug(oid, "pricing")}
    if ready:
        v.update(NOTICE='<div class="tz-notice tz-notice-ok mb-4"><i class="bi bi-check2-circle" aria-hidden="true"></i><p><strong>سعّرت جميع البنود.</strong> راجع الأسعار والملاحظات، ثم أرسل التسعير إلى المنصة.</p></div>',
                 TOTAL_LABEL="الإجمالي الكلي (12 من 12 بندًا)", TOTAL=_money(SQ_TOTAL_ALL), PCT="100",
                 SUBMIT_BTN='<a class="tz-btn" href="#review" style="background:#fff;color:var(--tz-primary)"><i class="bi bi-send" aria-hidden="true"></i>إرسال التسعير</a>')
    else:
        v.update(NOTICE='<div class="tz-notice tz-notice-warn mb-4"><i class="bi bi-exclamation-triangle" aria-hidden="true"></i><p><strong>3 بنود بلا سعر.</strong> لا يمكن إرسال التسعير قبل تسعير جميع البنود. البنود الناقصة مظللة في الجدول.</p></div>',
                 TOTAL_LABEL="الإجمالي الحالي (9 من 12 بندًا)", TOTAL=_money(SQ_TOTAL_9), PCT="75",
                 SUBMIT_BTN='<span class="tz-btn is-disabled" aria-disabled="true" style="background:#fff;color:var(--tz-primary)" title="سعّر جميع البنود أولًا"><i class="bi bi-send" aria-hidden="true"></i>إرسال التسعير</span>')
    v["BOQ_EXCEL"] = BOQ_EXCEL_ACTIONS
    v["BOQ_THEAD"] = FIN_TABLE_HEAD
    return {"template": "_sq-pricing.html", "out": slug(oid, state), "vars": v}

def _rq2(kind, oid, chip, meta, title, href, sub, ring, key, infos, dates, actions, stripe, progress=""):
    """Opportunity card. ring=(value, unit, pct, cls, aria) · key=(label, value) ·
    infos=[(icon,label,value),(...)] · dates=[(label,value),(...)]"""
    rv, ru, pct, rcls, raria = ring
    info_html = "".join(f'<div class="tz-rq2-info"><span class="tz-rq2-ic" aria-hidden="true"><i class="bi {ic}"></i></span><div><small>{l}</small><b>{v}</b></div></div>' for ic, l, v in infos)
    date_html = "".join(f'<div class="tz-rq2-info"><span class="tz-rq2-ic is-line" aria-hidden="true"><i class="bi bi-clock"></i></span><div><small>{l}</small><b>{v}</b></div></div>' for l, v in dates)
    return f"""            <article class="tz-rq2 is-{stripe}">
              <header class="tz-rq2-top">
                <span>{kind}<b dir="ltr">{oid}</b></span>
                {chip}
              </header>
              <div class="tz-rq2-body">
                <div class="tz-rq2-head">
                  <div class="tz-rq2-main">
                    <div class="tz-rq2-meta"><span><small>{meta[0]}</small> {meta[1]}</span></div>
                    <h3><a href="{href}">{title}</a></h3>
                    <p class="tz-rq2-sub">{sub}</p>
                    <div class="tz-rq2-key"><small>{key[0]}</small><b>{key[1]}</b></div>
                  </div>
                  <div class="tz-ring is-{rcls}" style="--p:{pct}" role="img" aria-label="{raria}"><b>{rv}</b><small>{ru}</small></div>
                </div>{progress}
                <div class="tz-rq2-row is-first">{info_html}</div>
                <div class="tz-rq2-row">{date_html}</div>
              </div>
              <div class="tz-rq2-actions">{actions}</div>
            </article>"""

def sq_card(o):
    nav, oid, title, client, city, st, decide, closes, assigned, _ = o
    x = SQ_EXTRA[oid]
    infos = [("bi-buildings", "نوع العميل", client), ("bi-geo-alt", "منطقة التوريد", x["region"])]
    if st == "awaiting":
        label, cls = x["decide"]
        hours = int(label.split()[0])
        ring = (hours, "ساعة" if hours > 10 else "ساعات", max(4, round(hours / 72 * 100)), cls, f"متبقٍ {label} لاتخاذ القرار")
        actions = (f'<a class="tz-btn tz-btn-secondary" href="{slug(oid, "awaiting")}"><i class="bi bi-eye" aria-hidden="true"></i>التفاصيل</a>'
                   f'<a class="tz-btn tz-btn-primary" href="#accept-{oid.lower()}"><i class="bi bi-check2" aria-hidden="true"></i>قبول الطلب</a>'
                   f'<a class="tz-btn tz-btn-danger tz-btn-icon" href="#reject-{oid.lower()}" aria-label="رفض الطلب {oid}"><i class="bi bi-x-lg" aria-hidden="true"></i></a>')
        return _rq2("رقم الطلب", oid, _schip("new", "جديد"), ("أُرسل", x["sent"]), title, slug(oid, "awaiting"),
                    f'{x["req"]} · {x["req_sub"]}', ring, ("عدد المنتجات", "12 منتجًا"), infos,
                    [("موعد التسليم", x["delivery"]), ("آخر موعد للقرار", label)], actions, cls)
    ring = (18, "ساعة", 75, "work", "متبقٍ 18 ساعة لتعديل الأسعار")
    actions = (f'<a class="tz-btn tz-btn-secondary" href="{slug(oid, "awaiting")}"><i class="bi bi-eye" aria-hidden="true"></i>التفاصيل</a>'
               f'<a class="tz-btn tz-btn-primary" href="{slug(oid, "boq")}"><i class="bi bi-pencil-square" aria-hidden="true"></i>تابع التسعير</a>')
    progress = '\n                <div class="tz-bar-track" aria-label="اكتمال التسعير 75٪"><div class="tz-bar-fill" style="width:75%"></div></div>'
    return _rq2("رقم الطلب", oid, _schip("work", "قيد التسعير"), ("قبلته", "25 نوفمبر 2026"), title, slug(oid, "boq"),
                f'{x["req"]} · آخر حفظ اليوم 3:40م', ring, ("البنود المسعّرة", "9 من 12"), infos,
                [("موعد التسليم", x["delivery"]), ("متبقٍ للتعديل", x["edit_left"])], actions, "work", progress)

def sq_row(o):
    """Table row for the «طلبات تسعير خاصة» list (new and in-pricing tabs)."""
    nav, oid, title, client, city, st, decide, closes, assigned, _ = o
    x = SQ_EXTRA[oid]
    if st == "awaiting":
        label, cls = x["decide"]
        chip = _schip({"urgent": "bad", "soon": "wait", "ok": "ok"}[cls], label)
        acts = (f'<a class="tz-btn tz-btn-primary tz-btn-sm" href="#accept-{oid.lower()}"><i class="bi bi-check2" aria-hidden="true"></i>قبول</a>'
                f'<a class="tz-act is-danger" href="#reject-{oid.lower()}" aria-label="رفض الطلب {oid}"><i class="bi bi-x-lg" aria-hidden="true"></i></a>'
                f'<a class="tz-act" href="{slug(oid, "awaiting")}" aria-label="تفاصيل الطلب {oid}"><i class="bi bi-eye" aria-hidden="true"></i></a>')
        return f"""                <tr class="is-{cls}">
                  <td class="is-main"><a class="tz-row-link" href="{slug(oid, "awaiting")}">{title}<span class="tz-row-sub"><span dir="ltr">{oid}</span> · أُرسل {x["sent"]}</span></a></td>
                  <td data-label="العميل والمنطقة">{client}<span class="tz-row-sub">{x["region"]}</span></td>
                  <td data-label="نوع الطلب">{x["req"]}<span class="tz-row-sub">{x["req_sub"]}</span></td>
                  <td data-label="المنتجات" class="is-num">12</td>
                  <td data-label="موعد التسليم" class="text-nowrap">{x["delivery"]}</td>
                  <td data-label="آخر موعد للقرار">{chip}</td>
                  <td class="tz-acts-cell"><span class="tz-acts">{acts}</span></td>
                </tr>"""
    return f"""                <tr>
                  <td class="is-main"><a class="tz-row-link" href="{slug(oid, "boq")}">{title}<span class="tz-row-sub"><span dir="ltr">{oid}</span> · قبلته 25 نوفمبر 2026</span></a></td>
                  <td data-label="العميل والمنطقة">{client}<span class="tz-row-sub">{x["region"]}</span></td>
                  <td data-label="التسعير"><span class="tz-row-prog"><span class="tz-bar-track"><span class="tz-bar-fill" style="width:75%"></span></span><small>9 من 12 بندًا</small></span></td>
                  <td data-label="موعد التسليم" class="text-nowrap">{x["delivery"]}</td>
                  <td data-label="متبقٍ للتعديل">{_schip("work", x["edit_left"])}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-btn tz-btn-primary tz-btn-sm" href="{slug(oid, "boq")}"><i class="bi bi-pencil-square" aria-hidden="true"></i>تابع التسعير</a><a class="tz-act" href="{slug(oid, "awaiting")}" aria-label="تفاصيل الطلب {oid}"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""

def sq_dialogs(o):
    oid, title = o[1], o[2]
    k = oid.lower()
    return f"""<div class="tz-dialog" id="accept-{k}" role="dialog" aria-modal="true" aria-labelledby="accept-{k}-t">
  <div class="tz-dialog-box">
    <header><h2 class="tz-h2" id="accept-{k}-t">قبول الطلب {oid}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
    <div class="tz-dialog-body">«{title}». بعد القبول تبدأ تسعير البنود (12 بندًا)، ويمكنك تعديل الأسعار خلال 24 ساعة من القبول.</div>
    <footer><a class="tz-btn tz-btn-primary" href="{slug(oid, 'boq')}">اقبل وابدأ التسعير</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer>
  </div>
</div>
<div class="tz-dialog" id="reject-{k}" role="dialog" aria-modal="true" aria-labelledby="reject-{k}-t">
  <div class="tz-dialog-box">
    <header><h2 class="tz-h2" id="reject-{k}-t">رفض الطلب {oid}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
    <div class="tz-dialog-body">
      <p>لن تتمكن من تسعير هذا الطلب بعد الرفض. يساعد ذكر السبب إدارة المنصة على إرسال طلبات أنسب لك.</p>
      <label class="form-label" for="rr-{k}">سبب الرفض<span class="tz-req">*</span></label>
      <select class="form-select" id="rr-{k}" required><option value="">اختر السبب</option><option>المنتجات خارج نشاطنا</option><option>منطقة التوريد خارج تغطيتنا</option><option>موعد التسليم غير مناسب</option><option>سبب آخر</option></select>
    </div>
    <footer><a class="tz-btn tz-btn-danger-solid" href="{slug(oid, 'rejected')}">أرسل الرفض</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer>
  </div>
</div>"""

def sq_archive_row(o):
    oid, title, st = o[1], o[2], o[5]
    x = SQ_EXTRA[oid]
    kind, text = ("done", "تم إرسال التسعير") if st == "submitted" else ("bad", "مرفوض")
    date = "20 نوفمبر 2026" if st == "submitted" else "8 نوفمبر 2026"
    return f"""                <tr>
                  <td class="is-main"><a class="tz-row-link" href="{slug(oid, st)}">{title}<span class="tz-row-sub">{oid}</span></a></td>
                  <td data-label="منطقة التوريد">{x["region"]}</td>
                  <td data-label="المنتجات" class="is-num">12</td>
                  <td data-label="الحالة">{_schip(kind, text)}</td>
                  <td data-label="التاريخ" class="tz-small">{date}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-act" href="{slug(oid, st)}" aria-label="عرض التفاصيل"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""

_sq = [o for o in OPPS if o[0] == "quotations"]
_new = [o for o in _sq if o[5] == "awaiting"]
_new.sort(key=lambda o: {"urgent": 0, "soon": 1, "ok": 2}[SQ_EXTRA[o[1]]["decide"][1]])
_work = [o for o in _sq if o[5] == "pricing"]
_arch = [o for o in _sq if o[5] in ("submitted", "rejected")]

# drop the generic quotations list + BOQ pages, add the new ones
VARIANTS[:] = [v for v in VARIANTS if not (v["out"] == "quotations.html" or (v["out"].startswith("sq-") and "-boq" in v["out"]))]
VARIANTS.append({"template": "_sq-list.html", "out": "quotations.html", "vars": {
    "C_NEW": str(len(_new)), "C_WORK": str(len(_work)), "C_ARCH": str(len(_arch)),
    "NEW_CARDS": "\n".join(sq_row(o) for o in _new), "WORK_CARDS": "\n".join(sq_row(o) for o in _work),
    "ARCHIVE_ROWS": "\n".join(sq_archive_row(o) for o in _arch),
    "DIALOGS": "\n".join(sq_dialogs(o) for o in _new)}})
for o in _sq:
    VARIANTS.append(sq_pricing_page(o, False))
    VARIANTS.append(sq_pricing_page(o, True))

# info boxes on detail pages (quotations only) + consistent submitted total
for v in VARIANTS:
    if v["template"] == "_opp-details.html":
        v["vars"].setdefault("EXTRA_DIALOGS", "")
        oid = v["vars"]["OPP_ID"]
        if oid in SQ_EXTRA:
            v["vars"]["INFO_BOXES"] = '      <section class="tz-panel is-tint mb-4"><div class="tz-panel-body"><h2 class="tz-h2 mb-3">تفاصيل إضافية للطلب</h2>\n' + sq_info_boxes(oid) + "\n      </div></section>"
            v["vars"]["BOQ_BLOCK"] = v["vars"]["BOQ_BLOCK"].replace("187,000.00", _money(SQ_TOTAL_ALL)).replace("جدول الكميات", "جدول التسعير")
            if v["out"].endswith("-awaiting.html"):
                v["vars"]["BOQ_BLOCK"] = f"""          <section class="tz-panel">
            <div class="tz-panel-head"><div><h2 class="tz-h2">جدول الكميات</h2><p>12 بندًا · راجع البنود والكميات قبل قرارك</p></div></div>
            <div class="tz-panel-body">
              <p class="tz-small tz-ink-2 mb-3"><i class="bi bi-info-circle" aria-hidden="true"></i> تُدخل الأسعار بعد قبولك للطلب.</p>
              {boq_items_table(False)}
            </div>
          </section>"""
            if v["out"].endswith("-rejected.html"):
                v["vars"]["BOQ_BLOCK"] = v["vars"]["BOQ_BLOCK"].replace('<div class="tz-panel-body"><p class="mb-0">البنود خارج نشاطنا الحالي.</p></div>',
                    '<div class="tz-panel-body"><p class="mb-3">البنود خارج نشاطنا الحالي.</p><a class="tz-btn tz-btn-secondary" href="#boq-view"><i class="bi bi-table" aria-hidden="true"></i>عرض بنود الطلب</a></div>', 1)
                v["vars"]["EXTRA_DIALOGS"] = boq_view_dialog("boq-view", f"بنود الطلب — {oid}", "للاطلاع فقط · اعتذرت عن هذا الطلب", priced=False)
            if v["out"].endswith("-submitted.html"):
                v["vars"]["BOQ_BLOCK"] = v["vars"]["BOQ_BLOCK"].replace("</dl>\n            </div>",
                    '</dl>\n              <a class="tz-btn tz-btn-secondary mt-3" href="#boq-view"><i class="bi bi-table" aria-hidden="true"></i>عرض جدول التسعير المقدَّم</a>\n            </div>', 1)
                v["vars"]["EXTRA_DIALOGS"] = boq_view_dialog("boq-view", f"جدول التسعير المقدَّم — {oid}", "للاطلاع فقط · لا يمكن تعديل الأسعار بعد الإرسال")
        else:
            v["vars"]["INFO_BOXES"] = ""

# =====================================================================
# Tenders (المناقصات): full bid lifecycle
# decide → documents → technical → financial → review → submitted → result
# =====================================================================
def _c(kind, text):
    return f'<span class="tz-chip tz-chip-{kind}">{text}</span>'

TENDERS = [
    dict(id="TN-077", title="توريد كابلات لمشروع مجمع الملقا السكني", entity="مطور عقاري", region="الرياض - الملقا", address="موقع مشروع مجمع الملقا السكني، طريق الملك سلمان",
         stage="awaiting", decide=("غدًا 12:00م", "urgent"), sent="27 نوفمبر 2026", inquiries="3 ديسمبر 2026", submission="7 ديسمبر 2026", opening="9 ديسمبر 2026",
         delivery="3 دفعات: يناير – مارس 2027", req="توريد فقط", req_sub="التسليم في الموقع على دفعات",
         summary="توريد كابلات نحاس جهد منخفض وحوامل كابلات ولوحات توزيع فرعية لمجمع سكني من 120 وحدة شمال الرياض."),
    dict(id="TN-081", title="توريد إنارة ولوحات توزيع لمستشفى تخصصي", entity="جهة صحية", region="المدينة المنورة - قباء", address="مستشفى قباء التخصصي، المبنى B",
         stage="awaiting", decide=("52 ساعة", "ok"), sent="30 نوفمبر 2026", inquiries="6 ديسمبر 2026", submission="12 ديسمبر 2026", opening="14 ديسمبر 2026",
         delivery="دفعة واحدة: فبراير 2027", req="توريد + تركيب", req_sub="ضمان 3 سنوات على الإنارة",
         summary="توريد وتركيب كشافات وإنارة داخلية ولوحات توزيع للمبنى الجديد في المستشفى."),
    dict(id="TN-084", title="توريد مواسير ومحابس لشبكة مياه حي النرجس", entity="جهة حكومية", region="الرياض - النرجس", address="مستودع المشروع، حي النرجس، الرياض",
         stage="awaiting", decide=("38 ساعة", "soon"), sent="1 ديسمبر 2026", inquiries="5 ديسمبر 2026", submission="10 ديسمبر 2026", opening="11 ديسمبر 2026",
         delivery="دفعتان: يناير ومارس 2027", req="توريد فقط", req_sub="مطابقة لمواصفات الهيئة السعودية للمواصفات",
         summary="توريد مواسير PVC وHDPE ومحابس وقطع توصيل لتمديد شبكة مياه في الحي."),
    dict(id="TN-071", title="تمديدات كهربائية لمجمع مدارس", entity="جهة تعليمية", region="الرياض - النرجس", address="مجمع مدارس النرجس، شارع أنس بن مالك",
         stage="preparing", sent="22 نوفمبر 2026", inquiries="1 ديسمبر 2026", submission="8 ديسمبر 2026", opening="10 ديسمبر 2026",
         delivery="يناير 2027", req="توريد + تركيب", req_sub="يشمل الضمان لمدة سنتين", accepted="23 نوفمبر 2026",
         summary="توريد وتركيب الكابلات ولوحات التوزيع والإنارة ومستلزمات التمديد لمجمع مدارس من 3 مبانٍ."),
    dict(id="TN-064", title="إنارة طرق داخلية — مدينة صناعية", entity="جهة صناعية", region="ينبع - الصناعية", address="الطرق الداخلية للمدينة الصناعية الثانية",
         stage="submitted", sent="8 نوفمبر 2026", inquiries="12 نوفمبر 2026", submission="18 نوفمبر 2026", opening="20 نوفمبر 2026",
         delivery="ديسمبر 2026", req="توريد + تركيب", req_sub="", submitted_on="18 نوفمبر 2026", eval_step=1,
         summary="توريد أعمدة وكشافات إنارة طرق LED ولوحات تحكم لشبكة الطرق الداخلية."),
    dict(id="TN-052", title="كابلات لمحطة تحويل فرعية", entity="جهة خدمية", region="الدمام - الثانية", address="محطة التحويل الفرعية رقم 4",
         stage="awarded", sent="12 أكتوبر 2026", inquiries="16 أكتوبر 2026", submission="22 أكتوبر 2026", opening="24 أكتوبر 2026",
         delivery="ديسمبر 2026", req="توريد فقط", req_sub="", submitted_on="21 أكتوبر 2026", result_on="2 نوفمبر 2026",
         summary="توريد كابلات جهد منخفض ومتوسط لمحطة تحويل فرعية."),
    dict(id="TN-048", title="تجهيزات كهربائية لمستودعات", entity="جهة لوجستية", region="الخرج - الصناعية", address="مستودعات الخرج، المنطقة الصناعية",
         stage="lost", sent="2 أكتوبر 2026", inquiries="6 أكتوبر 2026", submission="12 أكتوبر 2026", opening="14 أكتوبر 2026",
         delivery="نوفمبر 2026", req="توريد فقط", req_sub="", submitted_on="11 أكتوبر 2026", result_on="25 أكتوبر 2026", rank="3 من 7",
         summary="توريد كابلات ولوحات وإنارة لمستودعات تخزين."),
    dict(id="TN-059", title="مواد عزل لمستودعات تبريد", entity="جهة لوجستية", region="الدمام - الثالثة", address="مستودعات التبريد، الميناء",
         stage="declined", sent="2 نوفمبر 2026", inquiries="5 نوفمبر 2026", submission="9 نوفمبر 2026", opening="11 نوفمبر 2026",
         delivery="ديسمبر 2026", req="توريد فقط", req_sub="", declined_on="3 نوفمبر 2026",
         summary="توريد ألواح عزل حراري ومستلزمات تركيب لمستودعات تبريد."),
]

TN_STATES = [("awaiting", "بانتظار القرار"), ("docs", "1. المستندات"), ("technical", "2. العرض الفني"), ("financial", "3. العرض المالي (ناقص)"),
             ("financial-ready", "3. العرض المالي (مكتمل)"), ("review", "4. المراجعة"), ("sent", "تم التقديم — قبل فتح العروض"), ("submitted", "قيد التقييم"),
             ("awarded", "تمت الترسية"), ("lost", "لم تتم الترسية"), ("declined", "اعتذرت"), ("withdrawn", "انسحبت")]

def _tslug(t, st):
    return f'{t["id"].lower()}-{st}.html'

def _tn_demo(t, cur):
    on = ' class="is-on" aria-current="page"'
    links = "".join(f'<a href="{_tslug(t, s)}"{on if s == cur else ""}>{n}</a>' for s, n in TN_STATES)
    return ('<nav class="tz-demo-bar" aria-label="حالات النموذج"><strong><i class="bi bi-diagram-3" aria-hidden="true"></i> '
            'حالات هذه المناقصة في النموذج:</strong>' + links + '</nav>')

BID_STEPS = [("docs", "المستندات المطلوبة"), ("technical", "العرض الفني"), ("financial", "العرض المالي"), ("review", "المراجعة والتقديم")]

def _tn_steps(t, cur):
    order = ["docs", "technical", "financial", "review"]
    curk = "financial" if cur == "financial-ready" else cur
    out = []
    for i, (k, name) in enumerate(BID_STEPS, 1):
        idx, ci = order.index(k), order.index(curk) if curk in order else 4
        if k == curk:
            cls, icon = "is-current", str(i)
        elif idx < ci:
            cls, icon = "is-done", "✓"
        elif k == "financial" and cur in ("review",):
            cls, icon = "is-done", "✓"
        else:
            cls, icon = "", str(i)
        href = _tslug(t, "financial-ready" if (k == "financial" and cur in ("financial-ready", "review")) else k)
        cur_attr = ' aria-current="step"' if k == curk else ""
        out.append(f'<li><a class="{cls}" href="{href}"{cur_attr}><i class="n">{icon}</i>{name}</a></li>')
    return '      <ol class="tz-bidsteps" aria-label="خطوات إعداد العرض">' + "".join(out) + "</ol>"

def _info_boxes(t):
    sub = f'<small>{t["req_sub"]}</small>' if t["req_sub"] else ""
    return f"""          <div class="tz-info-boxes mb-4">
            <div class="tz-info-box"><h3><i class="bi bi-geo-alt-fill" aria-hidden="true"></i>منطقة التوريد</h3><strong>{t["region"]}</strong><small>العنوان: {t["address"]}</small></div>
            <div class="tz-info-box"><h3><i class="bi bi-calendar-event-fill" aria-hidden="true"></i>موعد التسليم</h3><strong>{t["delivery"]}</strong></div>
            <div class="tz-info-box"><h3><i class="bi bi-tools" aria-hidden="true"></i>متطلبات التنفيذ</h3><strong>{t["req"]}</strong>{sub}</div>
          </div>"""

def _panel(title, body, sub="", head_extra=""):
    p = f"<p>{sub}</p>" if sub else ""
    return f"""          <section class="tz-panel mb-4">
            <div class="tz-panel-head"><div><h2 class="tz-h2">{title}</h2>{p}</div>{head_extra}</div>
            <div class="tz-panel-body">
{body}
            </div>
          </section>"""

TN_DOCS = """              <ul class="tz-docs">
                <li><span class="tz-docicon"><i class="bi bi-file-earmark-pdf" aria-hidden="true"></i></span><div><b>كراسة الشروط والمواصفات</b><small>PDF · 2.4 ميجابايت</small></div><span class="tz-docact"><a class="tz-act" href="#" aria-label="تنزيل كراسة الشروط"><i class="bi bi-download" aria-hidden="true"></i></a></span></li>
                <li><span class="tz-docicon is-xls"><i class="bi bi-file-earmark-spreadsheet" aria-hidden="true"></i></span><div><b>جدول الكميات</b><small>XLSX · 12 بندًا</small></div><span class="tz-docact"><a class="tz-act" href="#" aria-label="تنزيل جدول الكميات"><i class="bi bi-download" aria-hidden="true"></i></a></span></li>
                <li><span class="tz-docicon is-img"><i class="bi bi-file-earmark-image" aria-hidden="true"></i></span><div><b>المخططات الكهربائية</b><small>PDF · 8.1 ميجابايت</small></div><span class="tz-docact"><a class="tz-act" href="#" aria-label="تنزيل المخططات"><i class="bi bi-download" aria-hidden="true"></i></a></span></li>
              </ul>"""

TN_DOCS_PREVIEW = TN_DOCS.replace(
    '<li><span class="tz-docicon is-xls"><i class="bi bi-file-earmark-spreadsheet" aria-hidden="true"></i></span><div><b>جدول الكميات</b><small>XLSX · 12 بندًا</small></div>',
    '<li class="is-locked"><span class="tz-docicon"><i class="bi bi-lock" aria-hidden="true"></i></span><div><b>جدول الكميات</b><small>12 بندًا · يُتاح بعد تأكيد المشاركة</small></div>', 1)
TN_DOCS_PREVIEW = __import__("re").sub(r'(<li class="is-locked">.*?</div>)<span class="tz-docact">.*?</span></li>', r'\1</li>', TN_DOCS_PREVIEW, count=1, flags=__import__("re").S)

TN_DOCS_VIEW = TN_DOCS.replace('<a class="tz-act" href="#" aria-label="تنزيل جدول الكميات"',
    '<a class="tz-act" href="#boq-items" aria-label="عرض بنود جدول الكميات"><i class="bi bi-eye" aria-hidden="true"></i></a><a class="tz-act" href="#" aria-label="تنزيل جدول الكميات"', 1)

def _tn_docs_side():
    return f"""          <section class="tz-panel mb-4">
            <div class="tz-panel-head"><div><h2 class="tz-h2">مستندات المناقصة</h2><p>كراسة الشروط وجدول الكميات والمخططات</p></div></div>
            <div class="tz-panel-body">
{TN_DOCS_VIEW}
            </div>
          </section>"""

TN_REQS = [("سجل تجاري ساري", "ok"), ("شهادة ضريبة القيمة المضافة", "ok"), ("شهادة الزكاة والدخل", "warn"),
           ("شهادات مطابقة المنتجات", "miss"), ("خطاب تفويض لمقدّم العرض", "miss")]

def _req_list(mode):
    """mode: preview (before participation) | upload (docs step) | done"""
    rows = []
    for name, st in TN_REQS:
        if mode == "done":
            st = "ok"
        if mode == "preview":
            rows.append(f'<li><span class="tz-docicon is-miss"><i class="bi bi-file-earmark-check" aria-hidden="true"></i></span><div><b>{name}</b><small>مطلوب عند تقديم العرض</small></div></li>')
            continue
        if st == "ok":
            ic, sub, act = "is-ok", "مرفوع من ملف المنشأة · ساري حتى 2027", f'{_c("ok", "مكتمل")}<a class="tz-act" href="#" aria-label="استبدال الملف"><i class="bi bi-arrow-repeat" aria-hidden="true"></i></a>'
        elif st == "warn":
            ic, sub, act = "is-warn", "تنتهي صلاحيته قبل موعد فتح العروض", f'{_c("wait", "يحتاج تحديثًا")}<label class="tz-btn tz-btn-secondary tz-btn-sm m-0"><i class="bi bi-upload" aria-hidden="true"></i>ارفع نسخة حديثة<input class="visually-hidden" type="file"></label>'
        else:
            ic, sub, act = "is-miss", "PDF حتى 10 ميجابايت", f'<label class="tz-btn tz-btn-primary tz-btn-sm m-0"><i class="bi bi-upload" aria-hidden="true"></i>ارفع الملف<input class="visually-hidden" type="file"></label>'
        icon = "bi-check-lg" if st == "ok" else "bi-exclamation-lg" if st == "warn" else "bi-file-earmark-arrow-up"
        rows.append(f'<li><span class="tz-docicon {ic}"><i class="bi {icon}" aria-hidden="true"></i></span><div><b>{name}</b><small>{sub}</small></div><span class="tz-docact">{act}</span></li>')
    return '              <ul class="tz-docs">\n                ' + "\n                ".join(rows) + "\n              </ul>"

def _dates(t, now):
    """now: index of the current milestone"""
    ms = [("أُسندت إليك", t["sent"]), ("آخر موعد للاستفسارات", t["inquiries"]), ("آخر موعد لتقديم العروض", t["submission"]), ("فتح العروض والتقييم", t["opening"]), ("إعلان النتيجة", "بعد التقييم")]
    rows = []
    for i, (n, d) in enumerate(ms):
        cls = ' class="is-key is-past"' if i < now else ' class="is-now"' if i == now else ""
        rows.append(f"<li{cls}>{n}<time>{d}</time></li>")
    return f"""          <section class="tz-panel mb-4">
            <div class="tz-panel-head"><h2 class="tz-h2">المواعيد الرئيسية</h2></div>
            <div class="tz-panel-body"><ol class="tz-timeline">{"".join(rows)}</ol></div>
          </section>"""

def _qa(t, open_):
    form = ("""<form class="mt-3" action="#" method="post"><label class="form-label" for="qa-q">اسأل إدارة المنصة</label>
              <textarea class="form-control" id="qa-q" rows="2" placeholder="مثال: هل يُقبل بديل مكافئ للبند 4؟"></textarea>
              <button class="tz-btn tz-btn-secondary tz-btn-sm mt-2" type="submit"><i class="bi bi-send" aria-hidden="true"></i>أرسل الاستفسار</button>
              <p class="tz-xs tz-muted mt-2 mb-0">تُنشر الإجابات لجميع الموردين المشاركين دون ذكر اسم السائل.</p></form>"""
            if open_ else f'<p class="tz-xs tz-muted mt-3 mb-0">انتهت فترة الاستفسارات في {t["inquiries"]}.</p>')
    return f"""          <section class="tz-panel">
            <div class="tz-panel-head"><h2 class="tz-h2">الاستفسارات والتوضيحات</h2></div>
            <div class="tz-panel-body">
              <ul class="tz-qa">
                <li><div class="q"><i class="bi bi-question-circle-fill" aria-hidden="true"></i>هل يُشترط أن تكون الكابلات من إنتاج محلي؟</div><div class="a">يُفضَّل المنتج المحلي، ويُقبل المستورد المطابق للمواصفة مع شهادة مطابقة.</div><time>أُجيب 28 نوفمبر</time></li>
                <li><div class="q"><i class="bi bi-question-circle-fill" aria-hidden="true"></i>هل يمكن التوريد على دفعتين بدل ثلاث؟</div><div class="a">لا، يلتزم المورد بجدول الدفعات الوارد في كراسة الشروط.</div><time>أُجيب 29 نوفمبر</time></li>
              </ul>
              {form}
            </div>
          </section>"""

def _side(t, now, qa_open=True):
    return _dates(t, now) + "\n" + _qa(t, qa_open)

def _bar(text, buttons):
    return f'      <div class="tz-actionbar2"><p>{text}</p><div class="d-flex flex-wrap">{buttons}</div></div>'


def _withdraw_dialog(t, after_submit):
    what = "سحب عرضك من المناقصة" if after_submit else "الانسحاب من المناقصة"
    lose = ("يُلغى عرضك المقدَّم ولا يدخل في التقييم، ولن تتمكن من إعادة تقديمه."
            if after_submit else "تُحذف مسودة عرضك (المستندات والعرض الفني والمالي)، ولن تتمكن من العودة لهذه المناقصة.")
    return f"""<div class="tz-dialog" id="withdraw" role="dialog" aria-modal="true" aria-labelledby="wd-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="wd-t">{what} {t["id"]}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><p>{lose} تُبلَّغ إدارة المنصة بانسحابك.</p>
  <label class="form-label" for="wd-r">سبب الانسحاب<span class="tz-req">*</span></label>
  <select class="form-select" id="wd-r" required><option value="">اختر السبب</option><option>لم نعد قادرين على الالتزام بالكميات</option><option>تغيّرت أسعار التوريد</option><option>مدة التوريد غير كافية</option><option>سبب آخر</option></select></div>
  <footer><a class="tz-btn tz-btn-danger-solid" href="{_tslug(t, 'withdrawn')}">{"اسحب العرض" if after_submit else "انسحب"}</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer></div></div>"""

WITHDRAW_BTN = '<a class="tz-btn tz-btn-danger" href="#withdraw"><i class="bi bi-box-arrow-right" aria-hidden="true"></i>انسحب من المناقصة</a>'

def tn_page(t, st):
    v = {"OUT": _tslug(t, st), "TN_ID": t["id"], "TITLE": t["title"], "ENTITY": t["entity"], "REGION": t["region"],
         "SENT": t["sent"], "DEMO_BAR": _tn_demo(t, st),
         "MAIN_COL": "col-12" if st in ("financial", "financial-ready") else "col-xl-8",
         "SIDE_COL": "col-12 tz-side-row" if st in ("financial", "financial-ready") else "col-xl-4", "STEPS": "", "NOTICE": "", "ACTIONBAR": "", "DIALOGS": ""}
    sub_cd = f'<div class="tz-countdown"><i class="bi bi-hourglass-split" aria-hidden="true"></i><div><small>آخر موعد لتقديم العرض</small><strong>{t["submission"]}</strong></div></div>'
    overview = _panel("نطاق المناقصة", f'              <p class="mb-0" style="max-width:72ch">{t["summary"]}</p>')
    if st == "awaiting":
        label, cls = t.get("decide", ("—", "ok"))
        v["STATUS_CHIP"] = _c("wait", "بانتظار قرارك")
        v["COUNTDOWN"] = f'<div class="tz-countdown{" is-urgent" if cls == "urgent" else ""}"><i class="bi bi-alarm" aria-hidden="true"></i><div><small>آخر موعد لقرار المشاركة</small><strong>{label}</strong></div></div>'
        v["MAIN"] = "\n".join([_info_boxes(t), overview,
            _panel("مستندات المناقصة", TN_DOCS_VIEW, "اطّلع على كراسة الشروط وجدول الكميات قبل قرارك."),
            _panel("متطلبات المشاركة", _req_list("preview"), "يحددها مسؤول المنصة لكل مناقصة. سنستخدم الملفات المحفوظة في ملف منشأتك متى توفرت.")])
        v["SIDE"] = _side(t, 1)
        v["ACTIONBAR"] = _bar("<strong>هل ستشارك في هذه المناقصة؟</strong> بعد المشاركة تُفتح خطوات إعداد العرض.",
            '<a class="tz-btn tz-btn-danger" href="#decline"><i class="bi bi-x-lg" aria-hidden="true"></i>اعتذر</a><a class="tz-btn tz-btn-primary" href="#join"><i class="bi bi-check2" aria-hidden="true"></i>أشارك في المناقصة</a>')
        v["DIALOGS"] = f"""<div class="tz-dialog" id="join" role="dialog" aria-modal="true" aria-labelledby="join-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="join-t">المشاركة في المناقصة {t["id"]}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">ستُفتح خطوات إعداد العرض: المستندات، العرض الفني، العرض المالي، ثم المراجعة والتقديم. آخر موعد للتقديم {t["submission"]}.</div>
  <footer><a class="tz-btn tz-btn-primary" href="{_tslug(t, 'docs')}">أشارك وابدأ الإعداد</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer></div></div>
<div class="tz-dialog" id="decline" role="dialog" aria-modal="true" aria-labelledby="decline-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="decline-t">الاعتذار عن المناقصة {t["id"]}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><p>لن تتمكن من تقديم عرض بعد الاعتذار.</p><label class="form-label" for="dc-r">سبب الاعتذار<span class="tz-req">*</span></label>
  <select class="form-select" id="dc-r" required><option value="">اختر السبب</option><option>البنود خارج نشاطنا</option><option>المدة غير كافية</option><option>الكميات أكبر من قدرتنا الحالية</option><option>منطقة التوريد خارج تغطيتنا</option><option>سبب آخر</option></select></div>
  <footer><a class="tz-btn tz-btn-danger-solid" href="{_tslug(t, 'declined')}">أرسل الاعتذار</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer></div></div>"""
    elif st in ("docs", "technical", "financial", "financial-ready", "review"):
        v["STATUS_CHIP"] = _c("work", "قيد إعداد العرض")
        v["COUNTDOWN"] = sub_cd
        v["STEPS"] = _tn_steps(t, st)
        save = '<a class="tz-btn tz-btn-secondary" href="tenders.html"><i class="bi bi-save" aria-hidden="true"></i>حفظ والعودة لاحقًا</a>'
        if st == "docs":
            v["NOTICE"] = '      <div class="tz-notice tz-notice-warn mb-4"><i class="bi bi-exclamation-triangle" aria-hidden="true"></i><p><strong>3 مستندات تحتاج إجراءً.</strong> ارفع المستندات الناقصة وحدّث شهادة الزكاة قبل التقديم.</p></div>'
            v["MAIN"] = _panel("المستندات المطلوبة", _req_list("upload"), "استخدمنا الملفات السارية من ملف منشأتك تلقائيًا.")
            v["ACTIONBAR"] = _bar("المستندات: <strong>2 من 5 مكتملة</strong>", save + f'<a class="tz-btn tz-btn-primary" href="{_tslug(t, "technical")}">التالي: العرض الفني<i class="bi bi-arrow-left" aria-hidden="true"></i></a>')
        elif st == "technical":
            def comp_row(i, n, spec, pick="ok", alt=None):
                sel = lambda v: " selected" if v == pick else ""
                a = alt or {}
                return f'''<tr class="tz-comp-row"><td>{n}</td><td>{spec}</td><td><select class="form-select form-select-sm" id="cp-{i}" aria-label="المطابقة للبند {n}"><option value="ok"{sel("ok")}>مطابق</option><option value="eq"{sel("eq")}>بديل مكافئ</option><option value="no"{sel("no")}>غير مطابق</option></select></td></tr>
<tr class="tz-comp-detail"><td colspan="3">
  <div class="tz-comp-eq">
    <p class="tz-comp-hint"><i class="bi bi-arrow-left-right" aria-hidden="true"></i>صف البديل الذي ستورّده، ووضّح لماذا يكافئ المواصفة المطلوبة. يقيّم ذلك فريق الجهة.</p>
    <div class="row g-2">
      <div class="col-md-6"><label class="form-label" for="cp-{i}-brand">الشركة المصنّعة والموديل<span class="tz-req">*</span></label><input class="form-control" id="cp-{i}-brand" value="{a.get("brand", "")}" placeholder="مثال: Schneider Prisma G"></div>
      <div class="col-md-6"><label class="form-label" for="cp-{i}-spec">مواصفة البديل<span class="tz-req">*</span></label><input class="form-control" id="cp-{i}-spec" value="{a.get("spec", "")}" placeholder="مثال: IP55، ثلاثية الطور"></div>
      <div class="col-12"><label class="form-label" for="cp-{i}-why">وجه المكافأة<span class="tz-req">*</span></label><textarea class="form-control" id="cp-{i}-why" rows="2" placeholder="مثال: نفس السعة والتصنيف، ومعتمد من الهيئة السعودية للمواصفات">{a.get("why", "")}</textarea></div>
      <div class="col-12"><label class="tz-comp-file" for="cp-{i}-file"><i class="bi bi-paperclip" aria-hidden="true"></i>{"<b>" + a["file"] + "</b>" if a.get("file") else "أرفق نشرة البيانات الفنية للبديل (PDF)"}<input class="visually-hidden" type="file" id="cp-{i}-file" accept=".pdf"></label></div>
    </div>
  </div>
  <div class="tz-comp-no">
    <p class="tz-comp-hint is-warn"><i class="bi bi-exclamation-triangle" aria-hidden="true"></i>البنود غير المطابقة قد تُخفض تقييمك الفني أو تستبعد البند. وضّح الاختلاف بدقة.</p>
    <div class="row g-2">
      <div class="col-12"><label class="form-label" for="cp-{i}-gap">ما الذي لا يطابق المواصفة؟<span class="tz-req">*</span></label><textarea class="form-control" id="cp-{i}-gap" rows="2" placeholder="مثال: الضمان المتاح سنة واحدة بدل سنتين"></textarea></div>
      <div class="col-md-6"><label class="form-label" for="cp-{i}-act">كيف ستتعامل مع البند؟<span class="tz-req">*</span></label><select class="form-select" id="cp-{i}-act"><option value="">اختر</option><option>أورّده بالمواصفة المتاحة كما هي</option><option>أستبعد البند من عرضي</option></select></div>
      <div class="col-md-6"><label class="form-label" for="cp-{i}-note">ملاحظة للجهة<span class="tz-opt">اختياري</span></label><input class="form-control" id="cp-{i}-note" placeholder="مثال: يمكن تمديد الضمان بتكلفة إضافية"></div>
    </div>
  </div>
</td></tr>'''
            comp_rows = "".join([
                comp_row(1, "كابل نحاس 4×16 مم XLPE", "IEC 60502-1"),
                comp_row(2, "لوحة توزيع رئيسية 24 خط", "IP65، ثلاثية الطور", "eq",
                         {"brand": "Schneider Electric Prisma G", "spec": "IP65، ثلاثية الطور، 24 خط، 400 أمبير",
                          "why": "نفس السعة ودرجة الحماية المطلوبة، ومعتمدة من الهيئة السعودية للمواصفات والمقاييس.", "file": "Prisma-G-datasheet.pdf"}),
                comp_row(3, "قاطع تفاضلي 40 أمبير", "30 ملي أمبير"),
                comp_row(4, "كشاف LED صناعي 150 واط", "ضمان سنتان"),
            ])
            body = f"""              <div class="row g-3">
                <div class="col-12"><label class="form-label" for="tc-m">منهجية التنفيذ والتوريد<span class="tz-req">*</span></label>
                  <textarea class="form-control" id="tc-m" rows="4">نورّد جميع البنود من مستودعنا في الرياض على ثلاث دفعات حسب جدول المقاول، مع فحص كل دفعة قبل التسليم وتسليم شهادات المطابقة مع كل شحنة.</textarea></div>
                <div class="col-md-6"><label class="form-label" for="tc-w">مدة الضمان<span class="tz-req">*</span></label><select class="form-select" id="tc-w"><option>سنة واحدة</option><option selected>سنتان</option><option>3 سنوات</option></select></div>
                <div class="col-md-6"><label class="form-label" for="tc-d">مدة التوريد من تاريخ الترسية<span class="tz-req">*</span></label><div class="input-group tz-suffix"><input class="form-control tz-ltr" id="tc-d" type="number" value="21" dir="ltr"><span class="input-group-text">يومًا</span></div></div>
              </div>
              <h3 class="tz-h3 mt-4 mb-1">مطابقة المواصفات</h3>
              <p class="tz-small tz-ink-2 mb-2">إن اخترت «بديل مكافئ» أو «غير مطابق» لبند، أكمل تفاصيله التي تظهر تحته.</p>
              <div class="tz-table-wrap tz-compliance"><table class="tz-table"><thead><tr><th>البند</th><th>المواصفة المطلوبة</th><th>المطابقة</th></tr></thead><tbody>{comp_rows}</tbody></table></div>
              <h3 class="tz-h3 mt-4 mb-2">المرفقات الفنية</h3>
              <ul class="tz-docs">
                <li><span class="tz-docicon"><i class="bi bi-file-earmark-pdf" aria-hidden="true"></i></span><div><b>كتالوج الكابلات 2026.pdf</b><small>3.2 ميجابايت</small></div><span class="tz-docact"><button class="tz-act is-danger" type="button" aria-label="حذف الملف"><i class="bi bi-trash3" aria-hidden="true"></i></button></span></li>
                <li><span class="tz-docicon"><i class="bi bi-file-earmark-pdf" aria-hidden="true"></i></span><div><b>شهادة مطابقة IEC 60502.pdf</b><small>640 كيلوبايت</small></div><span class="tz-docact"><button class="tz-act is-danger" type="button" aria-label="حذف الملف"><i class="bi bi-trash3" aria-hidden="true"></i></button></span></li>
              </ul>
              <label class="tz-dropzone d-block mt-3" for="tc-f" style="padding:1.1rem"><i class="bi bi-cloud-arrow-up" aria-hidden="true"></i><p><strong>أضف كتالوجات أو شهادات</strong> · PDF حتى 10 ميجابايت</p><input class="visually-hidden" type="file" id="tc-f" multiple></label>"""
            v["MAIN"] = _panel("العرض الفني", body, "وضّح كيف ستنفذ التوريد ومدى مطابقة منتجاتك للمواصفات.")
            v["ACTIONBAR"] = _bar("الخطوة 2 من 4", save + f'<a class="tz-btn tz-btn-secondary" href="{_tslug(t, "docs")}"><i class="bi bi-arrow-right" aria-hidden="true"></i>السابق</a><a class="tz-btn tz-btn-primary" href="{_tslug(t, "financial")}">التالي: العرض المالي<i class="bi bi-arrow-left" aria-hidden="true"></i></a>')
        elif st in ("financial", "financial-ready"):
            ready = st == "financial-ready"
            v["NOTICE"] = ('      <div class="tz-notice tz-notice-ok mb-4"><i class="bi bi-check2-circle" aria-hidden="true"></i><p><strong>سعّرت جميع البنود.</strong> انتقل إلى المراجعة لتقديم العرض.</p></div>' if ready else
                           '      <div class="tz-notice tz-notice-warn mb-4"><i class="bi bi-exclamation-triangle" aria-hidden="true"></i><p><strong>3 بنود بلا سعر.</strong> لا يمكن الانتقال إلى المراجعة قبل تسعير جميع البنود.</p></div>')
            table = f"""              <div class="tz-table-wrap" style="margin:-1.25rem -1.25rem 0"><table class="tz-table tz-boq tz-sq-table">{FIN_TABLE_HEAD}<tbody>
{sq_rows(ready)}
              </tbody></table></div>
              <div class="row g-3 mt-2">
                <div class="col-md-6"><label class="form-label" for="fn-v">مدة صلاحية العرض<span class="tz-req">*</span></label><div class="input-group tz-suffix"><input class="form-control tz-ltr" id="fn-v" type="number" value="90" dir="ltr"><span class="input-group-text">يومًا</span></div></div>
                <div class="col-md-6"><label class="form-label" for="fn-n">ملاحظات على العرض المالي<span class="tz-opt">اختياري</span></label><input class="form-control" id="fn-n" placeholder="مثال: الأسعار شاملة الضريبة"></div>
              </div>"""
            v["MAIN"] = _panel("العرض المالي", table, "الأسعار بالريال السعودي. الإجمالي = الكمية × سعر الوحدة. أدرج أي تكلفة توصيل أو تركيب في سعر الوحدة.",
                               BOQ_EXCEL_ACTIONS)
            total = _money(SQ_TOTAL_ALL if ready else SQ_TOTAL_9)
            nxt = (f'<a class="tz-btn tz-btn-primary" href="{_tslug(t, "review")}">التالي: المراجعة<i class="bi bi-arrow-left" aria-hidden="true"></i></a>' if ready else
                   '<span class="tz-btn tz-btn-primary is-disabled" aria-disabled="true">التالي: المراجعة<i class="bi bi-arrow-left" aria-hidden="true"></i></span>')
            v["ACTIONBAR"] = _bar(f'الإجمالي {"الكلي" if ready else "الحالي"}: <strong class="tz-num" style="font-size:1.15rem">{total} ر.س</strong> <span class="tz-muted tz-small">({"12" if ready else "9"} من 12 بندًا)</span>',
                                  save + f'<a class="tz-btn tz-btn-secondary" href="{_tslug(t, "technical")}"><i class="bi bi-arrow-right" aria-hidden="true"></i>السابق</a>' + nxt)
        elif st == "review":
            def rrow(icon, title, detail, href):
                return f'<li><span class="tz-docicon is-ok"><i class="bi {icon}" aria-hidden="true"></i></span><div><b>{title}</b><small>{detail}</small></div><span class="tz-docact">{_c("ok", "مكتمل")}<a class="tz-act" href="{href}" aria-label="تعديل {title}"><i class="bi bi-pencil" aria-hidden="true"></i></a></span></li>'
            body = f"""              <ul class="tz-docs">
                {rrow("bi-folder-check", "المستندات المطلوبة", "5 من 5 مستندات سارية", _tslug(t, "docs"))}
                {rrow("bi-clipboard-check", "العرض الفني", "ضمان سنتان · التوريد خلال 21 يومًا · 3 بنود مطابقة · بديل مكافئ لبند واحد · 3 مرفقات", _tslug(t, "technical"))}
                {rrow("bi-cash-stack", "العرض المالي", f"12 من 12 بندًا · الإجمالي {_money(SQ_TOTAL_ALL)} ر.س · صالح 90 يومًا", _tslug(t, "financial-ready"))}
              </ul>
              <div class="form-check mt-4"><input class="form-check-input" type="checkbox" id="rv-ok" required><label class="form-check-label" for="rv-ok">أؤكد أنني اطلعت على كراسة الشروط، وأن البيانات والأسعار المقدّمة صحيحة.</label></div>"""
            v["MAIN"] = _panel("مراجعة العرض قبل التقديم", body, "تأكد من كل خطوة. يمكنك العودة لأي خطوة وتعديلها.")
            v["NOTICE"] = '      <div class="tz-notice tz-notice-info mb-4"><i class="bi bi-info-circle" aria-hidden="true"></i><p>عرضك جاهز. بعد التقديم لا يمكن تعديله إلا إذا طلبت إدارة المنصة ذلك.</p></div>'
            v["ACTIONBAR"] = _bar(f'إجمالي العرض: <strong class="tz-num" style="font-size:1.15rem">{_money(SQ_TOTAL_ALL)} ر.س</strong>',
                                  f'<a class="tz-btn tz-btn-secondary" href="{_tslug(t, "financial-ready")}"><i class="bi bi-arrow-right" aria-hidden="true"></i>السابق</a><a class="tz-btn tz-btn-primary" href="#submit"><i class="bi bi-send" aria-hidden="true"></i>قدّم العرض</a>')
            v["DIALOGS"] = f"""<div class="tz-dialog" id="submit" role="dialog" aria-modal="true" aria-labelledby="sb-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="sb-t">تقديم العرض على المناقصة {t["id"]}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body"><dl class="tz-dl mb-3"><dt>إجمالي العرض</dt><dd class="tz-num">{_money(SQ_TOTAL_ALL)} ر.س</dd><dt>صلاحية العرض</dt><dd>90 يومًا</dd></dl><p class="mb-0">سيصلك رقم مرجعي للعرض، ويمكنك متابعة التقييم من صفحة المناقصة.</p></div>
  <footer><a class="tz-btn tz-btn-primary" href="{_tslug(t, 'sent')}"><i class="bi bi-send" aria-hidden="true"></i>قدّم العرض</a><a class="tz-btn tz-btn-secondary" href="#">عد للمراجعة</a></footer></div></div>"""
        v["ACTIONBAR"] = v["ACTIONBAR"].replace('<div class="d-flex flex-wrap">', '<div class="d-flex flex-wrap">' + WITHDRAW_BTN, 1)
        v["DIALOGS"] = (v["DIALOGS"] + "\n" if v["DIALOGS"] else "") + _withdraw_dialog(t, False)
        v["SIDE"] = _tn_docs_side() + "\n" + _side(t, 2, qa_open=True)
    elif st in ("sent", "submitted"):
        opened = st == "submitted"
        v["STATUS_CHIP"] = _c("done", "تم تقديم العرض")
        v["COUNTDOWN"] = '<div class="tz-countdown"><i class="bi bi-hash" aria-hidden="true"></i><div><small>الرقم المرجعي للعرض</small><strong class="tz-num">BID-' + t["id"][3:] + '-4471</strong></div></div>'
        v["NOTICE"] = (f'      <div class="tz-notice tz-notice-ok mb-4"><i class="bi bi-check2-circle" aria-hidden="true"></i><p><strong>وصل عرضك إلى المنصة.</strong> يمكنك سحبه حتى آخر موعد للتقديم ({t["submission"]})، وبعد فتح العروض يصبح ملزمًا.</p></div>'
                       if not opened else "")
        v["NOTICE"] = v["NOTICE"] or f'      <div class="tz-notice tz-notice-ok mb-4"><i class="bi bi-check2-circle" aria-hidden="true"></i><p><strong>وصل عرضك إلى المنصة.</strong> سنبلغك عند كل تحديث في التقييم.</p></div>'
        evals = [("تقديم العرض", t.get("submitted_on", "اليوم")), ("فتح العروض", t["opening"]), ("التقييم الفني", "جارٍ الآن" if opened else "بعد فتح العروض"), ("التقييم المالي", "بعد التقييم الفني"), ("إعلان النتيجة", "—")]
        cur_i = 3 if opened else 2
        steps = "".join(f'<li class="{"is-done" if i < cur_i else "is-current" if i == cur_i else ""}"{" aria-current=\"step\"" if i == cur_i else ""}><span>{n}</span></li>' for i, (n, _) in enumerate(evals, 1))
        body = f"""              <ol class="tz-steps mb-4">{steps}</ol>
              <ul class="tz-docs">
                <li><span class="tz-docicon is-ok"><i class="bi bi-cash-stack" aria-hidden="true"></i></span><div><b>إجمالي العرض</b><small class="tz-num">{_money(SQ_TOTAL_ALL)} ر.س · 12 بندًا · صالح 90 يومًا</small></div><span class="tz-docact"><a class="tz-act" href="#boq-view" aria-label="عرض جدول الكميات المسعّر"><i class="bi bi-eye" aria-hidden="true"></i></a><a class="tz-act" href="#" aria-label="تنزيل نسخة من العرض"><i class="bi bi-download" aria-hidden="true"></i></a></span></li>
                <li><span class="tz-docicon is-ok"><i class="bi bi-clipboard-check" aria-hidden="true"></i></span><div><b>العرض الفني والمستندات</b><small>5 مستندات · مرفقان فنيان</small></div></li>
              </ul>"""
        v["MAIN"] = "\n".join([_panel("حالة التقييم", body), _info_boxes(t)])
        v["SIDE"] = _side(t, 3 if not opened else 4, qa_open=False)
        if opened:
            v["MAIN"] = v["MAIN"].replace("</ul>", '</ul>\n              <p class="tz-small tz-ink-2 mt-3 mb-0"><i class="bi bi-lock" aria-hidden="true"></i> فُتحت العروض، فلا يمكن سحب عرضك الآن. لأي ظرف طارئ تواصل مع إدارة المنصة.</p>', 1)
        else:
            v["ACTIONBAR"] = _bar("<strong>هل تحتاج إلى سحب عرضك؟</strong> متاح حتى " + t["submission"] + ".", WITHDRAW_BTN.replace("انسحب من المناقصة", "اسحب العرض"))
        v["DIALOGS"] = (_withdraw_dialog(t, True) + "\n" if not opened else "") + boq_view_dialog("boq-view", f"جدول الكميات المسعّر — {t['id']}", "عرضك المقدَّم · للاطلاع فقط")
    elif st in ("awarded", "lost"):
        win = st == "awarded"
        v["STATUS_CHIP"] = _c("ok", "تمت الترسية") if win else _c("mute", "لم تتم الترسية")
        v["COUNTDOWN"] = f'<div class="tz-countdown"><i class="bi bi-calendar-check" aria-hidden="true"></i><div><small>تاريخ إعلان النتيجة</small><strong>{t.get("result_on", "—")}</strong></div></div>'
        if win:
            banner = '      <div class="tz-result is-win"><i class="bi bi-trophy-fill" aria-hidden="true"></i><div><h2>تمت ترسية المناقصة عليك</h2><p>ستتواصل معك إدارة المنصة لتأكيد أمر الشراء وجدول التوريد.</p></div></div>'
            nxt = """              <ol class="tz-timeline">
                <li class="is-key is-past">إعلان الترسية<time>تم</time></li>
                <li class="is-now">تأكيد أمر الشراء مع إدارة المنصة<time>خلال 3 أيام عمل</time></li>
                <li>جدولة دفعات التوريد<time>بعد التأكيد</time></li>
              </ol>
              <p class="tz-small tz-ink-2 mt-3 mb-0"><i class="bi bi-info-circle" aria-hidden="true"></i> بعد الترسية لا يمكن الانسحاب من المنصة مباشرة. لأي ظرف يمنعك من التنفيذ تواصل مع إدارة المنصة.</p>"""
            main2 = _panel("الخطوات التالية", nxt)
        else:
            banner = f'      <div class="tz-result is-lose"><i class="bi bi-flag" aria-hidden="true"></i><div><h2>لم تتم الترسية عليك هذه المرة</h2><p>ترتيب عرضك {t.get("rank", "—")} بين العروض المقدّمة. شكرًا لمشاركتك.</p></div></div>'
            main2 = _panel("ملاحظات التقييم", '              <p class="mb-0">كان عرضك مطابقًا فنيًا، وجاء العرض الفائز أقل سعرًا. راجع <a href="analytics.html">تحليلات الأسعار</a> لمعرفة موقعك بين الموردين.</p>')
        v["NOTICE"] = banner
        offer = _panel("عرضك المقدَّم", f"""              <ul class="tz-docs">
                <li><span class="tz-docicon is-ok"><i class="bi bi-cash-stack" aria-hidden="true"></i></span><div><b>جدول الكميات المسعّر</b><small class="tz-num">{_money(SQ_TOTAL_ALL)} ر.س · 12 بندًا</small></div><span class="tz-docact"><a class="tz-act" href="#boq-view" aria-label="عرض جدول الكميات المسعّر"><i class="bi bi-eye" aria-hidden="true"></i></a><a class="tz-act" href="#" aria-label="تنزيل نسخة من العرض"><i class="bi bi-download" aria-hidden="true"></i></a></span></li>
              </ul>""")
        v["MAIN"] = "\n".join([main2, offer, _info_boxes(t)])
        v["DIALOGS"] = boq_view_dialog("boq-view", f"جدول الكميات المسعّر — {t['id']}", "عرضك المقدَّم · للاطلاع فقط")
        v["SIDE"] = _side(t, 5, qa_open=False)
    elif st == "declined":
        v["STATUS_CHIP"] = _c("bad", "اعتذرت")
        v["COUNTDOWN"] = f'<div class="tz-countdown"><i class="bi bi-x-circle" aria-hidden="true"></i><div><small>تاريخ الاعتذار</small><strong>{t.get("declined_on", "اليوم")}</strong></div></div>'
        v["NOTICE"] = '      <div class="tz-notice tz-notice-neutral mb-4"><i class="bi bi-info-circle" aria-hidden="true"></i><p><strong>اعتذرت عن هذه المناقصة.</strong> أُبلغت إدارة المنصة بالسبب: البنود خارج نشاطنا.</p></div>'
        v["MAIN"] = "\n".join([_info_boxes(t), overview,
            _panel("مستندات المناقصة", '              <a class="tz-btn tz-btn-secondary" href="#boq-items"><i class="bi bi-table" aria-hidden="true"></i>عرض بنود جدول الكميات</a>')])
        v["SIDE"] = _dates(t, 1)
    if st == "withdrawn":
        v["STATUS_CHIP"] = _c("bad", "انسحبت")
        v["COUNTDOWN"] = '<div class="tz-countdown"><i class="bi bi-box-arrow-right" aria-hidden="true"></i><div><small>تاريخ الانسحاب</small><strong>اليوم</strong></div></div>'
        v["NOTICE"] = '      <div class="tz-notice tz-notice-neutral mb-4"><i class="bi bi-info-circle" aria-hidden="true"></i><p><strong>انسحبت من هذه المناقصة.</strong> أُلغي عرضك ولن يدخل في التقييم، وأُبلغت إدارة المنصة بالسبب.</p></div>'
        v["MAIN"] = "\n".join([_info_boxes(t), overview,
            _panel("مستندات المناقصة", '              <a class="tz-btn tz-btn-secondary" href="#boq-items"><i class="bi bi-table" aria-hidden="true"></i>عرض بنود جدول الكميات</a>')])
        v["SIDE"] = _dates(t, 1)
    if "#boq-items" in v["MAIN"] + v["SIDE"]:
        sub = "البنود والكميات المطلوبة · للاطلاع فقط" + {"declined": " · اعتذرت عن هذه المناقصة", "withdrawn": " · انسحبت من هذه المناقصة"}.get(st, "")
        v["DIALOGS"] = (v["DIALOGS"] + "\n" if v["DIALOGS"] else "") + boq_view_dialog("boq-items", f"جدول الكميات — {t['id']}", sub, priced=False)
    return {"template": "_tn-page.html", "out": _tslug(t, st), "vars": v}

def tn_join_dialog(t):
    """Join confirmation opened from a list, so it shows on the list page itself."""
    return f"""<div class="tz-dialog" id="join-{t['id']}" role="dialog" aria-modal="true" aria-labelledby="join-{t['id']}-t"><div class="tz-dialog-box">
  <header><h2 class="tz-h2" id="join-{t['id']}-t">المشاركة في المناقصة {t["id"]}؟</h2><a class="tz-dialog-close" href="#" aria-label="إغلاق">×</a></header>
  <div class="tz-dialog-body">ستُفتح خطوات إعداد العرض: المستندات، العرض الفني، العرض المالي، ثم المراجعة والتقديم. آخر موعد للتقديم {t["submission"]}.</div>
  <footer><a class="tz-btn tz-btn-primary" href="{_tslug(t, 'docs')}">أشارك وابدأ الإعداد</a><a class="tz-btn tz-btn-secondary" href="#">تراجع</a></footer></div></div>"""

def tn_card(t):
    infos = [("bi-buildings", "نوع الجهة", t["entity"]), ("bi-geo-alt", "منطقة التوريد", t["region"])]
    if t["stage"] == "awaiting":
        label, cls = t["decide"]
        hrs = 21 if t["id"] == "TN-077" else int(label.split()[0])
        ring = (hrs, "ساعة", max(4, round(hrs / 72 * 100)), cls, f"متبقٍ {hrs} ساعة لقرار المشاركة")
        actions = (f'<a class="tz-btn tz-btn-secondary" href="{_tslug(t, "awaiting")}"><i class="bi bi-eye" aria-hidden="true"></i>التفاصيل</a>'
                   f'<a class="tz-btn tz-btn-primary" href="#join-{t['id']}">شارك في المناقصة<i class="bi bi-arrow-left" aria-hidden="true"></i></a>')
        return _rq2("رقم المناقصة", t["id"], _c("new", "جديدة"), ("أُسندت", t["sent"]), t["title"], _tslug(t, "awaiting"),
                    t["req"], ring, ("عدد البنود", "12 بندًا"), infos,
                    [("آخر موعد للتقديم", t["submission"]), ("فتح العروض", t["opening"])], actions, cls)
    ring = (7, "أيام", 70, "work", "متبقٍ 7 أيام على موعد التقديم، والعرض مكتمل 70٪")
    actions = (f'<a class="tz-btn tz-btn-secondary" href="{_tslug(t, "awaiting")}"><i class="bi bi-eye" aria-hidden="true"></i>التفاصيل</a>'
               f'<a class="tz-btn tz-btn-primary" href="{_tslug(t, "financial")}"><i class="bi bi-pencil-square" aria-hidden="true"></i>تابع إعداد العرض</a>')
    progress = '\n                <div class="tz-bar-track" aria-label="اكتمال العرض 70٪"><div class="tz-bar-fill" style="width:70%"></div></div>'
    return _rq2("رقم المناقصة", t["id"], _c("work", "قيد الإعداد"), ("شاركت", t["accepted"]), t["title"], _tslug(t, "financial"),
                t["req"] + " · آخر حفظ اليوم 3:40م", ring, ("الخطوة الحالية", "العرض المالي · 9 من 12 بندًا"), infos,
                [("آخر موعد للتقديم", t["submission"]), ("فتح العروض", t["opening"])], actions, "work", progress)

def tn_row(t):
    """Table row for «بانتظار قرارك» and «قيد إعداد العرض»."""
    if t["stage"] == "awaiting":
        label, cls = t["decide"]
        hrs = 21 if t["id"] == "TN-077" else int(label.split()[0])
        chip = _c({"urgent": "bad", "soon": "wait", "ok": "ok"}[cls], f"{hrs} ساعة")
        return f"""                <tr class="is-{cls}">
                  <td class="is-main"><a class="tz-row-link" href="{_tslug(t, 'awaiting')}">{t["title"]}<span class="tz-row-sub"><span dir="ltr">{t["id"]}</span> · أُسندت {t["sent"]}</span></a></td>
                  <td data-label="الجهة والمنطقة">{t["entity"]}<span class="tz-row-sub">{t["region"]}</span></td>
                  <td data-label="البنود" class="is-num">12</td>
                  <td data-label="آخر موعد للتقديم" class="text-nowrap">{t["submission"]}</td>
                  <td data-label="قرار المشاركة خلال">{chip}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-btn tz-btn-primary tz-btn-sm" href="#join-{t['id']}">شارك</a><a class="tz-act" href="{_tslug(t, 'awaiting')}" aria-label="تفاصيل المناقصة {t['id']}"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""
    return f"""                <tr>
                  <td class="is-main"><a class="tz-row-link" href="{_tslug(t, 'financial')}">{t["title"]}<span class="tz-row-sub"><span dir="ltr">{t["id"]}</span> · شاركت {t["accepted"]}</span></a></td>
                  <td data-label="الجهة والمنطقة">{t["entity"]}<span class="tz-row-sub">{t["region"]}</span></td>
                  <td data-label="اكتمال العرض"><span class="tz-row-prog"><span class="tz-bar-track"><span class="tz-bar-fill" style="width:70%"></span></span><small>العرض المالي · 9 من 12 بندًا</small></span></td>
                  <td data-label="آخر موعد للتقديم" class="text-nowrap">{t["submission"]}</td>
                  <td data-label="متبقٍ">{_c("work", "7 أيام")}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-btn tz-btn-primary tz-btn-sm" href="{_tslug(t, 'financial')}"><i class="bi bi-pencil-square" aria-hidden="true"></i>تابع العرض</a><a class="tz-act" href="{_tslug(t, 'awaiting')}" aria-label="تفاصيل المناقصة {t['id']}"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""

def tn_row_sub(t):
    return f"""                <tr>
                  <td class="is-main"><a class="tz-row-link" href="{_tslug(t, 'submitted')}">{t["title"]}<span class="tz-row-sub">{t["id"]}</span></a></td>
                  <td data-label="الجهة">{t["entity"]}</td>
                  <td data-label="تاريخ التقديم" class="tz-small">{t["submitted_on"]}</td>
                  <td data-label="قيمة العرض" class="is-num">{_money(SQ_TOTAL_ALL)}</td>
                  <td data-label="حالة التقييم">{_c('work', 'قيد التقييم الفني')}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-act" href="{_tslug(t, 'submitted')}" aria-label="متابعة التقييم"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""

def tn_row_arch(t):
    res = {"awarded": _c("ok", "تمت الترسية"), "lost": _c("mute", "لم تتم الترسية"), "declined": _c("bad", "اعتذرت")}[t["stage"]]
    date = t.get("result_on") or t.get("declined_on")
    return f"""                <tr>
                  <td class="is-main"><a class="tz-row-link" href="{_tslug(t, t['stage'])}">{t["title"]}<span class="tz-row-sub">{t["id"]}</span></a></td>
                  <td data-label="الجهة">{t["entity"]}</td>
                  <td data-label="التاريخ" class="tz-small">{date}</td>
                  <td data-label="النتيجة">{res}</td>
                  <td class="tz-acts-cell"><span class="tz-acts"><a class="tz-act" href="{_tslug(t, t['stage'])}" aria-label="عرض التفاصيل"><i class="bi bi-eye" aria-hidden="true"></i></a></span></td>
                </tr>"""

_tn_new = sorted([t for t in TENDERS if t["stage"] == "awaiting"], key=lambda t: {"urgent": 0, "soon": 1, "ok": 2}[t["decide"][1]])
_tn_prep = [t for t in TENDERS if t["stage"] == "preparing"]
_tn_sub = [t for t in TENDERS if t["stage"] == "submitted"]
_tn_arch = [t for t in TENDERS if t["stage"] in ("awarded", "lost", "declined")]

VARIANTS[:] = [v for v in VARIANTS if not (v["out"] == "tenders.html" or v["out"].startswith("tn-"))]
VARIANTS.append({"template": "_tn-list.html", "out": "tenders.html", "vars": {
    "C_NEW": str(len(_tn_new)), "C_PREP": str(len(_tn_prep)), "C_SUB": str(len(_tn_sub)), "C_ARCH": str(len(_tn_arch)),
    "NEW_CARDS": "\n".join(tn_card(t) for t in _tn_new), "PREP_CARDS": "\n".join(tn_card(t) for t in _tn_prep),
    "SUB_ROWS": "\n".join(tn_row_sub(t) for t in _tn_sub), "ARCH_ROWS": "\n".join(tn_row_arch(t) for t in _tn_arch), "DIALOGS": "\n".join(tn_join_dialog(t) for t in _tn_new)}})
for t in TENDERS:
    for st, _ in TN_STATES:
        VARIANTS.append(tn_page(t, st))


# Commission: declare-sale shortcut once the agreement is confirmed (stage 3 reached)
_DECLARE_CARD = """          <section class="tz-panel tz-declare-card mb-3">
            <div class="tz-panel-body">
              <h3 class="tz-h3 mb-1"><i class="bi bi-receipt" aria-hidden="true"></i> أتممت البيع؟</h3>
              <p class="tz-small tz-ink-2 mb-3">صرّح به ليُضاف إلى فاتورة عمولة تسعير لهذا الشهر (1٪ من قيمة البيع). أكملنا لك المنتج والكمية والسعر من الاتفاق.</p>
              <dl class="tz-sum mb-3"><div><dt>قيمة الاتفاق</dt><dd class="tz-num">46,200.00 ر.س</dd></div><div><dt>العمولة المتوقعة</dt><dd class="tz-num">462.00 ر.س</dd></div></dl>
              <a class="tz-btn tz-btn-primary w-100" href="commission-declare.html"><i class="bi bi-check2" aria-hidden="true"></i>صرّح بالبيع</a>
            </div>
          </section>"""
for _v in VARIANTS:
    if _v["out"] == "conversation-24081-s3.html":
        _v["vars"]["ASIDE"] = _DECLARE_CARD + "\n" + _v["vars"]["ASIDE"]
