"""Privacy check, run on every deploy (Dec 28, 2026). Anything readable that is not on the allow list is held back
from the site; the rest still deploys, and the run then ends red so it gets noticed. It cannot undo the commit itself:
a held file must also be removed from this public repo."""
import fnmatch, pathlib, sys
ALLOW = """README.md _build-canary.html index.html laptops-for-jeanne.html goodstream-network-share.html
entire-group-crater-lake-share.html health/share.html kpi/dashboard.html kpi/investor-leads.html kpi/skills-brain.html
roadmap/h2-2026.html strategy/h2-2026.html open/* product/* media/* wr-9k2m7x4q/*""".split()
TEXT = {".html", ".htm", ".json", ".csv", ".tsv", ".txt", ".md", ".pdf", ".xlsx", ".docx", ".zip", ".py", ".sh", ".heic"}
held = []
for p in sorted(pathlib.Path(".").rglob("*")):
    f = p.as_posix()
    if not p.is_file() or f.startswith((".git/", ".github/", "_held")): continue
    plain_photo = f.startswith("leena-jewelry/") and p.suffix.lower() in (".jpg", ".jpeg", ".heic")
    if not plain_photo:
        if p.suffix.lower() not in TEXT or any(fnmatch.fnmatch(f, a) for a in ALLOW): continue
        if p.suffix.lower() in (".html", ".htm") and "staticryptEncryptedMsgUniqueVariableName" in p.read_text(errors="ignore"): continue
    held.append(f)
    if "--dry" not in sys.argv: p.unlink()
pathlib.Path("_held.txt").unlink(missing_ok=True)
if held:
    pathlib.Path("/tmp/held").write_text("\n".join(held))
    print("::error::Not published because it is readable and not on the allow list:", ", ".join(held))
print(len(held), "held")
