"""Xuat trang do net cao vao du an video.  python cat_trang.py <pdf> <du an> bia=1 nao=28+29 ...
Moi anh cao 900 don vi trang (xem trang.json); moi toa do trong noi-dung.json tinh theo don vi nay."""
import json, sys
from pathlib import Path
import pypdfium2 as P
from PIL import Image, ImageFilter
from chung import loi
CAO = 2676

def mot(p):
    anh = [o for o in p.get_objects() if o.type == 3]
    goc = max((o.get_px_size()[1] for o in anh), default=0)
    if goc and goc < CAO and not p.get_textpage().get_text_range().strip():
        # ban scan: ve dung do phan giai goc roi moi phong, chu do be rang cua
        return p.render(scale=goc / p.get_height()).to_pil().convert("RGB"), goc
    return p.render(scale=CAO / p.get_height()).to_pil().convert("RGB"), CAO

def main():
    if len(sys.argv) < 4: loi(__doc__)
    d = P.PdfDocument(sys.argv[1]); da = Path(sys.argv[2]); ra = da / "public/trang"; ra.mkdir(parents=True, exist_ok=True)
    fj = da / "src/trang.json"; J = json.loads(fj.read_text(encoding="utf-8")) if fj.exists() else {}
    for a in sys.argv[3:]:
        ten, so = a.split("="); ims = []; net = CAO
        for i in so.split("+"):
            if not 1 <= int(i) <= len(d): loi(f"Trang {i} nằm ngoài 1-{len(d)}")
            im, g = mot(d[int(i) - 1]); net = min(net, g)
            im = im.resize((round(im.width * CAO / im.height), CAO), Image.LANCZOS)
            ims.append(im.filter(ImageFilter.UnsharpMask(2, 70, 3)) if g < CAO else im)
        W = Image.new("RGB", (sum(i.width for i in ims), CAO)); x = 0
        for i in ims: W.paste(i, (x, 0)); x += i.width
        W.save(ra / f"{ten}.jpg", quality=90)
        J[ten] = {"w": round(W.width * 900 / CAO, 1), "h": 900, "doi": len(ims) > 1, "zMax": round(net / 900 * 1.45, 2)}
        print(ten, J[ten])
    fj.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
main()
