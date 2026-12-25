"""Phan dung chung: cau hinh, tim chuong trinh, chay lenh."""
import json, os, shutil, subprocess, sys
from pathlib import Path
for s in (sys.stdout, sys.stderr):
    s.reconfigure(encoding="utf-8")
GOC = Path(__file__).resolve().parent.parent

def cau_hinh():
    f = GOC / "cau_hinh.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}

def loi(msg):
    print("LỖI:", msg)
    sys.exit(1)

def chay(lenh, **k):
    """Chay lenh, in loi that khi hong thay vi nuot mat."""
    r = subprocess.run([str(x) for x in lenh], capture_output=True, text=True, encoding="utf-8", errors="replace", **k)
    if r.returncode:
        loi(f"{lenh[0]} hỏng (mã {r.returncode}):\n{(r.stderr or r.stdout)[-1500:]}")
    return r.stdout

def npx(*a):
    exe = shutil.which("npx.cmd") or shutil.which("npx") or loi("Chưa có Node.js (npx).")
    return [exe, *map(str, a)]

def tim_calibre():
    ung = [cau_hinh().get("calibre"), shutil.which("ebook-convert"), r"C:\Program Files\Calibre2\ebook-convert.exe",
           r"C:\Program Files (x86)\Calibre2\ebook-convert.exe", *[f"{o}:\\Calibre\\ebook-convert.exe" for o in "CDEF"]]
    return next((c for c in ung if c and os.path.isfile(c)), None)

def doc_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))
