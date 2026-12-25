"""Do nhip va cac doan manh/nhe cua ban nhac, de dat diem cat canh vao dau o nhip.  python do_nhip.py <nhac.mp3>"""
import subprocess, sys
import numpy as np
from chung import loi
if len(sys.argv) != 2: loi(__doc__)
R = 11025; h = 110
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "120", "-ar", str(R), "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
if len(a) < R * 10: loi("Không đọc được nhạc, hoặc ngắn dưới 10 giây")
F = np.lib.stride_tricks.sliding_window_view(a, 512)[::h] * np.hanning(512).astype("f4")
o = np.maximum(np.diff(np.log1p(50 * np.abs(np.fft.rfft(F, axis=1))), axis=0), 0).sum(1); o -= o.mean(); t = np.arange(len(o)) * h / R
g = lambda b: np.sum(o * np.exp(-2j * np.pi * b / 60 * t))
b = max(np.arange(70, 150, .1), key=lambda x: abs(g(x))); b = round(b) if abs(b - round(b)) < .16 else round(float(b), 1)
lech = -np.angle(g(b)) / (2 * np.pi) * 60 / b % (60 / b)
print(f'"bpm": {b}, "lech": {lech:.3f}   (đoán máy, nghe thử lại; có thể gấp đôi/nửa)')
for k in range(int((len(a) / R - lech) / (240 / b))):
    s = lech + k * 240 / b; x = a[int(s * R):int((s + 240 / b) * R)]; r = float(np.sqrt((x ** 2).mean())); print(f"ô {k:2d}  {s:6.2f}s  {'█' * round(r * 80)} {r:.2f}")
    if s > 75: break
