"""Supplier type + local content block, shared by registration (register.html) and profile step 1.

Rules (client, Dec 2026):
- نوع المورد is required: مصنع / موزع أو وكيل.
- «هل عندك منتجات وطنية بشهادة محتوى محلي؟» نعم / لا.
  لا  → nothing about local content is shown.
  نعم → factory: certificate fields; distributor/agent: pick the factories it represents.
- Every certificate field is optional at registration and never blocks account activation;
  the supplier can fill it now or later from ملف المنشأة.
Show/hide is CSS-only (:has on .tz-stype). BACKEND: ignore hidden fields when نعم isn't chosen.
"""

FACTORIES = [
    "مصنع الشرق للوحات الكهربائية",
    "الخليج للصناعات الكهربائية",
    "مصنع الرياض للكابلات",
    "الوطنية لأنظمة الإنارة",
]


def _radio(name, id_, icon, title, sub, checked=False, required=False):
    return (
        f'<label class="tz-perm" for="{id_}"><input class="form-check-input" type="radio" name="{name}" id="{id_}"'
        f"{' checked' if checked else ''}{' required' if required else ''}>"
        f'<span><b><i class="bi {icon}" aria-hidden="true"></i> {title}</b>{f"<small>{sub}</small>" if sub else ""}</span></label>'
    )


def block(p, stype=None, lc=None, picked=(), cert=None, compact=False):
    """p: id prefix. stype: 'fac' | 'dist' | None. lc: 'yes' | 'no' | None. picked: factories (distributor)."""
    cert = cert or {}
    opt = '<span class="tz-opt">اختياري</span>'
    fac_opts = "".join(f"<option>{x}</option>" for x in FACTORIES if x not in picked)
    chips = "".join(
        f'<li><span>{x}</span><button type="button" aria-label="إزالة {x}"><i class="bi bi-x" aria-hidden="true"></i></button></li>'
        for x in picked
    )
    chips_html = (
        f'<ul class="tz-fac-chips" aria-label="المصانع المختارة">{chips}</ul>'
        if picked
        else ""
    )
    lab = "form-label"
    return f"""<div class="tz-stype{" is-compact" if compact else ""}">
  <fieldset class="mb-3">
    <legend class="{lab}">نوع المورد<span class="tz-req">*</span></legend>
    <div class="tz-choice2">
      {_radio(p + "type", p + "st-fac", "bi-building-gear", "مصنع", "تصنّع المنتجات التي تبيعها", stype == "fac", True)}
      {_radio(p + "type", p + "st-dist", "bi-truck", "موزع أو وكيل", "تورّد منتجات مصانع أخرى", stype == "dist", True)}
    </div>
  </fieldset>
  <fieldset class="mb-3">
    <legend class="{lab}">هل عندك منتجات وطنية بشهادة محتوى محلي؟<span class="tz-req">*</span></legend>
    <div class="tz-choice2 is-inline">
      {_radio(p + "lc", p + "lc-yes", "bi-patch-check", "نعم", "", lc == "yes", True)}
      {_radio(p + "lc", p + "lc-no", "bi-dash-circle", "لا", "", lc == "no", True)}
    </div>
  </fieldset>
  <div class="tz-lc-box">
    <p class="tz-lc-note"><i class="bi bi-clock-history" aria-hidden="true"></i><span><b>اختياري الآن.</b> عبّئها الآن أو لاحقًا من «ملف المنشأة»، ولا تؤخر تفعيل حسابك.</span></p>
    <p class="tz-lc-pick"><i class="bi bi-arrow-up" aria-hidden="true"></i>اختر نوع المورد أولًا لنعرض لك الحقول المناسبة.</p>
    <div class="tz-lc-fac">
      <div class="row g-3">
        <div class="col-md-6"><label class="{lab}" for="{p}lc-num">رقم شهادة المحتوى المحلي{opt}</label><input class="form-control tz-ltr" id="{p}lc-num" dir="ltr" placeholder="مثال: LC-2026-01458"{f' value="{cert["no"]}"' if cert.get("no") else ""}></div>
        <div class="col-md-6"><label class="{lab}" for="{p}lc-exp">تاريخ انتهاء الشهادة{opt}</label><input class="form-control tz-ltr" id="{p}lc-exp" type="text" inputmode="numeric" dir="ltr" placeholder="مثال: 31/12/2027"{f' value="{cert["exp"]}"' if cert.get("exp") else ""}></div>
        <div class="col-md-6"><label class="{lab}" for="{p}lc-pct">نسبة المحتوى المحلي{opt}</label><div class="input-group tz-suffix"><input class="form-control tz-ltr" id="{p}lc-pct" type="number" min="0" max="100" dir="ltr" placeholder="0"{f' value="{cert["pct"]}"' if cert.get("pct") else ""}><span class="input-group-text">٪</span></div></div>
        <div class="col-md-6"><span class="{lab} d-block">ملف الشهادة (PDF){opt}</span><label class="tz-comp-file" for="{p}lc-file"><i class="bi bi-paperclip" aria-hidden="true"></i>أرفق الشهادة<input class="visually-hidden" type="file" id="{p}lc-file" accept=".pdf"></label></div>
      </div>
    </div>
    <div class="tz-lc-dist">
      <label class="{lab}" for="{p}lc-fac">المصانع التي تمثّلها{opt}</label>
      <div class="tz-fac-add"><select class="form-select" id="{p}lc-fac"><option value="">ابحث عن مصنع وطني مسجّل في منصة المحتوى المحلي</option>{fac_opts}</select><button class="tz-btn tz-btn-secondary" type="button"><i class="bi bi-plus-lg" aria-hidden="true"></i>أضف</button></div>
      {chips_html}
      <div class="mt-3"><span class="{lab} d-block">خطاب الوكالة أو التفويض (PDF){opt}</span><label class="tz-comp-file" for="{p}lc-auth"><i class="bi bi-paperclip" aria-hidden="true"></i>أرفق الخطاب<input class="visually-hidden" type="file" id="{p}lc-auth" accept=".pdf"></label></div>
    </div>
  </div>
</div>"""


