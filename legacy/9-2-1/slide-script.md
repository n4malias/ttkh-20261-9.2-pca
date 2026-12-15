# Kịch Bản Slide — Mục 9.2 & 9.2.1: Principal Component Analysis — Example: Word Length

- **Tổng thời lượng dự kiến**: ~7 phút
- **Tổng số slide**: 11 slides (16:9, mẫu HUST thuần trắng)
- **Layout HUST sử dụng**: `title`, `content`, `end`

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính: `9.2. PRINCIPAL COMPONENT ANALYSIS`
  - Tiêu đề phụ: `9.2.1. Example: Word Length`
  - Người trình bày: `Hải Anh`
- **Lời dẫn**:
  > "Xin chào thầy và các bạn. Nhóm mình trình bày mục 9.2 — Phân tích thành phần chính (PCA). Mình mở đầu với ý tưởng của PCA và ví dụ Word Length."

---

## Slide 2: PCA Là Gì? (`layout: content`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - Mục tiêu: tìm mối liên hệ giữa các đại lượng đo được từ thực nghiệm.
  - Dữ liệu = đám mây điểm ➔ PCA tìm **hướng trải dài nhất**.
  - VD: chiều cao & cân nặng ➔ 1 con số "tầm vóc".
  - Công cụ: **SVD**, giao thoa với hồi quy (chương 8).
- **Lời dẫn**:
  > "PCA tìm mối liên hệ giữa các đại lượng đo được. Hình dung dữ liệu là đám mây điểm: PCA tìm hướng mà đám mây trải dài nhất. Ví dụ chiều cao và cân nặng tăng cùng nhau, hướng chéo đó gọi là 'tầm vóc' — 1 số thay cho 2 số. Ví dụ Word Length chỉ có 2 biến nên dễ nhìn bằng mắt."

---

## Slide 3: Bài Toán Word Length (`layout: content`)
- **Thời lượng**: ~40 giây
- **Nội dung trên slide**:
  - Câu hỏi: độ dài từ $L$ có liên quan đến số từ trong định nghĩa $W$?
  - Khớp: $W = \alpha L + \beta \quad (9.1)$
  - VD: *bag* (3; 223), *scoundrel* (9; 4), *if* (2; 101).
- **Lời dẫn**:
  > "Câu hỏi: từ dài có định nghĩa ngắn hơn không? Ta có 20 từ trong từ điển Merriam-Webster. 'bag' ngắn mà định nghĩa dài, 'scoundrel' dài mà định nghĩa ngắn — nhưng 'if' thì lại ngược. Dữ liệu phân tán, nên cần định lượng bằng phương trình (9.1)."

---

## Slide 4: Bảng 9.1 (`layout: content`, slide minh họa)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Ảnh lớn: `assets/table-9-1.png`
- **Lời dẫn**:
  > "Đây là Bảng 9.1: cột L, W là dữ liệu gốc; X, Y là sau khi quy tâm; x, y là sau khi chia tỷ lệ — mình sẽ giải thích từng bước ngay sau đây."

---

## Slide 5: Vì Sao Không Dùng Bình Phương Tối Thiểu? (`layout: content`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - Có thể viết $L = aW + b \quad (9.2)$ — chọn biến độc lập là tùy ý.
  - BPTT cho (9.1): sai số **phương đứng**; cho (9.2): sai số **phương ngang** ➔ 2 đường khác nhau.
  - Giải pháp: **hồi quy trực giao** — khoảng cách vuông góc:
  - $E(\alpha,\beta) = \frac{1}{1+\alpha^2}\sum(\alpha L_i + \beta - W_i)^2 \quad (9.3)$
- **Lời dẫn**:
  > "Bình phương tối thiểu thông thường phụ thuộc biến nào là độc lập: đo theo phương đứng hay phương ngang cho hai đường khác nhau. Hồi quy trực giao dùng khoảng cách vuông góc thật, nhân tử 1/(1+α²) chính là để đổi khoảng cách đứng thành vuông góc. Nhưng (9.3) còn khó cực tiểu và bị lệch đơn vị — nên cần center và scale."

---

## Slide 6: Center the Data (`layout: content`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - $\bar{L} = 6,\ \bar{W} = 105.3 \quad (9.4)$
  - $X_i = L_i - \bar{L},\ Y_i = W_i - \bar{W} \quad (9.5)$
  - Dời gốc về tâm ➔ $Y = \alpha X \quad (9.6)$, mất $\beta$, chỉ còn 1 ẩn.
