"""Maakt de pdf van de checklist voor installatiebedrijven (checklist-werkbon-naar-factuur.pdf).

De punten staan op één plek: CHECKLIST in bouw_nieuw.py. Draaien vanuit de sitemap:
    python3 gereedschap/maak-checklist-pdf.py
Vraagt Google Chrome (headless).
"""
import html
import os
import subprocess
import sys
import tempfile

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HIER)
from bouw_nieuw import CHECKLIST, MAIL, TEL, DOMEIN  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
UIT = os.path.join(HIER, "checklist-werkbon-naar-factuur.pdf")

blokken = ""
nummer = 0
for kop, punten in CHECKLIST:
    regels = ""
    for p in punten:
        nummer += 1
        regels += f'<li><span class="vak"></span><span>{html.escape(p)}</span></li>'
    blokken += f"<section><h2>{html.escape(kop)}</h2><ul>{regels}</ul></section>"

font = "file://" + os.path.join(HIER, "archivo.woff2")
doc = f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Checklist van werkbon naar factuur</title>
<style>
@font-face{{font-family:Archivo;src:url("{font}") format("woff2");font-weight:100 900;font-display:block}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#06070C;color:#EEF1F8;font-family:Archivo,system-ui,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.vel{{padding:14mm 16mm;height:297mm;display:flex;flex-direction:column}}
.label{{font-family:ui-monospace,Menlo,monospace;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#25D8C4}}
h1{{font-size:30px;line-height:1.12;letter-spacing:-.02em;margin:4mm 0 3mm}}
.streep{{height:4px;width:70px;border-radius:2px;background:linear-gradient(115deg,#3D6DFF,#5B8CFF 42%,#25D8C4);margin:0 0 5mm}}
p{{font-size:12.5px;line-height:1.55;color:#8D95AA;margin:0 0 5mm}}
section{{background:#0E1119;border:1px solid #1A2030;border-radius:12px;padding:5mm 6mm;margin-bottom:4mm}}
h2{{font-size:14.5px;margin:0 0 3mm}}
ul{{list-style:none;margin:0;padding:0}}
li{{display:flex;gap:10px;font-size:12.3px;line-height:1.5;margin-bottom:2.4mm}}
li:last-child{{margin-bottom:0}}
.vak{{flex:0 0 auto;width:13px;height:13px;border:1.5px solid #6B92FF;border-radius:3px;margin-top:2px}}
.voet{{margin-top:auto;font-size:11px;color:#8D95AA;border-top:1px solid #28304A;padding-top:4mm}}
</style></head><body><div class="vel">
<div class="label">Complete AI · voor installatiebedrijven</div>
<h1>Van werkbon naar betaalde factuur</h1>
<div class="streep"></div>
<p>Zet een kruisje bij wat bij u al goed gaat. Wat openblijft, is een goede plek om te beginnen. Loop de lijst gerust samen met uw monteurs na.</p>
{blokken}
<div class="voet">Vragen of eens samen naar uw werkwijze kijken? {html.escape(TEL)} · {html.escape(MAIL)} · {html.escape(DOMEIN.replace("https://", ""))}</div>
</div></body></html>"""

with tempfile.TemporaryDirectory() as map_:
    bron = os.path.join(map_, "checklist.html")
    with open(bron, "w", encoding="utf-8") as f:
        f.write(doc)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={UIT}", "file://" + bron], check=True, capture_output=True, timeout=120)
print("geschreven:", UIT, os.path.getsize(UIT), "bytes")
