"""Tach hinh ra khoi trang de cho no chuyen dong, va va lai nen phia sau.  python tach_hinh.py <du an> <mo ta.json>
{"anh":"viec","vat":[
  {"ten":"rang1","kieu":"tron","tam":[265,625],"bk":124},          hinh tron/banh rang: lay theo mau quanh tam
  {"ten":"tim","kieu":"khac_nen","hop":[770,90,1512,840],"nen":[1480,120]},  moi thu khac mau nen trong hop; them "gop":true de giu ca cac manh roi
  {"ten":"the","kieu":"da_giac","diem":[[10,10],[200,10],[200,90]]}]}
Toa do theo don vi trang (cao 900). Ra: public/trang/<anh>_<ten>.png, <anh>_nen.jpg, src/vat.json, xem_tach.jpg"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as N
from chung import loi, doc_json

def lon_nhat(m):
    l, n = N.label(m)
    if not n: return m
    return l == 1 + int(np.argmax(N.sum(m, l, range(1, n + 1))))

def main():
    if len(sys.argv) != 3: loi(__doc__)
    da = Path(sys.argv[1]); mt = doc_json(sys.argv[2]); T = da / "public/trang"; ten_anh = mt["anh"]
    a = np.asarray(Image.open(T / f"{ten_anh}.jpg").convert("RGB")); H, W = a.shape[:2]; Z = H / 900; i = a.astype(int)
    nen = a.astype(float).copy(); ket = {}; xem = []; tat = np.zeros((H, W), bool)
    for v in mt["vat"]:
        m = np.zeros((H, W), bool)
        if v["kieu"] == "da_giac":
            I = Image.new("L", (W, H)); ImageDraw.Draw(I).polygon([(x * Z, y * Z) for x, y in v["diem"]], fill=255); m = np.asarray(I) > 0
        elif v["kieu"] == "tron":
            (x, y), r = [c * Z for c in v["tam"]], v["bk"] * Z; yy, xx = np.ogrid[:H, :W]; d = np.hypot(xx - x, yy - y)
            c = np.median(a[(d > r * .7) & (d < r * .76)], 0)
            ngoai = a[(d > r * 1.05) & (d < r * 1.12)]; cn = np.median(ngoai, 0) if len(ngoai) else c + 200
            dc = np.abs(i - c).sum(2)
            m = (d < r * 1.05) & (dc < v.get("lech", 125)) & (dc < .8 * np.abs(i - cn).sum(2)) | (d < r * .85)
        elif v["kieu"] == "khac_nen":
            x0, y0, x1, y1 = [int(c * Z) for c in v["hop"]]; nx, ny = [int(c * Z) for c in v["nen"]]
            c = np.median(a[max(0, ny - 6):ny + 7, max(0, nx - 6):nx + 7].reshape(-1, 3), 0)
            m[y0:y1, x0:x1] = np.abs(i[y0:y1, x0:x1] - c).sum(2) > v.get("lech", 90)
        else: loi(f"Không có kiểu {v['kieu']}")
        if v["kieu"] != "da_giac":
            m = N.binary_opening(N.binary_closing(m, iterations=4), iterations=4); m = N.binary_fill_holes(m if v.get("gop") else lon_nhat(m))
        if m.sum() < 400: loi(f"Vật '{v['ten']}' tách ra gần như rỗng, xem lại toạ độ hoặc 'lech'")
        ys, xs = np.where(m); b = [max(0, xs.min() - 6), max(0, ys.min() - 6), min(W, xs.max() + 7), min(H, ys.max() + 7)]
        A = Image.fromarray((m * 255).astype("u1")).filter(ImageFilter.GaussianBlur(1.6))
        im = Image.fromarray(a).convert("RGBA"); im.putalpha(A); im = im.crop(b); im.save(T / f"{ten_anh}_{v['ten']}.png"); xem.append(im)
        tat |= m
        ket[v["ten"]] = dict(x=round(b[0] / Z, 2), y=round(b[1] / Z, 2), w=round((b[2] - b[0]) / Z, 2), h=round((b[3] - b[1]) / Z, 2),
                             cx=round((xs.min() + xs.max()) / 2 / Z, 2), cy=round((ys.min() + ys.max()) / 2 / Z, 2), r=round((xs.max() - xs.min()) / 2 / Z, 2))
    # va nen: moi dong lay mau giua cua phan nen hai ben vat, nen chiu duoc nen hai mau tren/duoi
    rong = N.binary_dilation(tat, iterations=18); l, n = N.label(rong)
    for k, o in enumerate(N.find_objects(l), 1):
        ys, xs = o; x0, x1 = max(0, xs.start - 50), min(W, xs.stop + 50); g = l[ys, x0:x1] == k
        dai = np.where(rong[ys, x0:x1, None], np.nan, a[ys, x0:x1].astype(float))
        with np.errstate(all="ignore"):
            import warnings; warnings.simplefilter("ignore"); mau = np.nanmedian(dai, 1)
        ok = ~np.isnan(mau[:, 0])
        if not ok.any(): mau[:] = np.median(a.reshape(-1, 3), 0)
        else:
            t = np.arange(len(mau))
            for c in range(3): mau[:, c] = np.interp(t, t[ok], mau[ok, c])
        mau = N.median_filter(mau, size=(41, 1))
        vung = nen[ys, x0:x1]; vung[g] = np.broadcast_to(mau[:, None], vung.shape)[g]
    e = N.binary_dilation(rong, iterations=4); mo = np.asarray(Image.fromarray(nen.astype("u1")).filter(ImageFilter.GaussianBlur(5)))
    nen[e] = mo[e]; Image.fromarray(nen.clip(0, 255).astype("u1")).save(T / f"{ten_anh}_nen.jpg", quality=88)
    fj = da / "src/vat.json"; J = doc_json(fj) if fj.exists() else {}; J[ten_anh] = ket
    fj.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
    X = Image.new("RGB", (1500, 480 + 210 * ((len(xem) + 6) // 7)), (40, 40, 60)); t = Image.open(T / f"{ten_anh}_nen.jpg"); t.thumbnail((1500, 470)); X.paste(t, (0, 0))
    for k, im in enumerate(xem): im.thumbnail((200, 200)); X.paste(im, (k % 7 * 212, 480 + k // 7 * 210), im)
    X.save(da / "xem_tach.jpg"); print("XONG:", ", ".join(ket), "| xem:", da / "xem_tach.jpg")
main()
