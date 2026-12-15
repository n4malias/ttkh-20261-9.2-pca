# Kịch Bản Slide — Mục 9.2.5: Geometric Interpretation

- **Tổng thời lượng dự kiến**: ~6 phút 30 giây
- **Tổng số slide**: 9 slides (tỷ lệ 16:9, mẫu HUST thuần trắng)
- **File trình chiếu**: [`slides.html`](04-ttkh/projects/repo/9-2-5/slides.html) / [`slides.pdf`](04-ttkh/projects/repo/9-2-5/slides.pdf)
- **Layout HUST sử dụng**: `title`, `content`, `end`

> Ghi chú: kịch bản dùng 9 slide thay vì 8 vì phần 9.2.5 có ba hình sách cần tách riêng cho đủ lớn, cộng thêm bảng số liệu Monte Carlo và khung kiểm tra 4 bước.

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính (căn trái): `9.2.5. GEOMETRIC INTERPRETATION`
  - Tiêu đề phụ: `PCA nhìn từ hình học: quay trục, chiếu vuông góc và cái giá của việc bỏ chiều`
  - Thành viên thực hiện: `Nguyễn Bình Minh — 20235780`
- **Lời dẫn**: *"Sau khi đã có công thức SVD và một ứng dụng cụ thể, phần 9.2.5 trả lời câu hỏi: phép biến đổi của PCA trông như thế nào trong không gian, và khi nào thì không nên tin vào hình."*

---

## Slide 2: PCA Là Một Phép Quay Trục (`layout: content`)
- **Thời lượng**: ~55 giây
- **Nội dung trên slide**:
  - Dữ liệu chuẩn hóa $P$ ($n \times m$); SVD $P = U\Sigma V^T$; các cột của $V$ là hệ trục mới trực giao.
  - Tọa độ mới chính là hình chiếu vuông góc: $\alpha_{ij} = p_i^T v_j$, và $p_i \approx \sum_{j=1}^{k}\alpha_{ij}v_j$ `(9.15)`.
  - $V$ trực giao nên $\|p_i\|_2 = \|\alpha_i\|_2$: **quay trục không mất thông tin**; chỉ bỏ tọa độ mới mất.
  - Ảnh phải: `assets/fig-9-2.png` — $v_1, v_2$ và đường fit tuyến tính.
- **Lời dẫn**: *"Điểm cần nhớ: SVD không tạo thêm thông tin, nó chỉ đổi hệ tọa độ. Độ dài vector được giữ nguyên, nên nếu giữ đủ m trục thì không mất gì. Hình bên phải là trường hợp hai biến: v1 và v2 vuông góc, v1 chạy dọc hướng dài của đám điểm."*

---

## Slide 3: Từ 3D Xuống 2D (`layout: content`)
- **Thời lượng**: ~55 giây
- **Nội dung trên slide**:
  - Ảnh: `assets/fig-9-3.png` (hai panel).
  - Trên: đám mây 3 biến và đường xấp xỉ bậc một (đỏ) theo hướng $v_1$.
  - Dưới: dữ liệu chiếu lên mặt phẳng **vuông góc** với đường đỏ.
  - Cái mất đi khi bỏ trục: $d_i^2 = \|p_i\|_2^2 - \sum_{j\le k}(p_i^Tv_j)^2$.
- **Lời dẫn**: *"Hình trên là dữ liệu ba biến với đường xấp xỉ một chiều. Hình dưới không phải ảnh chụp từ góc khác, mà là kết quả bỏ tọa độ theo hướng v1 — tức chiếu vuông góc lên mặt phẳng còn lại. Vì trục bị bỏ là trục ngắn nên phần lớn cấu trúc vẫn còn."*

---

## Slide 4: Ba Trục Trực Giao Và Cái Mất Đi (`layout: content`)
- **Thời lượng**: ~55 giây
- **Nội dung trên slide**:
  - Ảnh: `assets/fig-9-6.png` — ba vector trực giao $v_1, v_2, v_3$ từ PCA, độ dài tỉ lệ $\sigma_j$.
  - Ellipsoid dữ liệu có nửa trục $\sigma_j/\sqrt{n}$; $v_1$ là hướng biến thiên mạnh nhất.
  - Ràng buộc quy tâm: $\operatorname{rank}(P) \le \min(n-1, m)$.
- **Lời dẫn**: *"Đây là bản đầy đủ của hình trước: không chỉ một đường mà cả ba bán trục của ellipsoid. Lưu ý ràng buộc do quy tâm: n điểm chỉ nằm trong không gian n-1 chiều, nên nếu số điểm không nhiều hơn số biến thì hạng ma trận chắc chắn thiếu và các giá trị kỳ dị cuối bằng 0."*

---

## Slide 5: Bao Nhiêu Điểm Là Đủ? (`layout: content`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - Điều kiện đại số: $m < n$; do quy tâm, $\operatorname{rank}(P) \le \min(n-1,m)$; nếu $n \le m$ có ít nhất $m-n+1$ giá trị kỳ dị bằng 0.
  - Ví dụ: 2 điểm trong $\mathbb{R}^2$ luôn thẳng hàng ($\sigma_2 = 0$); 3 điểm trong $\mathbb{R}^3$ luôn đồng phẳng ($\sigma_3 = 0$) — sai số 0 giả tạo.
  - Trực giác $m = 2$: 3 điểm quá ít, ~20 điểm mới đủ $\Rightarrow$ ngoại suy thành **quy tắc 10 lần** $n \ge 10m$.