- **Lời dẫn**:
  > "Nếu không quy tâm, cực tiểu E phải giải phương trình bậc 3. Ta trừ đi trung bình: L̄ = 6, W̄ = 105.3. Ví dụ 'bag' thành X = −3, Y = 117.7. Gốc tọa độ dời về tâm đám mây, đường khớp đi qua gốc nên β = 0, chỉ còn tìm α."

---

## Slide 7: Scale Data (`layout: content`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - Vấn đề: $X \in [-4, 5]$, $Y \in [-101.3, 153.7]$, khác đơn vị.
  - $x_i = X_i / X_c,\ y_i = Y_i / Y_c \quad (9.7)$
  - $X_c = 5$ (*pretentious*), $Y_c = 153.7$ (*solid*) ➔ $x, y \in [-1, 1]$, không đơn vị.
- **Lời dẫn**:
  > "L đo bằng chữ cái, W đo bằng số từ, và Y lớn gấp hàng chục lần X nên lấn át sai số. Ta chia cho giá trị lớn nhất theo trị tuyệt đối: X_c = 5 từ 'pretentious', Y_c = 153.7 từ 'solid'. Giờ hai biến cùng thang [−1, 1]. Các cách chọn khác sẽ có ở mục 9.2.3."

---

## Slide 8: Tìm $\alpha$ (`layout: content`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - $E(\alpha) = \frac{1}{1+\alpha^2}\sum(\alpha x_i - y_i)^2 \quad (9.8)$
  - $E'(\alpha)=0 \Rightarrow \alpha^2 + \lambda\alpha - 1 = 0,\ \lambda = \frac{\sum(x_i^2 - y_i^2)}{\sum x_i y_i} \quad (9.9)$
  - $\alpha = \frac12\left(-\lambda \pm \sqrt{\lambda^2+4}\right) \quad (9.10)$ — dấu theo dấu $\sum x_i y_i$.
  - Thay số: $\lambda \approx -0.374 \Rightarrow \alpha \approx -0.830$.
- **Lời dẫn**:
  > "Đạo hàm E rồi cho bằng 0 ta được phương trình bậc 2. Tích hai nghiệm bằng −1 nên hai đường vuông góc nhau: một cho E nhỏ nhất, một cho E lớn nhất. Vì Σxy = −3.31 âm, ta lấy dấu trừ, được α ≈ −0.830."

---

## Slide 9: Kết Quả — Hình 9.1 (`layout: content`)
- **Thời lượng**: ~40 giây
- **Nội dung trên slide**:
  - $W = \bar{W} + m(L - \bar{L}) \quad (9.11)$, $m = \alpha Y_c / X_c \approx -25.5$
  - $W \approx 258.4 - 25.5L$ ➔ **từ càng dài, định nghĩa càng ngắn**.
  - Ảnh: `assets/fig-9-1.png`
- **Lời dẫn**:
  > "Đổi về biến gốc, hệ số góc là −25.5: mỗi chữ cái thêm vào, định nghĩa ngắn đi khoảng 25 từ. Tuy vậy các điểm khá phân tán, nên đây là xu hướng chứ không phải quan hệ chặt."

---

## Slide 10: Liên Hệ Với SVD — Hình 9.2 (`layout: content`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - $P = U\Sigma V^T \quad (9.12)$, $\sigma_1 = 2.96,\ \sigma_2 = 1.42$
  - $v_1 = (0.7694; -0.6388)$ ➔ hệ số góc $-0.830 = \alpha$
  - $v_2 \perp v_1$, hệ số góc $-1/\alpha$
  - Ảnh: `assets/fig-9-2.png`
- **Lời dẫn**:
  > "Điều thú vị: lấy SVD của ma trận dữ liệu chuẩn hóa P, cột đầu của V có hệ số góc đúng bằng α = −0.830. σ₁ lớn hơn σ₂ nghĩa là dữ liệu trải rộng nhất theo v₁. Hình 9.2 vẽ v₂ ngược chiều với ma trận, nhưng đổi dấu vectơ riêng vẫn đúng."

---

## Slide 11: Tổng Kết & Chuyển Tiếp (`layout: end`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Ảnh nền `THANK YOU !` của HUST (không viết đè chữ).
- **Lời dẫn**:
  > "Tóm lại: center và scale đưa bài toán về một ẩn α, và cột đầu tiên của V trong SVD cho đúng đường khớp — điều này không phải ngẫu nhiên. Vì sao thì bạn Khánh Trình sẽ trình bày ở mục 9.2.2 Principal Component Decomposition."
