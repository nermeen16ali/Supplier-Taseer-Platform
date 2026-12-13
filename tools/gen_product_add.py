"""Manual product add as a 4-step flow: product-add.html (1) … product-add-4.html (review).
Run before build.py. Section markup is taken from the original single-page form."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
# the original single-page form is kept as the source of the section markup
orig = (ROOT / "tools/_product-add.orig.html").read_text()

def sec(title):
    i = orig.index(f'<h2 class="tz-h2">{title}</h2>')
    a = orig.rindex('<section class="tz-form-section">', 0, i)
    b = orig.index('</section>', i) + len('</section>')
    return "        " + orig[a:b]

methods = orig[orig.index('      <nav class="tz-methods"'):orig.index('</nav>') + 6]
images, basic, price, cover, desc, tech = (sec(t) for t in ("صور المنتج", "المعلومات الأساسية", "السعر والمخزون", "مناطق التغطية", "وصف المنتج", "المعلومات الفنية"))
# step 1 shows a clean, valid state (the error demo stays on the review page's "missing" hint instead)
basic = basic.replace(' tz-invalid', '').replace(' aria-describedby="p-name-ar-err" aria-invalid="true">', ' value="كابل نحاس 4×16 مم² XLPE">')
basic = re.sub(r'\s*<div class="tz-error-text" id="p-name-ar-err">.*?</div>', '', basic)

STEPS = [("المعلومات الأساسية", "product-add.html"), ("الصور والوصف", "product-add-2.html"),
         ("السعر والتغطية", "product-add-3.html"), ("المراجعة والنشر", "product-add-4.html")]

def stepper(n):
    out = ['          <div class="tz-wiz-head">',
           f'            <p class="tz-wiz-count">الخطوة {n} من {len(STEPS)}</p>',
           '            <ol class="tz-steps tz-wiz-steps" aria-label="خطوات إضافة المنتج">']
    for i, (t, h) in enumerate(STEPS, 1):
        if i < n:
            out.append(f'              <li class="is-done"><a href="{h}">{t}<span class="visually-hidden"> (مكتملة، عدّلها)</span></a></li>')
        elif i == n:
            out.append(f'              <li class="is-current" aria-current="step"><span>{t}</span></li>')
        else:
            out.append(f'              <li><span>{t}</span></li>')
    out += ['            </ol>', '          </div>']
    return "\n".join(out)

def foot(n):
    prev = f'<a class="tz-btn tz-btn-secondary" href="{STEPS[n-2][1]}"><i class="bi bi-arrow-right" aria-hidden="true"></i>السابق</a>' if n > 1 else '<a class="tz-btn tz-btn-secondary" href="products.html"><i class="bi bi-x-lg" aria-hidden="true"></i>إلغاء</a>'
    if n < len(STEPS):
        nxt = f'<button class="tz-btn tz-btn-primary" type="submit">التالي: {STEPS[n][0]}<i class="bi bi-arrow-left" aria-hidden="true"></i></button>'
    else:
        nxt = '<button class="tz-btn tz-btn-primary" type="submit"><i class="bi bi-check2" aria-hidden="true"></i>انشر المنتج</button>'
    return f'''        <div class="tz-panel-foot tz-wiz-foot">
          {nxt}
          {prev}
          <button class="tz-btn tz-btn-ghost tz-wiz-draft" type="submit" name="save_draft" value="1" formnovalidate><i class="bi bi-cloud-arrow-down" aria-hidden="true"></i>احفظ كمسودة</button>
        </div>'''

def head(n):
    crumbs = '[["منتجاتي", "products.html"], ["إضافة منتج", "product-add.html"]]' if n == 1 else f'[["منتجاتي", "products.html"], ["إضافة منتج", "product-add.html"], ["{STEPS[n-1][0]}", "{STEPS[n-1][1]}"]]'
    sub = ('اختر طريقة الإضافة الأنسب لك. إن كان المنتج موجودًا في كتالوج المنصة فاختره بدل إنشائه من جديد.' if n == 1
           else 'إدخال يدوي · تُحفظ بياناتك عند الانتقال بين الخطوات، ويمكنك العودة لأي خطوة مكتملة.')
    h = f'''<!--META {{"title": "إضافة منتج · {STEPS[n-1][0]}", "nav": "products", "crumbs": {crumbs}}}-->
      <div class="tz-page-head">
        <div>
          <h1 class="tz-h1">إضافة منتج</h1>
          <p>{sub}</p>
        </div>
{'' if n == 1 else '        <a class="tz-btn tz-btn-secondary tz-btn-sm" href="product-add.html#methods"><i class="bi bi-arrow-repeat" aria-hidden="true"></i>غيّر طريقة الإضافة</a>'}
      </div>
'''
    if n == 1:
        h += "\n" + methods.replace('<nav class="tz-methods"', '<nav class="tz-methods" id="methods"') + "\n"
    return h

def page(n, body):
    action = STEPS[n][1] if n < len(STEPS) else "products.html"
    return head(n) + f'''
      <!-- BACKEND: each step posts and validates its own fields, then redirects to the next step. «احفظ كمسودة» saves without validation. -->
      <form class="tz-panel tz-wiz" action="{action}" method="get"{' enctype="multipart/form-data"' if n == 2 else ''} novalidate>
{stepper(n)}
{body}
{foot(n)}
      </form>
'''

tech_desc = tech.replace('<h2 class="tz-h2">المعلومات الفنية</h2>', '<h2 class="tz-h2">المعلومات الفنية <span class="tz-opt">اختياري</span></h2>')

# «منتج وطني؟» — three options. National product number + manufacturer are required only for «نعم» (CSS :has show/hide).
# BACKEND: validate p-nat-no / p-nat-fac only when nat=yes; a verified number makes it «منتج وطني موثّق».
NATIONAL = """        <section class="tz-form-section tz-nat">
          <header><h2 class="tz-h2">المنتج الوطني</h2><p>يساعد العملاء والمقاولين على تمييز المنتجات الوطنية، خصوصًا في المشاريع الحكومية.</p></header>
          <fieldset class="mb-3">
            <legend class="form-label">منتج وطني؟<span class="tz-req">*</span></legend>
            <div class="tz-choice3">
              <label class="tz-perm" for="nat-yes"><input class="form-check-input" type="radio" name="nat" id="nat-yes" value="yes" checked required><span><b><i class="bi bi-patch-check" aria-hidden="true"></i> نعم</b><small>مصنوع في السعودية وله رقم منتج وطني</small></span></label>
              <label class="tz-perm" for="nat-no"><input class="form-check-input" type="radio" name="nat" id="nat-no" value="no" required><span><b><i class="bi bi-globe2" aria-hidden="true"></i> لا (مستورد)</b><small>مصنوع خارج السعودية</small></span></label>
              <label class="tz-perm" for="nat-unk"><input class="form-check-input" type="radio" name="nat" id="nat-unk" value="unknown" required><span><b><i class="bi bi-question-circle" aria-hidden="true"></i> غير محدد</b><small>يمكنك تحديثه لاحقًا</small></span></label>
            </div>
          </fieldset>
          <div class="tz-nat-fields row g-3">
            <div class="col-md-6">
              <label class="form-label" for="p-nat-no">رقم المنتج الوطني<span class="tz-req">*</span></label>
              <input class="form-control tz-ltr" id="p-nat-no" name="national_no" dir="ltr" value="NP-0071-4416" placeholder="مثال: NP-0071-4416" aria-describedby="p-nat-no-h">
              <div class="form-text" id="p-nat-no-h">كما يظهر في منصة المحتوى المحلي. نتحقق منه قبل أن يظهر المنتج «منتجًا وطنيًا موثّقًا».</div>
            </div>
            <div class="col-md-6">
              <label class="form-label" for="p-nat-fac">المصنع المنتج<span class="tz-req">*</span></label>
              <select class="form-select" id="p-nat-fac" name="national_factory"><option value="">اختر المصنع</option><option>مصنع الرياض للكابلات</option><option>مصنع الشرق للوحات الكهربائية</option><option>الخليج للصناعات الكهربائية</option><option>مصنع آخر…</option></select>
              <div class="form-text">للموزع أو الوكيل: المصانع التي تمثّلها من «ملف المنشأة».</div>
            </div>
          </div>
        </section>"""
NATIONAL = NATIONAL.replace("<option>مصنع الرياض للكابلات</option>", "<option selected>مصنع الرياض للكابلات</option>", 1)

pages = {
    1: basic + "\n\n" + NATIONAL + "\n\n" + tech_desc,
    2: images + "\n\n" + desc,
    3: price + "\n\n" + cover,
}

REVIEW = '''        <section class="tz-form-section">
          <div class="tz-notice tz-notice-ok mb-3" role="status"><i class="bi bi-check2-circle" aria-hidden="true"></i><div>كل الحقول المطلوبة مكتملة. راجع البيانات كما ستظهر للعملاء ثم انشر المنتج.</div></div>

          <article class="tz-review">
            <header><h3>المعلومات الأساسية</h3><a class="tz-btn tz-btn-secondary tz-btn-sm" href="product-add.html"><i class="bi bi-pencil" aria-hidden="true"></i>تعديل</a></header>
            <dl class="tz-dl">
              <dt>اسم المنتج</dt><dd>كابل نحاس 4×16 مم² XLPE<br><span class="tz-muted" dir="ltr">Copper cable 4×16 mm² XLPE</span></dd>
              <dt>القطاع والفئة</dt><dd>الكهرباء · كابلات وأسلاك</dd>
              <dt>العلامة والمنشأ</dt><dd>الفنار · السعودية</dd>
              <dt>منتج وطني</dt><dd><span class="tz-chip tz-chip-ok">نعم</span> رقم المنتج الوطني <span dir="ltr">NP-0071-4416</span> · مصنع الرياض للكابلات<br><span class="tz-muted tz-small">يظهر «منتجًا وطنيًا موثّقًا» بعد التحقق من الرقم.</span></dd>
              <dt>المواصفة القياسية</dt><dd><span dir="ltr">IEC 60502-1</span></dd>
              <dt>رمز المنتج لديك</dt><dd class="tz-muted">لم يُضف</dd>
            </dl>
          </article>

          <article class="tz-review">
            <header><h3>الصور والوصف</h3><a class="tz-btn tz-btn-secondary tz-btn-sm" href="product-add-2.html"><i class="bi bi-pencil" aria-hidden="true"></i>تعديل</a></header>
            <ul class="tz-review-imgs" aria-label="صور المنتج">
              <li class="is-main"><img src="assets/img/products/product-example-thumb.jpg" alt="الصورة الرئيسية" width="88" height="88"></li>
              <li><img src="assets/img/products/product-example-thumb.jpg" alt="الصورة 2" width="88" height="88" style="object-position:20% 60%;transform:scale(1.35)"></li>
              <li><img src="assets/img/products/product-example-thumb.jpg" alt="الصورة 3" width="88" height="88" style="object-position:75% 40%;transform:scale(1.6)"></li>
            </ul>
            <p class="tz-small mb-0">كابل نحاس رباعي الأقطاب مقطع 16 مم²، عزل XLPE وغلاف PVC، مناسب للتمديدات الأرضية والهوائية حتى 1 كيلوفولت.</p>
          </article>

          <article class="tz-review">
            <header><h3>السعر والتغطية</h3><a class="tz-btn tz-btn-secondary tz-btn-sm" href="product-add-3.html"><i class="bi bi-pencil" aria-hidden="true"></i>تعديل</a></header>
            <dl class="tz-dl">
              <dt>سعر الوحدة</dt><dd><b>38.50 ر.س</b> لكل متر طولي</dd>
              <dt>المخزون</dt><dd>12,500 متر طولي</dd>
              <dt>مناطق التغطية</dt><dd>الرياض، القصيم، المنطقة الشرقية</dd>
            </dl>
          </article>
        </section>

        <section class="tz-form-section">
          <div class="tz-switch-box">
            <div class="form-check form-switch tz-switch-row"><input class="form-check-input" type="checkbox" role="switch" id="p-active" name="active" checked aria-describedby="p-active-h"><label class="form-check-label" for="p-active">انشر المنتج نشطًا ليستقبل طلبات التسعير فورًا</label></div>
            <p class="form-text m-0" id="p-active-h">إن أوقفته يُحفظ في «منتجاتي» دون أن يظهر للعملاء، ويمكنك تفعيله لاحقًا.</p>
          </div>
        </section>'''
pages[4] = REVIEW

names = {1: "product-add.html", 2: "product-add-2.html", 3: "product-add-3.html", 4: "product-add-4.html"}
for n, body in pages.items():
    (ROOT / "src/pages" / names[n]).write_text(page(n, body))
print("product-add: 4 steps written")
