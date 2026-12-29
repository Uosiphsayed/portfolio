p = '/workspace/portfolio/index.html'
s = open(p).read()
old = """  <svg class="mono" viewBox="0 0 40 40" fill="none" aria-hidden="true">
    <path d="M6 34 L20 6 L34 34" stroke="#c9e265" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M13 26 L27 26" stroke="#eceee4" stroke-width="2.2"/>
  </svg>"""
new = """  <svg class="mono" viewBox="0 0 40 40" fill="none" aria-hidden="true">
    <text x="12" y="28.5" text-anchor="middle" font-family="ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif" font-size="20" font-weight="800" letter-spacing="-1" fill="#eceee4">Y</text>
    <text x="30" y="28.5" text-anchor="middle" font-family="ui-sans-serif,system-ui,-apple-system,'Segoe UI',sans-serif" font-size="20" font-weight="800" letter-spacing="-1" fill="#c9e265">E</text>
  </svg>"""
assert old in s
s = s.replace(old, new)
open(p, 'w').write(s)

mono = """<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 40 40">
<rect width="40" height="40" fill="#0b0f16"/>
<text x="12" y="28.5" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="20" font-weight="800" letter-spacing="-1" fill="#f3f6fb">Y</text>
<text x="30" y="28.5" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="20" font-weight="800" letter-spacing="-1" fill="#c9e265">E</text>
</svg>"""
open('/workspace/portfolio/mono_preview.svg', 'w').write(mono)
print('curtain updated + preview written')