- **Lời dẫn**: *"Điều kiện n lớn hơn m chỉ đảm bảo bài toán có nghiệm, không đảm bảo nghiệm đáng tin. Holmes lập luận từ trường hợp hai chiều: vài ba điểm thì hướng trục chính gần như ngẫu nhiên; nếu 20 điểm là đủ cho hai biến thì ngoại suy cho m biến được quy tắc 10 lần."*

---

## Slide 6: Kiểm Chứng Monte Carlo (`layout: content`)
- **Thời lượng**: ~1 phút 5 giây
- **Nội dung trên slide**:
  - Ảnh: `assets/fig-9-2-5-mc-angle.png`.
  - Bảng: $n=3$: $25.60°$ (57.4% lệch $>15°$); $n=10$: $12.27°$; $n=20$: $7.34°$ (p95 $19.08°$, 10.5% lệch $>15°$); $n=40$: $5.05°$.
  - Số chiều cao: tỉ lệ $10{:}1$ cho $12.64°$–$14.75°$; $20{:}1$ cho $8.92°$–$9.83°$.
  - Kết luận: $10m$ là **mốc tham chiếu**, không phải bảo đảm.
- **Lời dẫn**: *"Mô phỏng đo góc lệch giữa trục chính ước lượng và trục thật. Ở n bằng 3, sai số trung bình hơn 25 độ và gần 60% số mẫu lệch quá 15 độ. Tới mốc 10 lần số biến, sai số còn khoảng 7 độ nhưng vẫn hơn 10% số mẫu vượt 15 độ. Và khi số chiều tăng, cùng tỉ lệ 10 lần vẫn cho sai số lớn hơn."*

---

## Slide 7: Hai Phản Biện (`layout: content`)
- **Thời lượng**: ~1 phút 5 giây
- **Nội dung trên slide**:
  - **Costello & Osborne (2005)** — dữ liệu xã hội nhiều nhiễu: 63.2% nghiên cứu dùng $\le 10{:}1$; ngay $\le 20{:}1$ chỉ ~70% mẫu tái lập đúng cấu trúc nhân tố; EFA với độ tải $0.30$–$0.50$.
  - **Mei và cộng sự (2008)** — dữ liệu hình học siêu cao chiều: $m$ hàng trăm–nghìn, $10m$ bất khả thi; dùng bootstrap kiểm tra độ đủ mẫu; khuôn mặt 3D 500 mốc chỉ cần ~150 mẫu; tâm thất trái 527 mốc cần hơn 319 mẫu.
  - Chốt: **quá lỏng** với dữ liệu nhiễu, **quá chặt** với dữ liệu siêu cao chiều.
- **Lời dẫn**: *"Hai công trình Holmes dẫn ra cho thấy quy tắc 10 lần không phải ngưỡng vạn năng. Costello và Osborne khảo sát hàng trăm nghiên cứu tâm lý: phần lớn dùng tỉ lệ 10 lần hoặc ít hơn, và ngay cả khi gấp đôi quy tắc, chỉ khoảng 70% mẫu tái lập đúng cấu trúc. Ngược lại, Mei và cộng sự làm việc với lưới điểm hàng nghìn chiều, nơi 10 lần là bất khả thi — họ đề xuất kiểm tra độ đủ mẫu bằng bootstrap."*

---

## Slide 8: Khung Kiểm Tra Bốn Bước (`layout: content`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**: bốn bước, mỗi bước một dòng in đậm + một dòng giải thích ngắn.
  1. **Soát phân bố & chọn scaling** — ngoại lai làm $L_\infty$/Range nén dẹp đám mây; Autoscaling khuếch đại nhiễu.
  2. **Đọc phổ $\sigma$** — $\sigma_k \approx \sigma_{k+1}$ thì gộp không gian con, không diễn giải riêng trục.
  3. **Đủ mẫu** — bắt buộc $n > m$; lấy $10m$ làm mốc; xác nhận bằng cross-validation hoặc bootstrap.
  4. **Giả định tuyến tính** — dữ liệu trên đa tạp phi tuyến thì dùng PCA cục bộ, Isomap, Diffusion Maps.
- **Lời dẫn**: *"Tóm lại, bốn bước kiểm tra để không dùng PCA như hộp đen: soát phân bố và chọn phép co giãn; đọc phổ giá trị kỳ dị để phát hiện suy biến; đánh giá độ đủ mẫu bằng kiểm chứng thực nghiệm thay vì chỉ đếm tỉ lệ; và cuối cùng là kiểm tra xem đám mây có thật sự tuyến tính hay không."*

---

## Slide 9: Kết Thúc (`layout: end`)
- **Thời lượng**: ~10 giây
- **Nội dung trên slide**: Dùng nền `THANK YOU !` gốc của HUST (không chèn chữ đè).
- **Lời dẫn**: *"Cảm ơn thầy cô và các bạn đã lắng nghe!"*
