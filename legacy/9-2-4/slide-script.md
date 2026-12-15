# Kịch Bản Slide — Mục 9.2.4: Application: Crime Data

- **Tổng thời lượng dự kiến**: ~6 phút
- **Tổng số slide**: 8 slides (Tỷ lệ 16:9, mẫu HUST thuần trắng)
- **File trình chiếu**: [`slides.html`](04-ttkh/projects/repo/9-2-4/slides.html) / [`slides.pdf`](04-ttkh/projects/repo/9-2-4/slides.pdf)

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính (căn trái): `9.2.4. APPLICATION: CRIME DATA`
  - Tiêu đề phụ: `Ứng dụng PCA trên Dữ liệu Tội phạm 105 Thành phố Hoa Kỳ`
  - Thành viên thực hiện: `<Điền tên thành viên>`
- **Lời dẫn**: *"Tiếp theo phần lý thuyết, mình xin trình bày mục 9.2.4: Ứng dụng PCA trên bộ dữ liệu tội phạm của 105 thành phố lớn nhất Hoa Kỳ."*

---

## Slide 2: Thiết Lập Thí Nghiệm & Dữ Liệu (`layout: content`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - Trái (chữ to): Chia 105 thành phố (Table 9.4) thành Training (53 TP: tính $\bar{q}_j, S_j$, SVD tìm $V$) & Testing (52 TP: chuẩn hóa bằng chỉ số của Training); dùng **2-norm scaling**.
  - Phải (ảnh lớn): `assets/table-9-4.png`.
- **Lời dẫn**: *"Tác giả chia 105 thành phố trong Table 9.4 thành 53 thành phố Training và 52 thành phố Testing. Tập Test được chuẩn hóa bằng đúng trung bình và hệ số co giãn 2-norm từ tập Train."*

---

## Slide 3: Quy Trình Thực Hiện Thí Nghiệm (`layout: content`)
- **Thời lượng**: ~35 giây
- **Nội dung trên slide**:
  - Sơ đồ `Mermaid` phóng to ở giữa: Table 9.4 → Train (53) & Test (52) → Chuẩn hóa 2-norm → SVD → Bài toán 1-D ($k=1$) & 7-D ($k=7$).
- **Lời dẫn**: *"Sơ đồ này tóm tắt luồng xử lý: từ tập Train ta rút ra SVD để phục vụ cho hai bài toán dự đoán 1 chiều và 7 chiều trên tập Test."*

---

## Slide 4: Phổ Giá Trị Kỳ Dị & Chọn $k$ (`layout: content`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Trái (chữ to): Kết quả SVD trên tập Train (tr. 410) và 3 tiêu chuẩn: Guttman–Kaiser ($k=2$), Scree ($k=2$), ngưỡng sai số $R(k) < \text{tol}$ ($\text{tol}=0.2 \Rightarrow k=1$, $\text{tol}=0.1 \Rightarrow k=2$).
  - Phải (ảnh lớn): `assets/fig-9-7.png`.
- **Lời dẫn**: *"Xét 3 tiêu chuẩn chọn số thành phần chính k trên Figure 9.7: cả Guttman–Kaiser và Scree đều chọn k=2; còn theo ngưỡng sai số R(k), tol=0.2 chọn k=1 và tol=0.1 chọn k=2."*

---

## Slide 5: Bài Toán 1 ($k = 1$) — Dùng Murder Dự Đoán 7 Biến (`layout: content`)
- **Thời lượng**: ~1 phút 10 giây
- **Nội dung trên slide**:
  - Trái (chữ to): Vector $v_1$ (LaTeX), công thức tỷ lệ từ *Murder* ($p_i = \frac{v_{i1}}{v_{21}} p_2$), và nhận xét độ chính xác trên tập Test.
  - Phải (ảnh lớn): `assets/fig-9-4.png`.
- **Lời dẫn**: *"Với k=1, từ tỷ lệ Murder ta suy ra 7 biến còn lại. Trên Figure 9.4, mô hình dự đoán khá chính xác Assault và tương đối cho Population, nhưng kém hơn cho Vehicle Theft và Robbery do độ phân tán của Test lớn hơn."*

---

## Slide 6: Bài Toán 2 ($k = 7$) — Thiết Lập Hệ Phương Trình (`layout: content`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - Công thức LaTeX `(9.22)` ma trận $8 \times 7$.
  - Bước 1: Giải hệ $7 \times 7$ xác định $\alpha_1, \dots, \alpha_7$.
  - Bước 2: Thay $\alpha$ vào tính $p_1$ theo `(9.23)`.
- **Lời dẫn**: *"Ở bài toán 2 với k=7, khi biết 7 biến ta giải hệ 7x7 ở Bước 1 để tìm alpha, rồi thay vào công thức (9.23) ở Bước 2 để dự đoán biến còn lại."*

---

## Slide 7: Bài Toán 2 ($k = 7$) — Kết Quả So Sánh (`layout: content`)
- **Thời lượng**: ~55 giây
- **Nội dung trên slide**:
  - Trên (ảnh lớn): `assets/fig-9-5.png`.
  - Dưới (chữ to): *Vehicle Theft* bám sát $y=x$ (dự đoán chính xác); *Murder* phân tán hỗn loạn, lệch xa $y=x$ (không thể dự đoán chính xác).
- **Lời dẫn**: *"Kết quả trên Figure 9.5 cho thấy Vehicle Theft bám rất sát đường y=x nên dự đoán chính xác, trong khi Murder phân tán hỗn loạn nên không thể dự đoán từ 7 biến còn lại."*

---

## Slide 8: Kết Thúc (`layout: end`)
- **Thời lượng**: ~10 giây
- **Nội dung trên slide**: Dùng nền `THANK YOU !` gốc của HUST (không chèn chữ đè).
- **Lời dẫn**: *"Cảm ơn thầy cô và các bạn đã lắng nghe!"*
