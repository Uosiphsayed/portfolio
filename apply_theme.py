p = '/workspace/portfolio/index.html'
s = open(p).read()
reps = [
    ("--header-bg:rgba(7,8,10,.78);", "--header-bg:rgba(11,15,22,.82);"),
    ("--card-grad:linear-gradient(180deg,#0e110d,#0a0c09);", "--card-grad:linear-gradient(180deg,#18202c,#101620);"),
    ("--ink:#07080a;", "--ink:#0b0f16;"),
    ("--ink2:#0b0d0b;", "--ink2:#121824;"),
    ("--panel:#0e110d;", "--panel:#161d29;"),
    ("--line:#242a1d;", "--line:#2c3546;"),
    ("--fg:#eceee4;", "--fg:#f3f6fb;"),
    ("--muted:#8f9482;", "--muted:#a3adbf;"),
    ("--chip-fg:#b9bfae;", "--chip-fg:#c5cddb;"),
    ("background:#080a07}", "background:#101620}"),
    ("rgba(6,7,5,.88)", "rgba(11,15,22,.90)"),
]
for a, b in reps:
    assert a in s, a
    s = s.replace(a, b)

# monogram: geometric A -> YE (Y white, E lime), same 40x40 slot
old_svg = """<svg class="mono" viewBox="0 0 40 40" fill="none" aria-hidden="true">
          <path d="M6 34 L20 6 L34 34" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>
          <path d="M13 26 L27 26" stroke="#c9e265" stroke-width="2.2"/>
        </svg>"""
new_svg = """<svg class="mono" viewBox="0 0 40 40" fill="none" aria-hidden="true">
          <text x="12" y="28.5" text-anchor="middle" font-family="ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif" font-size="20" font-weight="800" letter-spacing="-1" fill="currentColor">Y</text>
          <text x="30" y="28.5" text-anchor="middle" font-family="ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif" font-size="20" font-weight="800" letter-spacing="-1" fill="#c9e265">E</text>
        </svg>"""
assert old_svg in s
s = s.replace(old_svg, new_svg)
open(p, 'w').write(s)
print('palette + monogram updated')
