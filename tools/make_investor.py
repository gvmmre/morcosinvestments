"""Make the investor-only copy of the private Morcos Investor Portal page."""
import re, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep(re.search(r'      <label class="ctl" for="role-select">Signed in as <select id="role-select">.*?</select></label>\n', s, re.S).group(0), '')
rep('try { db = JSON.parse(localStorage.getItem(KEY)); } catch (e) { db = null; }\nif (!db || !db.projects) db = seed();', 'db = seed();')
rep('investor: { tabs: [["bonds", "My bonds", "Bonds"], ["build",', 'investor: { tabs: [["build",')
rep('bar: "<strong>Investor view.</strong> Read-only. Each investor sees their own bond loans, construction progress, the contractor checks, every deal document, and all money in and out." }',
    'bar: "<strong>Investor portal.</strong> Read-only. Construction progress, contractor checks, unit sales and commissions, deal documents, and all money in and out." }')
rep('let ui = { role: "investor", tab: "bonds",', 'let ui = { role: "investor", tab: "build",')
rep('`<span>${role.bar}</span><span class="muted">Demo: switch roles with “Signed in as”.</span>`', '`<span>${role.bar}</span><span class="muted">Confidential. For investors in Morcos Investments projects only.</span>`')
rep('<div class="foot"><span>Prototype. Uploads keep the file name only, and changes stay in this browser.</span><button class="linkish" id="reset">Reset to the starting data</button></div>', '<div class="foot"><span>Updated by Morcos Investments. Documents are available on request.</span></div>')
rep('$("#role-select").value = ui.role;', '')
# buyers as initials, no OneDrive links
for m in set(re.findall(r'buyer: "([^"]+)"', s)):
    ini = " ".join(w[0] + "." for w in m.split())
    s = s.replace(f'buyer: "{m}"', f'buyer: "{ini}"')
s = s.replace('url: OD + path,', 'url: null,').replace('url: OD + cp,', 'url: null,')
open(out, 'w', encoding='utf-8').write(s)
print('ok')
