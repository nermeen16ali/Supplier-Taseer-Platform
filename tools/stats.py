"""Shared key-figure strip: icon + label, odometer value, note. Used by every stats row in the platform."""
import re

def odo(val, cls="tz-ledger-value"):
    """Wrap a figure so each digit can roll (see .tz-odo in taseer.css and assets/js/odometer.js)."""
    plain = re.sub(r"<[^>]+>", "", val)
    parts, i = [], 0
    for ch in plain:
        if ch.isdigit():
            strip = "".join(f"<span>{n}</span>" for n in range(10))
            parts.append(f'<span class="tz-odo-d" style="--d:{ch};--i:{i}"><span class="tz-odo-strip">{strip}</span></span>')
            i += 1
        else:
            parts.append(f'<span class="tz-odo-s">{ch}</span>')
    return f'<div class="{cls} tz-odo" role="text" aria-label="{plain}"><span aria-hidden="true" class="tz-odo-in">{"".join(parts)}</span></div>'

def ledger(cells, label="ملخص", cls="mb-4"):
    """cells: [(icon, label, value, note_html)]"""
    out = [f'      <section class="tz-ledger {cls}" aria-label="{label}">']
    for icon, lab, val, note in cells:
        out.append(f'''        <div class="tz-ledger-cell">
          <span class="tz-ledger-label"><i class="bi {icon}" aria-hidden="true"></i>{lab}</span>
          {odo(val)}
          <span class="tz-ledger-note">{note}</span>
        </div>''')
    out.append("      </section>")
    return "\n".join(out)
