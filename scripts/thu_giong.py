"""Thu loi doc theo src/noi-dung.json.  python thu_giong.py <du an> [all | so cau can thu lai...]
May doc: CIT Voice Studio dang mo (API may nha, 127.0.0.1:8001). Khong dung may doc thi tu thu tung cau
vao <du an>/giong/01.wav, 02.wav... roi chay khong tham so de ghep."""
import array, json, subprocess, sys, urllib.request, urllib.error, wave
from pathlib import Path
from chung import cau_hinh, chay, doc_json, loi
SR = 48000; API = "http://127.0.0.1:8001"

def goi(duong, du_lieu=None):
    r = urllib.request.Request(API + duong, json.dumps(du_lieu).encode() if du_lieu else None, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=180) as x: return x.read()
    except urllib.error.HTTPError as e: loi(f"Máy đọc báo lỗi {e.code}: {e.read().decode(errors='replace')[:400]}")
    except OSError: loi("Không gọi được CIT Voice Studio. Mở app rồi chạy lại, hoặc tự thu file wav (xem đầu script).")

def main():
    if len(sys.argv) < 2: loi(__doc__)
    da = Path(sys.argv[1]); D = da / "giong"; D.mkdir(exist_ok=True); nd = doc_json(da / "src/noi-dung.json"); L = nd["loi"]
    chon = range(1, len(L) + 1) if sys.argv[2:] == ["all"] else [int(x) for x in sys.argv[2:]]
    if chon:
        ds = [v["id"] for v in json.loads(goi("/voices"))]; giong = nd.get("giong") or cau_hinh().get("giong") or ds[0]
        if giong not in ds: loi(f"Không có giọng '{giong}'. Đang có: {', '.join(ds)}")
        for n in chon:
            c = L[n - 1]; b = goi("/api/tts/generate", {"text": c.get("doc") or " ".join(c["hien"]), "voice_id": giong, "speed": c.get("toc", 1.0), "temperature": .6, "format": "wav"})
            (D / f"{n:02d}.wav").write_bytes(b); print("xong câu", n, flush=True)
    am = da / "public/am"; am.mkdir(parents=True, exist_ok=True); tong = array.array("h", [0] * int(.2 * SR)); moc = []
    for n, c in enumerate(L, 1):
        f = D / f"{n:02d}.wav"
        if not f.exists(): loi(f"Thiếu {f}")
        p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True)
        a = array.array("h", p.stdout); k = SR // 100; lv = [max(map(abs, a[j:j + k])) for j in range(0, len(a) - k, k)]
        if not lv or max(lv) < 300: loi(f"Câu {n} gần như không có tiếng")
        on = [j for j, x in enumerate(lv) if x > max(lv) * .02]; a = a[max(0, on[0] - 3) * k:min(len(lv), on[-1] + 7) * k]
        s = len(tong); tong.extend(a); moc.append((s, len(tong))); tong.extend([0] * int(c.get("nghi", .5) * SR))
    def ghi(f, d):
        with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
    ghi(D / "tho.wav", tong)
    chay(["ffmpeg", "-y", "-v", "error", "-i", D / "tho.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", SR, D / "chuan.wav"])
    chay(["ffmpeg", "-y", "-v", "error", "-i", D / "chuan.wav", "-b:a", "192k", "-metadata", "comment=AI-generated voice", D / "nghe-thu.mp3"])
    with wave.open(str(D / "chuan.wav")) as w: ch = array.array("h", w.readframes(w.getnframes()))
    dai = []
    for n, (s, e) in enumerate(moc, 1):
        ghi(am / f"v{n:02d}.wav", ch[max(0, s - 1440):e + 3840]); dai.append(round((e - s) / SR, 2)); print(n, dai[-1], "giây |", " ".join(L[n - 1]["hien"]) or L[n - 1].get("doc"))
    (da / "src/giong.json").write_text(json.dumps(dai), encoding="utf-8"); print(f"XONG: {len(tong) / SR:.1f} giây →", D / "nghe-thu.mp3")
main()
