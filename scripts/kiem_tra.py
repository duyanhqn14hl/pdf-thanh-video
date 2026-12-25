"""Bat loi truoc khi xuat: loi doc de len nhau hay tran qua diem cat, thieu file, phong qua do net.  python kiem_tra.py <du an>"""
import sys
from pathlib import Path
from chung import doc_json, loi

def kiem(da):
    da = Path(da); N = doc_json(da / "src/noi-dung.json"); T = doc_json(da / "src/trang.json"); V = doc_json(da / "src/vat.json"); G = doc_json(da / "src/giong.json"); L = N["loi"]; hong, nhac = [], []
    o = lambda k: 0 if k == 0 else N["nhac"]["lech"] + k * 240 / N["nhac"]["bpm"]
    C = N["canh"]; dau = [o(c["o"]) for c in C]; het = dau[1:] + [N["tong"]]
    if dau != sorted(dau) or het[-1] <= dau[-1]: hong.append("Thứ tự cảnh hoặc 'tong' sai")
    if len(G) != len(L): hong.append(f"Có {len(L)} câu nhưng thu {len(G)} câu: chạy lại thu_giong.py")
    for n, (c, d) in enumerate(zip(L, G), 1):
        e = c["tai"] + d
        if n < len(L) and e + .15 > L[n]["tai"]: hong.append(f"Câu {n} hết ở {e:.2f}s, đè lên câu {n + 1} ({L[n]['tai']}s)")
        k = max((i for i, x in enumerate(dau) if x <= c["tai"]), default=0)
        if e > het[k]: hong.append(f"Câu {n} tràn qua điểm cắt cảnh '{C[k]['id']}' ({het[k]:.2f}s)")
        for x in c["hien"]:
            if len(x) > 34: nhac.append(f"Phụ đề câu {n} dài {len(x)} ký tự, nên chia: {x}")
    for c, a in zip(C, dau):
        if c.get("loai") == "ket": continue
        if c["anh"] not in T: hong.append(f"Cảnh '{c['id']}' dùng ảnh chưa cắt: {c['anh']}"); continue
        for v in c.get("vat", []):
            if v["ten"] not in V.get(c["anh"], {}): hong.append(f"Cảnh '{c['id']}' dùng vật chưa tách: {v['ten']}")
        for kieu in ("ngang", "doc"):
            z = max(q["z"] for q in c[kieu])
            if z > T[c["anh"]]["zMax"]: nhac.append(f"Cảnh '{c['id']}' ({kieu}) phóng {z}, quá mức nét {T[c['anh']]['zMax']}: sẽ mờ")
    for t in N["tieng"]:
        if not (da / "public/am" / t["file"]).exists(): hong.append("Thiếu tiếng: " + t["file"])
    if not N["nhac"].get("file"): nhac.append("Chưa có nhạc nền")
    elif not (da / "public/am" / N["nhac"]["file"]).exists(): hong.append("Thiếu nhạc: " + N["nhac"]["file"])
    q = N["ket"].get("qr")
    if not q: nhac.append("Màn kết chưa có mã QR")
    elif not (da / "public" / q).exists(): hong.append("Thiếu ảnh QR: " + q)
    for x in nhac: print("LƯU Ý:", x)
    if hong: loi("\n  - " + "\n  - ".join(hong))
    print("Kiểm tra: ổn")
if __name__ == "__main__":
    if len(sys.argv) != 2: loi(__doc__)
    kiem(sys.argv[1])
