p = '/workspace/portfolio/index.html'
s = open(p).read()
reps = [
    ("--ink:#0b0f16;", "--ink:#101725;"),
    ("--ink2:#121824;", "--ink2:#161f2e;"),
    ("--panel:#161d29;", "--panel:#1b2434;"),
    ("--line:#2c3546;", "--line:#313c50;"),
    ("--card-grad:linear-gradient(180deg,#18202c,#101620);", "--card-grad:linear-gradient(180deg,#1d2636,#141c29);"),
    ("--header-bg:rgba(11,15,22,.82);", "--header-bg:rgba(16,23,37,.85);"),
    ("background:#101620}", "background:#141c29}"),
    ("rgba(11,15,22,.90)", "rgba(16,23,37,.90)"),
    ("rgba(201,226,101,.09)", "rgba(201,226,101,.12)"),
    ("rgba(201,226,101,.05), transparent 60%),\n      radial-gradient(40vw 40vw at 50% 108%, rgba(201,226,101,.05)",
     "rgba(201,226,101,.07), transparent 60%),\n      radial-gradient(40vw 40vw at 50% 108%, rgba(201,226,101,.06)"),
]
for a, b in reps:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w').write(s)
print('lifted further')
