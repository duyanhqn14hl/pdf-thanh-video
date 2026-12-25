"""Xuat ban cuoi 16:9 va 9:16, ghep tieng, kiem tra file.  python xuat.py <du an> <ten file>"""
import json, re, shutil, subprocess, sys
from pathlib import Path
from chung import chay, doc_json, loi, npx
from kiem_tra import kiem

def main():
    if len(sys.argv) != 3: loi(__doc__)
    da = Path(sys.argv[1]).resolve(); kiem(da); S = da / "soi"; S.mkdir(exist_ok=True); X = da / "xuat"; X.mkdir(exist_ok=True); tong = doc_json(da / "src/noi-dung.json")["tong"]
    chay(npx("remotion", "bundle", "src/index.ts", "--out-dir", S / "goi"), cwd=da)
    chay(npx("remotion", "render", S / "goi", "Ngang", S / "tieng.wav", "--codec=wav", "--log=error"), cwd=da)
    do = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(S / "tieng.wav"), "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
    I, dinh = float(re.findall(r"I:\s+(-?[\d.]+)", do)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+)", do)[-1]); tang = min(-15 - I, -1.2 - dinh)
    print(f"Âm lượng {I} LUFS, đỉnh {dinh} dBFS → chỉnh {tang:+.1f} dB", flush=True)
    P = [(k, d, subprocess.Popen(npx("remotion", "render", S / "goi", k, S / f"{k}.mp4", "--muted", "--crf=17", "--concurrency=4", "--log=error"), cwd=da, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace"))
         for k, d in (("Ngang", "16x9"), ("Doc", "9x16"))]
    E = [p.communicate()[1] for _, _, p in P]
    for (k, d, p), e in zip(P, E):
        if p.returncode: loi(f"{k}: {e[-1200:]}")
        ra = X / f"{sys.argv[2]}-{d}.mp4"; tam = ra.with_name(ra.stem + ".tam.mp4")
        chay(["ffmpeg", "-y", "-v", "error", "-i", S / f"{k}.mp4", "-i", S / "tieng.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"volume={tang}dB", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-metadata", "comment=AI-generated voice", tam])
        j = json.loads(chay(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height", "-of", "json", tam])); t = float(j["format"]["duration"]); v = next(s for s in j["streams"] if s["codec_type"] == "video")
        if abs(t - tong) > .2 or len(j["streams"]) != 2: loi(f"{k}: file ra dài {t}s (cần {tong}s), {len(j['streams'])} luồng")
        chay(["ffmpeg", "-v", "error", "-xerror", "-i", tam, "-f", "null", "-"]); tam.replace(ra); print(f"XONG: {ra} | {v['width']}x{v['height']} | {t:.1f}s | {ra.stat().st_size / 1e6:.1f} MB", flush=True)
main()
