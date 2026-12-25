# noi-dung.json

Mọi `x`, `y`, `tam`, `bk` theo đơn vị trang (cao 900). `tai` tính bằng giây **từ đầu phim**; `t`, `tu`, `den`, `bay` và các mốc trong `ket` tính bằng giây **từ đầu cảnh**.

| Khoá | Ý nghĩa |
|---|---|
| `tong` | Độ dài phim (giây) |
| `mau` | `nen`, `chinh`, `phu`: lấy từ tài liệu |
| `chu` | `tieuDe`, `than`: RobotoSlab, Montserrat, Lora, BeVietnamPro |
| `giong` | Không bắt buộc: giọng riêng cho dự án này, bỏ trống thì theo `cau_hinh.json` |
| `nhac` | `file` trong `public/am`, `bpm` và `lech` từ `do_nhip.py`, `amLuong` [[giây, mức]...], `ha` = phần nhạc hạ xuống khi có lời (0,4-0,75) |

**`canh[]`** (cảnh cuối là `{"id":"ket","o":16,"loai":"ket"}`)
- `o`: bắt đầu ở ô nhịp số mấy (0 = đầu phim). Giây = `lech + o × 240 / bpm`.
- `anh`: tên đã đặt ở `cat_trang.py`. `nen`: màu bàn. `mauQuet`: màu dải chuyển cảnh.
- `ngang`, `doc`: khoá máy quay `{t, x, y, z, rx, ry, rz}`. `x, y` là điểm giữa khung. Khung thấy được rộng `1920/z` × `1080/z` (ngang), `1080/z` × `1920/z` (dọc). Bản dọc cần `z` ≥ 2,1 thì trang mới phủ hết chiều cao; nhỏ hơn thì hở nền trên và dưới, chỉ hợp khi cố ý.
- `so`: thẻ số lớn `{so, duoi, tu, den, mau, ben}`, `ben` = `trai` hoặc `phai`.
- `roi`: tối cả trang, chừa sáng một vùng `{tam, bk, tu, den}`.
- `vat`: hình đã tách `{ten, quay, tinh, nhip, nang, bay}`. `quay` độ/giây; `tinh` phần giữa đứng yên để chữ vẫn đọc được (0,8 hợp với bánh răng); `nhip` 0,03 là đập nhẹ theo nhạc; `nang` nhấc khỏi trang; `bay` [dx, dy, từ, đến].
- `loai`: tên cảnh viết riêng trong `CanhRieng.tsx`.

**`loi[]`** `{hien: [cụm phụ đề], doc, tai, nghi, toc}`. Mỗi cụm tối đa 34 ký tự. Trong một câu, hai cụm liền nhau chỉ nghỉ khoảng 0,1 giây; hết ý nghỉ khoảng 0,5 giây. Số hiệu đọc liền với tên đơn vị. Sau khi thu, xem độ dài từng câu trong `giong.json` rồi mới đặt `tai`: chừa 0,3-0,5 giây sau điểm cắt, câu phải xong trước điểm cắt kế tiếp. Lời ở màn kết để `hien: []` vì chữ đã có trên màn hình.

**`tieng[]`** `{file, tai, am, dai}`: tiếng động khớp hành động thật (lật giấy lúc chuyển cảnh, trầm lúc bìa đập xuống). Tiếng dài trên 5 giây phải có `dai`.

**`ket`**: `bia`, `to` (tối đa 6 trang bay về), `tieuDe` (mỗi phần tử một dòng), `dong[]` `{chu, tai, kieu}` với `kieu` = `the` (có nền) hoặc `thuong`, `nho[]` ghi công (giọng AI, nhạc, "không liên kết với..."), `nhoTai`, `qr` (ảnh trong `public/`), `qrChu`. Bìa đập xuống ở giây 1,38; để chữ đầu tiên và lời đọc sau mốc 1,75. Giữ màn kết tĩnh ít nhất 2 giây ở cuối.
