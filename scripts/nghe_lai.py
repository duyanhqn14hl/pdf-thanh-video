"""May nghe lai tung cau, so voi kich ban de bat cau doc sai.  python nghe_lai.py <du an> [so cau...]
Can faster-whisper trong Python dang chay, hoac ghi "whisper_python" trong cau_hinh.json. Khoang 10-20 giay moi cau."""
import difflib, re, subprocess, sys
from pathlib import Path
from chung import cau_hinh, doc_json, loi

def gon(s): return re.sub(r"[^\w\s]", " ", s.lower()).split()
def main():
    if len(sys.argv) < 2: loi(__doc__)
    try:
        import numpy as np; from faster_whisper import WhisperModel
    except ImportError:
        py = cau_hinh().get("whisper_python")
        if not py or not Path(py).is_file(): loi("Chưa có faster-whisper: bỏ bước này và nhờ người dùng nghe kỹ từng câu.")
        sys.exit(subprocess.run([py, __file__, *sys.argv[1:]]).returncode)
    da = Path(sys.argv[1]); L = doc_json(da / "src/noi-dung.json")["loi"]; chon = [int(x) for x in sys.argv[2:]] or range(1, len(L) + 1)
    m = WhisperModel(cau_hinh().get("whisper_model", "medium"), device="cpu", compute_type="int8", cpu_threads=6); xau = []
    for n in chon:
        p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(da / f"public/am/v{n:02d}.wav"), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True)
        s, _ = m.transcribe(np.frombuffer(p.stdout, np.float32), language="vi", beam_size=2); nghe = " ".join(x.text.strip() for x in s)
        muon = " ".join(L[n - 1]["hien"]) or L[n - 1].get("doc", ""); d = difflib.SequenceMatcher(None, gon(muon), gon(nghe)).ratio()
        if d < .85: xau.append(n)
        print(f"{'  ' if d >= .85 else '?!'} {n:2d} khớp {d:.0%} | muốn: {muon} | nghe: {nghe}", flush=True)
    print("Cần xem lại câu:", xau or "không có")
main()
