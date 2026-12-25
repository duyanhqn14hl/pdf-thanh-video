# Chọn chuyển động

| Trong trang có | Làm gì | Bằng |
|---|---|---|
| Con số lớn | Rọi sáng chỗ in số, bật thẻ số dựng lại cho nét | `roi` + `so` |
| Đường đi, dòng thời gian, sơ đồ luồng | Vệt sáng chạy dọc đường, camera đi theo | cảnh riêng: `path` + `strokeDasharray` |
| Tháp, tầng, danh sách | Tối cả hình rồi sáng dần từng tầng theo lời | cảnh riêng: đa giác mờ |
| Bánh răng, đồng hồ, biểu đồ tròn | Quay, giữ yên phần chữ | `tach_hinh` kiểu `tron` + `quay`, `tinh` |
| Vật thể rõ viền | Nhấc khỏi trang, đập theo nhạc, bay đi | `khac_nen` + `nang`, `nhip`, `bay` |
| Ý "tan vỡ", "tách ra" | Cắt đôi theo đường gãy, hai nửa ngả ra | cảnh riêng: hai `clipPath` |
| Trang toàn chữ | Lướt chậm, rọi sáng đúng dòng | `roi` + khoá máy quay |

Camera: nghiêng `ry` 4-12 độ lúc vào cảnh rồi về gần 0 lúc cần đọc. Không rung máy. Đi từ gần ra xa hoặc ngược lại, đừng đổi hướng quá 3 lần một cảnh. Người xem luôn thấy nhanh hơn người dựng tưởng: để hình đứng ít nhất 1 giây sau khi thông tin chính hiện ra.

## Viết cảnh riêng
Trong `src/CanhRieng.tsx`, thời gian tính từ đầu cảnh. Hình vẽ thêm đặt trong `MayQuay` để đi cùng trang; SVG dùng `viewBox` bằng khổ trang nên toạ độ giữ nguyên.

```tsx
import {interpolate, useCurrentFrame} from 'remotion';
import {MayQuay, TRANG, kep} from './dung';
import {FPS} from './kieu';

const DuongChay: React.FC<{canh: Canh; doc: boolean}> = ({canh, doc}) => {
  const t = useCurrentFrame() / FPS, k = TRANG[canh.anh!];
  const p = interpolate(t, [2, 6], [0, 1], kep);
  return (
    <MayQuay khoa={(doc ? canh.doc : canh.ngang)!} anh={canh.anh!} nen={canh.nen!}>
      <svg viewBox={`0 0 ${k.w} ${k.h}`} style={{position: 'absolute', width: '100%', height: '100%'}}>
        <path d="M 490 318 L 1370 322" pathLength={1} fill="none" stroke="#f6e25f" strokeWidth={9} strokeDasharray={`${p} 2`} />
      </svg>
    </MayQuay>
  );
};
export const CANH_RIENG = {duongChay: DuongChay};
```

Hình đã tách dùng lại được trong cảnh riêng: `<MayQuay ... vaNen><HinhVat v={{ten: 'mattroi', quay: 12}} anh="vong" dau={dauO(canh.o)} /></MayQuay>`.

Tháp sáng dần: mỗi tầng một `<path>` màu tối, `opacity` từ 0,62 về 0 đúng lúc lời nhắc tới tầng đó.
Tách đôi: vẽ cùng một PNG hai lần (đặt theo `VAT[anh][ten]` nhân `U`), mỗi lần một `clipPath: polygon(...)` chung đường gãy, rồi xoay hai nửa ngược chiều quanh đáy; nền dùng `vaNen`.

Không dùng `Math.random()` hay `Date.now()`: mỗi khung được vẽ độc lập nên hình sẽ nhấp nháy.
