"""Verifica il pacchetto e la sintassi dello script (se Node è installato)."""
from pathlib import Path
import re, shutil, tempfile, subprocess
p = Path(__file__).resolve().parents[1]
html = (p / "web/index.html").read_text(encoding="utf-8")
script = re.search(r"<script>(.*?)</script>", html, re.S)
assert script and len(script.group(1)) > 10000
for expected in ("numRaw", "mayiRaw", "ageZone", "anchor", "healthDay", "addEvent", "drawRare", "loadFile", "save"):
    assert f'id="{expected}"' in html, expected
if shutil.which("node"):
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "script.js"
        path.write_text(script.group(1), encoding="utf-8")
        subprocess.run(["node", "--check", str(path)], check=True)
print("PsyMa: controlli del pacchetto e della sintassi superati.")
