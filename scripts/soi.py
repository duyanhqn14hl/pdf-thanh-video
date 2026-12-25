"""Dong goi roi xuat khung thua cua ca hai kho thanh bang anh de soi.  python soi.py <du an> [moi N khung, mac dinh 15]"""
import shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
from chung import chay, loi, npx
from kiem_tra import kiem

def main():
    if len(sys.argv) < 2: loi(__doc__)
    da = Path(sys.argv[1]).resolve(); buoc = int(sys.argv[2]) if len(sys.argv) > 2 else 15; kiem(da); S = da / "soi"; shutil.rmtree(S, ignore_errors=True); S.mkdir()
    chay(npx("tsc", "--noEmit"), cwd=da); chay(npx("remotion", "bundle", "src/index.ts", "--out-dir", S / "goi"), cwd=da)
    P = [(k, subprocess.Popen(npx("remotion", "render", S / "goi", k, S / k, "--sequence", "--image-format=jpeg", f"--every-nth-frame={buoc}", "--scale=0.25", "--concurrency=3", "--log=error"),
          cwd=da, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")) for k in ("Ngang", "Doc")]
    E = [p.communicate()[1] for _, p in P]
    for (k, p), e in zip(P, E):
        if p.returncode: loi(f"{k}: {e[-1200:]}")
        F = sorted((S / k).glob("*.jpeg"), key=lambda f: int("".join(c for c in f.stem if c.isdigit()))); w, h, cot, moi = (360, 203, 5, 40) if k == "Ngang" else (180, 320, 10, 50)
        for s in range(0, len(F), moi):
            nh = F[s:s + moi]; W = Image.new("RGB", (cot * (w + 4), -(-len(nh) // cot) * (h + 4))); v = ImageDraw.Draw(W)
            for i, f in enumerate(nh):
                x, y = i % cot * (w + 4), i // cot * (h + 4); W.paste(Image.open(f).resize((w, h)), (x, y)); v.text((x + 4, y + 3), f"{(s + i) * buoc / 30:.1f}s", fill="red")
            f = S / f"{k}_{s // moi + 1}.jpg"; W.save(f, quality=85); print(f)
main()