CSS = """
/* 67. Supplier type + local content (registration, profile). Show/hide with :has, no JS. */
.tz-choice2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .6rem; }
.tz-choice2.is-inline { grid-template-columns: repeat(2, minmax(0, 160px)); }
.tz-choice2 .tz-perm b .bi { color: var(--tz-primary); margin-inline-end: .2rem; }
.tz-stype fieldset legend { float: none; width: auto; margin-bottom: .45rem; }
.tz-lc-box { display: none; padding: 1rem; border-radius: 12px; background: var(--tz-primary-50); border: 1px solid var(--tz-primary-100); margin-bottom: 1rem; }
.tz-stype:has(input[id$="lc-yes"]:checked) .tz-lc-box { display: block; }
.tz-lc-note { display: flex; gap: .5rem; align-items: flex-start; margin: 0 0 .85rem; font-size: .84rem; color: var(--tz-ink-2, var(--tz-ink)); line-height: 1.6; }
.tz-lc-note .bi { color: var(--tz-primary); margin-top: .2rem; }
.tz-lc-pick { margin: 0; font-size: .84rem; color: var(--tz-muted); display: flex; gap: .4rem; align-items: center; }
.tz-lc-fac, .tz-lc-dist { display: none; }
.tz-stype:has(input[id$="st-fac"]:checked) .tz-lc-fac,
.tz-stype:has(input[id$="st-dist"]:checked) .tz-lc-dist { display: block; }
.tz-stype:has(input[id$="st-fac"]:checked) .tz-lc-pick,
.tz-stype:has(input[id$="st-dist"]:checked) .tz-lc-pick { display: none; }
.tz-lc-box .tz-comp-file { background: #fff; }
.tz-fac-add { display: flex; gap: .5rem; }
.tz-fac-add .form-select { flex: 1; min-width: 0; }
.tz-fac-chips { list-style: none; margin: .6rem 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: .4rem; }
.tz-fac-chips li { display: inline-flex; align-items: center; gap: .35rem; padding: .3rem .4rem .3rem .75rem; border-radius: 999px; background: #fff; border: 1px solid var(--tz-primary-100); font-size: .84rem; }
.tz-fac-chips button { border: 0; background: transparent; padding: 0; width: 22px; height: 22px; border-radius: 50%; display: inline-grid; place-items: center; color: var(--tz-muted); }
.tz-fac-chips button:hover { background: var(--tz-danger-soft); color: var(--tz-danger-fg); }
@media (max-width: 575.98px) { .tz-choice2, .tz-choice2.is-inline { grid-template-columns: 1fr 1fr; } }
"""
