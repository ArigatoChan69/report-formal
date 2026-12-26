from pathlib import Path
import hashlib, zipfile

out = Path("output")
archive = out / "PROJECT_ATLAS_Source_Code.zip"
with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
    for pattern in [
        "*.py",
        "*.sh",
        "requirements.txt",
        "README.md",
        "content/*.txt",
        "data/raw/*",
        "research/*.md",
        "data/processed/*",
        "assets/*.svg",
        "assets/*.png",
        "previews/contact*.png",
        "logs/office.log",
        "logs/pdf*.txt",
    ]:
        for p in sorted(Path(".").glob(pattern)):
            z.write(p, "PROJECT_ATLAS/" + str(p))
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
files = sorted(
    p
    for p in out.iterdir()
    if p.name != "SHA256SUMS.txt" and not p.name.startswith(".")
)
assert len(files) == 10 and all(p.stat().st_size for p in files)
(out / "SHA256SUMS.txt").write_text(
    "".join(
        hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n" for p in files
    )
)
print("Total bytes", sum(p.stat().st_size for p in out.iterdir()))
