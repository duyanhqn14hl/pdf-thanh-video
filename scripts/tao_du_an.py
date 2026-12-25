"""Tao du an video moi tu khuon.  python tao_du_an.py <thu muc du an>"""
import shutil, sys
from pathlib import Path
from chung import GOC, chay, loi, npx
if len(sys.argv) != 2: loi(__doc__)
da = Path(sys.argv[1])
if da.exists() and any(da.iterdir()): loi(f"{da} đã có dữ liệu, chọn tên khác để không ghi đè")
shutil.copytree(GOC / "assets/khuon", da, dirs_exist_ok=True); (da / "public/am").mkdir(parents=True); (da / "public/trang").mkdir()
npm = shutil.which("npm.cmd") or shutil.which("npm") or loi("Chưa có Node.js."); chay([npm, "install", "--no-fund", "--no-audit"], cwd=da)
# tai san trinh duyet dung hinh: hai luot xuat song song ma cung tai thi hong file
chay(npx("remotion", "browser", "ensure"), cwd=da); print("XONG:", da)
