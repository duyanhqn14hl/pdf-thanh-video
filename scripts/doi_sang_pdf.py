"""Doi Word, PowerPoint, EPUB sang PDF.  python doi_sang_pdf.py <tai lieu> <thu muc ra>
Ghi qua file tam roi moi doi ten, nen dung ngang khong de lai PDF hong. File goc chi duoc mo de doc."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
from chung import loi, chay, tim_calibre

WORD = {".docx", ".doc", ".rtf", ".odt"}
PPT = {".pptx", ".ppt", ".ppsx", ".odp"}
SACH = {".epub", ".mobi", ".azw3", ".fb2"}
PS_WORD = """$ErrorActionPreference='Stop'; $w=New-Object -ComObject Word.Application; try { $w.Visible=$false; $w.DisplayAlerts=0; $w.AutomationSecurity=3
$d=$w.Documents.Open($env:VAO,$false,$true,$false,'x'); $d.ExportAsFixedFormat($env:RA,17); $d.Close([ref]0) } finally { $w.Quit([ref]0) }"""
# PowerPoint chi co mot tien trinh chung: chi Quit khi khong con bai nao cua nguoi dung dang mo
PS_PPT = """$ErrorActionPreference='Stop'; $p=New-Object -ComObject PowerPoint.Application; $cu=$p.AutomationSecurity; try { $p.AutomationSecurity=3
$d=$p.Presentations.Open($env:VAO,-1,0,0); $d.SaveAs($env:RA,32); $d.Close() } finally { $p.AutomationSecurity=$cu; if ($p.Presentations.Count -eq 0) { $p.Quit() } }"""

def office(ps, vao, ra):
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], env={**os.environ, "VAO": str(vao), "RA": str(ra)},
                           capture_output=True, text=True, errors="replace", timeout=300)
    except subprocess.TimeoutExpired:
        loi("Office không phản hồi sau 5 phút. Có thể file có mật khẩu hoặc Office đang hiện hộp thoại.")
    if r.returncode or not ra.exists():
        loi("Office không đổi được file này:\n" + r.stderr[-900:])

def doi(vao, thu_muc):
    vao = Path(vao).resolve()
    if not vao.is_file():
        loi(f"Không thấy file: {vao}")
    duoi = vao.suffix.lower()
    if duoi == ".pdf":
        return vao
    dich = Path(thu_muc).resolve() / (vao.stem + ".pdf")
    dich.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        # chep sang ten ngan khong dau: tranh duong dan dai va khong bao gio dung vao file goc
        nguon, ra = Path(t) / ("nguon" + duoi), Path(t) / "ra.pdf"
        shutil.copyfile(vao, nguon)
        co_lo = shutil.which("soffice")
        if duoi in WORD | PPT:
            if os.name == "nt" and not co_lo:
                office(PS_WORD if duoi in WORD else PS_PPT, nguon, ra)
            elif co_lo:
                chay([co_lo, "--headless", "--convert-to", "pdf", "--outdir", t, nguon], timeout=300)
                (Path(t) / "nguon.pdf").replace(ra)
            else:
                loi("Cần Microsoft Office (Windows) hoặc LibreOffice để đổi file này.")
        elif duoi in SACH:
            c = tim_calibre() or loi('Cần Calibre để đổi sách điện tử. Cài từ calibre-ebook.com, hoặc ghi đường dẫn ebook-convert vào "calibre" trong cau_hinh.json.')
            # trang 5:6 gan ti le sach, chu to de len hinh doc duoc
            chay([c, nguon, ra, "--custom-size", "6x7.2", "--pdf-default-font-size", "15", "--pdf-page-margin-left", "40", "--pdf-page-margin-right", "40",
                  "--pdf-page-margin-top", "40", "--pdf-page-margin-bottom", "40"], timeout=900)
        else:
            loi(f"Chưa hỗ trợ đuôi {duoi}. Nhận: pdf, " + ", ".join(sorted(x[1:] for x in WORD | PPT | SACH)))
        if ra.stat().st_size < 500:
            loi("PDF tạo ra bị rỗng.")
        tam = dich.with_suffix(".tam")
        shutil.copyfile(ra, tam)
        tam.replace(dich)
    return dich

if __name__ == "__main__":
    if len(sys.argv) != 3:
        loi(__doc__)
    print("XONG:", doi(sys.argv[1], sys.argv[2]))
