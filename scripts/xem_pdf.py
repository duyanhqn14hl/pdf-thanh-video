"""Xem PDF de chon trang.
  python xem_pdf.py tong <pdf> <thu muc>          thong tin, bang trang thu nho, chu tung trang (chu.txt)
  python xem_pdf.py trang <pdf> <thu muc> 5 28+29  phong to trang can doc (28+29 = hai trang doi)"""
import sys
from pathlib import Path
import pypdfium2 as P
from PIL import Image, ImageDraw
from chung import loi

def ghep(ims):
    W = Image.new("RGB", (sum(i.width for i in ims), max(i.height for i in ims)), "white")
    x = 0
    for i in ims:
        W.paste(i, (x, 0)); x += i.width
    return W

def main():
    if len(sys.argv) < 4: loi(__doc__)
    d = P.PdfDocument(sys.argv[2]); ra = Path(sys.argv[3]); ra.mkdir(parents=True, exist_ok=True); n = len(d)
    if sys.argv[1] == "trang":
        for a in sys.argv[4:]:
            so = [int(x) for x in a.split("+")]
            if min(so) < 1 or max(so) > n: loi(f"Trang {a} nằm ngoài 1-{n}")
            ims = [d[i - 1].render(scale=1000 / d[i - 1].get_height()).to_pil().convert("RGB") for i in so]
            f = ra / f"trang_{a}.jpg"; ghep(ims).save(f, quality=86); print(f)
        return
    chu = [d[i].get_textpage().get_text_range() for i in range(n)]
    co = sum(len(c.strip()) > 5 for c in chu)
    w, h = d[0].get_size()
    print(f"Số trang: {n} | khổ {w:.0f}x{h:.0f} | trang có chữ: {co}/{n}" + ("  → BẢN SCAN, phải đọc bằng ảnh" if co < n * .3 else ""))
    (ra / "chu.txt").write_text("\n".join(f"=== {i + 1} ===\n{c}" for i, c in enumerate(chu)), encoding="utf-8")
    cot, o = (5, (360, 220)) if w > h else (8, (222, 270))
    moi = cot * 5
    for s in range(0, n, moi):
        W = Image.new("RGB", (cot * (o[0] + 8), 5 * (o[1] + 20)), "white"); v = ImageDraw.Draw(W)
        for k, i in enumerate(range(s, min(n, s + moi))):
            im = d[i].render(scale=min(o[0] / d[i].get_width(), o[1] / d[i].get_height())).to_pil().convert("RGB")
            x, y = (k % cot) * (o[0] + 8), (k // cot) * (o[1] + 20)
            W.paste(im, (x, y + 14)); v.text((x + 2, y), str(i + 1), fill="red")
        f = ra / f"bang_{s // moi + 1:02d}.jpg"; W.save(f, quality=80); print(f, f"(trang {s + 1}-{min(n, s + moi)})")
main()
