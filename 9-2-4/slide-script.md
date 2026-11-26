# Kịch Bản Slide — Mục 9.2.4: Application: Crime Data

- **Tổng thời lượng dự kiến**: ~6 phút
- **Tổng số slide**: 7 slides (Tỷ lệ 16:9, mẫu HUST)
- **File trình chiếu**: [`slides.html`](slides.html) / [`slides.pdf`](slides.pdf)

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính: `9.2.4. Application: Crime Data`
  - Tiêu đề phụ: `Ứng dụng Phân tích Thành phần Chính (PCA) trên Dữ liệu Tội phạm Hoa Kỳ`
  - Metadata: `BTL Tính toán khoa học — Mục 9.2 (Mark H. Holmes)`
- **Lời dẫn (Speaker Notes)**:
  > "Tiếp theo phần lý thuyết và co giãn dữ liệu, mình xin trình bày mục 9.2.4: Ứng dụng PCA trên bộ dữ liệu Tội phạm của 105 thành phố lớn nhất Hoa Kỳ."

---

## Slide 2: Thiết Lập Thí Nghiệm (`layout: content-full`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Dữ liệu **Table 9.4** (105 thành phố × 8 biến: Population & 7 loại tội phạm).
  - Chia 2 tập xen kẽ: **Training (53 thành phố)** tính $\bar{q}_j, S_j$, khai triển SVD lấy $V$; **Testing (52 thành phố)** chuẩn hóa bằng *chính* $\bar{q}_j, S_j$ của Train.
  - Co giãn: **2-norm scaling**.
  - Hình ảnh: `assets/table-9-4.png` + Sơ đồ `mermaid` quy trình.
- **Lời dẫn (Speaker Notes)**:
  > "Để kiểm chứng khả năng dự đoán thực tế, tác giả chia 105 thành phố trong Table 9.4 thành 53 thành phố Train và 52 thành phố Test. Điểm quan trọng là tập Test phải được chuẩn hóa bằng đúng trung bình và hệ số co giãn 2-norm của tập Train."

---

## Slide 3: Phân Tích Phổ Giá Trị Kỳ Dị & Chọn $k$ (`layout: content-full`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Kết quả SVD trên tập Train (tr. 410).
  - 3 tiêu chuẩn chọn $k$:
    - **Guttman–Kaiser** ($\sigma_j > \bar{\sigma}$): chọn $k = 2$.
    - **Kiểm định Scree** (điểm khuỷu tay): chọn $k = 2$.
    - **Ngưỡng sai số $R(k) < \text{tol}$**: $\text{tol} = 0.2 \Rightarrow k=1$; $\text{tol} = 0.1 \Rightarrow k=2$.
  - Hình ảnh: `assets/fig-9-7.png`.
- **Lời dẫn (Speaker Notes)**:
  > "Sau khi chạy SVD trên tập Train, ta xét 3 tiêu chuẩn chọn số thành phần chính k: cả Guttman-Kaiser và Scree test trên Figure 9.7 đều gợi ý k=2; còn theo ngưỡng sai số R(k), tol=0.2 chọn k=1 và tol=0.1 chọn k=2."

---

## Slide 4: Bài Toán 1 ($k = 1$) — Dùng Murder Dự Đoán 7 Biến (`layout: content-full`)
- **Thời lượng**: ~1 phút 15 giây
- **Nội dung trên slide**:
  - Công thức LaTeX: Vector $v_1$ (8 phần tử cùng dấu âm) và công thức suy ra $p_i = \frac{v_{i1}}{v_{21}} p_2$.
  - Hình ảnh: `assets/fig-9-4.png` (Figure 9.4).
  - Kết quả: Dự đoán **khá chính xác *Assault***, **tương đối cho *Population***, nhưng **kém hơn cho *Vehicle Theft* và *Robbery*** do độ phân tán của tập Test lớn hơn.
- **Lời dẫn (Speaker Notes)**:
  > "Ở bài toán 1 với k=1, chỉ cần biết tỷ lệ Murder ta có thể nội suy 7 biến còn lại qua vector v1. Quan sát Figure 9.4 trên tập Test, đường thẳng từ Train dự đoán khá sát cho Assault và tạm ổn cho Population, nhưng kém hơn với Vehicle Theft và Robbery."

---

## Slide 5: Bài Toán 2 ($k = 7$) — Thiết Lập Hệ Phương Trình (`layout: content-full`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Biết 7 biến (6 loại tội phạm + Population), dự đoán biến còn lại.
  - Công thức LaTeX `(9.22)` (ma trận $8 \times 7$).
  - **Bước 1**: Giải hệ $7 \times 7$ tìm $\alpha_1, \dots, \alpha_7$.
  - **Bước 2**: Thay $\alpha$ vào tính $p_1$ theo công thức `(9.23)`.
- **Lời dẫn (Speaker Notes)**:
  > "Ở bài toán 2, ta giữ lại tới k=7 thành phần chính theo công thức (9.22). Khi biết trước 7 biến, ta giải hệ 7x7 ở Bước 1 để tìm các hệ số alpha, rồi thay ngược lại ở Bước 2 để thu được công thức tuyến tính (9.23) dự đoán biến còn lại."

---

## Slide 6: Bài Toán 2 ($k = 7$) — Kết Quả & So Sánh (`layout: content-full`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Hình ảnh: `assets/fig-9-5.png` (Figure 9.5).
  - **Vehicle Theft**: Các điểm Test **bám sát đường thẳng $y = x$** $\implies$ dự đoán chính xác từ 7 biến còn lại.
  - **Murder**: Các điểm Test **phân tán hỗn loạn, lệch xa đường $y = x$** $\implies$ không thể dự đoán chính xác từ 7 biến còn lại.
- **Lời dẫn (Speaker Notes)**:
  > "Kết quả trên Figure 9.5 cho thấy sự đối lập rất rõ: Vehicle Theft bám sát đường y=x nên dự đoán rất chính xác khi có 7 biến kia; ngược lại, Murder phân tán hỗn loạn nên không thể dự đoán chính xác từ 7 biến còn lại."

---

## Slide 7: Tổng Kết (`layout: end`)
- **Thời lượng**: ~30 giây
- **Nội dung trên slide**:
  - 3 điểm chốt của Mục 9.2.4 (Train/Test split chuẩn mực, chọn $k$ đa tiêu chuẩn, khả năng dự đoán phụ thuộc vào cấu trúc biến).
  - Lời cảm ơn.
- **Lời dẫn (Speaker Notes)**:
  > "Tóm lại, ví dụ Crime Data cho thấy PCA không chỉ nén dữ liệu mà còn hỗ trợ dự đoán, tuy nhiên độ chính xác phụ thuộc mạnh vào mức độ tương quan của từng biến mục tiêu. Cảm ơn thầy cô và các bạn đã lắng nghe!"
