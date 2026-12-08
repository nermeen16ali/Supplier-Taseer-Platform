"""Themed date picker. The month shown first is static HTML; when the user switches month/year the inline
script redraws the day buttons (a UI widget, no business data). Writes YYYY-MM-DD into the native date input."""
import calendar, datetime

AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
WEEK = ["أحد", "إثنين", "ثلاثاء", "أربعاء", "خميس", "جمعة", "سبت"]  # week starts Sunday
TODAY = datetime.date(2026, 12, 7)
YEARS = range(2024, 2029)

def days_html(y, m, selected):
    cells = []
    for d in calendar.Calendar(firstweekday=6).itermonthdates(y, m):
        if d.month != m:
            cells.append('<span class="tz-dp-day is-out" aria-hidden="true"></span>'); continue
        cls = ["tz-dp-day"] + (["is-on"] if d == selected else []) + (["is-today"] if d == TODAY else [])
        cur = ' aria-current="date"' if d == TODAY else ""
        cells.append(f'<button type="button" class="{" ".join(cls)}" data-date="{d.isoformat()}"{cur} aria-label="{d.day} {AR_MONTHS[m-1]} {y}">{d.day}</button>')
    return "".join(cells)

def date_field(id_, name, label, value, title):
    sel = datetime.date.fromisoformat(value)
    mopts = "".join(f'<option value="{i}"{" selected" if i == sel.month else ""}>{n}</option>' for i, n in enumerate(AR_MONTHS, 1))
    yopts = "".join(f'<option value="{y}"{" selected" if y == sel.year else ""}>{y}</option>' for y in YEARS)
    head = "".join(f'<span class="tz-dp-wd">{w}</span>' for w in WEEK)
    return f'''<div class="tz-dpick" data-dp>
            <label class="d-flex align-items-center gap-2 tz-small tz-muted" for="{id_}">{label}
              <span class="tz-dp-field"><i class="bi bi-calendar3" aria-hidden="true"></i><input class="tz-input" type="date" id="{id_}" name="{name}" value="{value}" aria-haspopup="dialog" aria-expanded="false" aria-controls="{id_}-dp"></span>
            </label>
            <div class="tz-dp-pop" id="{id_}-dp" role="dialog" aria-label="{title}" hidden>
              <div class="tz-dp-head"><i class="bi bi-calendar3" aria-hidden="true"></i>{title}</div>
              <div class="tz-dp-body">
                <div class="tz-dp-nav"><button type="button" class="tz-dp-arrow" data-dp-prev aria-label="الشهر السابق"><i class="bi bi-chevron-right" aria-hidden="true"></i></button><select class="form-select tz-dp-month-sel" aria-label="الشهر" data-dp-month>{mopts}</select><select class="form-select tz-dp-month-sel is-year" aria-label="السنة" data-dp-year>{yopts}</select><button type="button" class="tz-dp-arrow" data-dp-next aria-label="الشهر التالي"><i class="bi bi-chevron-left" aria-hidden="true"></i></button></div>
                <div class="tz-dp-grid"><div class="tz-dp-wds">{head}</div><div class="tz-dp-days" data-dp-days>{days_html(sel.year, sel.month, sel)}</div></div>
              </div>
              <div class="tz-dp-foot"><button type="button" class="tz-btn tz-btn-secondary tz-btn-sm" data-dp-today data-date="{TODAY.isoformat()}">اليوم</button><button type="button" class="tz-btn tz-btn-ghost tz-btn-sm" data-dp-cancel>إلغاء</button></div>
            </div>
          </div>'''

DP_SCRIPT = r"""<script>
/* Date picker: open on field click, change month / year, pick a day. UI only. */
(function () {
  var AR = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  var TODAY = '2026-12-07'; /* BACKEND: server date */
  function iso(y, m, d) { return y + '-' + (m < 10 ? '0' : '') + m + '-' + (d < 10 ? '0' : '') + d; }
  document.querySelectorAll('[data-dp]').forEach(function (dp) {
    var input = dp.querySelector('input'), pop = dp.querySelector('.tz-dp-pop'), days = pop.querySelector('[data-dp-days]'),
        sm = pop.querySelector('[data-dp-month]'), sy = pop.querySelector('[data-dp-year]'),
        prev = pop.querySelector('[data-dp-prev]'), next = pop.querySelector('[data-dp-next]');
    var minY = +sy.options[0].value, maxY = +sy.options[sy.options.length - 1].value;
    function draw(y, m) {
      sm.value = m; sy.value = y;
      prev.disabled = y === minY && m === 1; next.disabled = y === maxY && m === 12;
      var lead = new Date(y, m - 1, 1).getDay(), n = new Date(y, m, 0).getDate();
      days.textContent = '';
      for (var i = 0; i < lead; i++) { var s = document.createElement('span'); s.className = 'tz-dp-day is-out'; days.appendChild(s); }
      for (var d = 1; d <= n; d++) {
        var b = document.createElement('button'), v = iso(y, m, d);
        b.type = 'button'; b.className = 'tz-dp-day'; b.dataset.date = v; b.textContent = d;
        b.setAttribute('aria-label', d + ' ' + AR[m - 1] + ' ' + y);
        if (v === input.value) b.classList.add('is-on');
        if (v === TODAY) { b.classList.add('is-today'); b.setAttribute('aria-current', 'date'); }
        days.appendChild(b);
      }
    }
    function open() {
      var v = (input.value || TODAY).split('-');
      draw(Math.min(maxY, Math.max(minY, +v[0])), +v[1]);
      pop.hidden = false; input.setAttribute('aria-expanded', 'true');
    }
    function close() { pop.hidden = true; input.setAttribute('aria-expanded', 'false'); }
    function step(k) { var m = +sm.value + k, y = +sy.value; if (m < 1) { m = 12; y--; } if (m > 12) { m = 1; y++; } draw(y, m); }
    input.addEventListener('click', function (e) { e.preventDefault(); open(); });
    input.addEventListener('keydown', function (e) { if (e.key === 'ArrowDown' && e.altKey) open(); if (e.key === 'Escape') close(); });
    sm.addEventListener('change', function () { draw(+sy.value, +sm.value); });
    sy.addEventListener('change', function () { draw(+sy.value, +sm.value); });
    pop.addEventListener('click', function (e) {
      var t = e.target.closest('button'); if (!t) return;
      if (t === prev) step(-1); else if (t === next) step(1);
      else if (t.hasAttribute('data-dp-cancel')) { close(); input.focus(); }
      else if (t.dataset.date) { input.value = t.dataset.date; input.dispatchEvent(new Event('change', { bubbles: true })); close(); input.focus(); }
    });
    pop.addEventListener('keydown', function (e) { if (e.key === 'Escape') { close(); input.focus(); } });
    document.addEventListener('click', function (e) { if (!dp.contains(e.target)) close(); });
  });
})();
</script>"""
