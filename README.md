# PDF thành video

Skill cho [Claude Code](https://claude.com/claude-code): đưa vào một cuốn sách, báo cáo hay bộ slide, nhận về video giới thiệu có giọng đọc tiếng Việt, camera lướt trên trang thật, hình trong trang tự chuyển động, nhạc và phụ đề. Xuất cùng lúc 16:9 và 9:16 (TikTok, Reels, Shorts).

*A Claude Code skill that turns PDF, Word, PowerPoint or EPUB files into short narrated Vietnamese videos, in 16:9 and 9:16. Instructions are in Vietnamese.*

![Demo: tài liệu PDF 3 trang biến thành video](demo/demo.gif)

Demo trên dựng từ [một file PDF 3 trang](demo/giot-nuoc.pdf) do mình tự biên soạn. Bản có tiếng: [video ngang](demo/demo-16x9.mp4) · [video dọc](demo/demo-9x16.mp4). Giọng đọc trong demo được tạo bằng AI; nhạc: Cat Walk của Arulo (Mixkit).

## Làm được gì

- **Đọc** PDF (kể cả bản scan), Word, PowerPoint, EPUB
- **Chọn trang và viết kịch bản**, dừng chờ bạn duyệt
- **Thu giọng** tiếng Việt, tự nghe lại để bắt câu đọc sai, dừng cho bạn nghe
- **Tách hình** ra khỏi trang: bánh răng quay, vật thể bay lên, vệt sáng chạy theo sơ đồ
- **Cắt cảnh theo nhịp nhạc**, tự hạ nhạc khi có lời
- **Phụ đề** tránh vùng nút bấm của TikTok

Mỗi video dài khoảng 30-45 giây. Kịch bản và chuyển động do Claude thiết kế theo từng tài liệu, nên kết quả mỗi lần một khác và bạn nên xem lại trước khi đăng.

## Cần có

| Phần mềm | Bắt buộc? |
|---|---|
| Claude Code | Có |
| [Node.js](https://nodejs.org) 18+, [Python](https://python.org) 3.10+, [FFmpeg](https://ffmpeg.org) | Có |
| Microsoft Office (Windows) hoặc [LibreOffice](https://libreoffice.org) | Khi dùng file Word, PowerPoint |
| [Calibre](https://calibre-ebook.com/download) | Khi dùng file EPUB |
| CIT Voice Studio | Để máy đọc. Không có thì tự thu từng câu bằng điện thoại, lưu file `.wav` |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Không, chỉ để máy nghe lại và bắt lỗi đọc |

Đã chạy thử trên Windows 11. macOS và Linux chưa thử.

## Cài đặt

```powershell
git clone https://github.com/duyanhqn14hl/pdf-thanh-video "$HOME\.claude\skills\pdf-thanh-video"
cd "$HOME\.claude\skills\pdf-thanh-video"
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy cau_hinh.mau.json cau_hinh.json
```

Mở `cau_hinh.json` để ghi tên giọng đọc và đường dẫn Calibre nếu máy bạn cài ở chỗ khác. Để trống thì skill tự tìm và dùng giọng đầu tiên trong CIT Voice Studio.

## Cách dùng

Mở Claude Code rồi nói bình thường:

> làm video giới thiệu cho cuốn "D:\Sach\tai-lieu.pdf"

hoặc gõ `/pdf-thanh-video` kèm đường dẫn file.

## Lưu ý

- **Bản quyền tài liệu:** với sách của người khác, chỉ nên giới thiệu ngắn và ghi nguồn. Đăng hình trang sách công khai vẫn có thể bị khiếu nại.
- **Giọng nói:** chỉ dùng giọng của bạn hoặc giọng đã được cho phép.
- **Nhãn AI:** khi đăng video dùng giọng AI, nhớ bật nhãn "Nội dung do AI tạo".
- **Nhạc:** skill không kèm nhạc. Nguồn miễn phí: YouTube Audio Library, Mixkit.
- **Remotion** miễn phí cho cá nhân và nhóm nhỏ; công ty xem [giấy phép](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md).

## Giấy phép

Miễn phí dùng và sửa, không bán lại. Xem [LICENSE.txt](LICENSE.txt). Đây là dự án cá nhân, không liên kết với Anthropic hay các phần mềm kể trên.
