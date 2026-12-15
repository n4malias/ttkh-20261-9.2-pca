# Kịch Bản Slide — Mục 9.2.6: Sai số (Error)

- **Tổng thời lượng dự kiến**: ~6 phút
- **Tổng số slide**: 8 slides (tỷ lệ 16:9, mẫu HUST thuần trắng)
- **File trình chiếu**: [`slides.html`](04-ttkh/projects/repo/9-2-6/slides.html) / [`slides.pdf`](04-ttkh/projects/repo/9-2-6/slides.pdf)

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính: `9.2.6. SAI SỐ (ERROR)`
  - Tiêu đề phụ: `Giữ lại bao nhiêu thành phần là vừa?`
  - Thành viên thực hiện: `<Điền tên thành viên>`
- **Lời dẫn**: *"Phần này trả lời câu hỏi thực tế: giữ lại bao nhiêu thành phần chính của PCA để vừa giảm chiều, vừa không làm mất quá nhiều thông tin."*

---

## Slide 2: Sai Số Khi Giữ $k$ Thành Phần (`layout: content`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - $p_i$: một quan sát/điểm dữ liệu dạng vector.
  - Sai số tuyệt đối: $E_k=\sum_i p_i\cdot p_i-\sum_{j=1}^{k}\sigma_j^2$.
  - 100 đơn vị thông tin, giữ 85 thì sai số còn 15.
- **Lời dẫn**: *"Ta lấy tổng độ lớn hay phương sai ban đầu trừ phần lượng thông tin được giữ lại bởi k giá trị kỳ dị đầu tiên. Phần còn lại chính là sai số khi bỏ bớt thành phần."*

---

## Slide 3: Chuẩn Hóa Khi Dùng Hết Các Thành Phần (`layout: content`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - Khi $k=m$, không bỏ sót thông tin nên $E_m=0$.
  - $\sum_i p_i\cdot p_i=\sum_j\sigma_j^2$.
  - Chuẩn Frobenius: $\|P\|_F=\sqrt{\sum_{i,j}p_{ij}^2}=\sqrt{\sum_i p_i\cdot p_i}$.
- **Lời dẫn**: *"Nếu giữ toàn bộ cột thì không có sai số xấp xỉ. Tổng bình phương giá trị kỳ dị bằng tổng bình phương các phần tử dữ liệu, tương đương chuẩn Frobenius."*

---

## Slide 4: Sai Số Tương Đối $R(k)$ (`layout: content`)
- **Thời lượng**: ~55 giây
- **Nội dung trên slide**:
  - Công thức: $R(k)=\dfrac{\sum_{j=k+1}^{m}\sigma_j^2}{\sum_{j=1}^{m}\sigma_j^2}$.
  - Tử số: phần bị bỏ; mẫu số: toàn bộ thông tin.
  - $R(k)$ cho tỷ lệ sai sót nên dễ so sánh giữa các bộ dữ liệu.
- **Lời dẫn**: *"E_k phụ thuộc thang đo của từng bộ dữ liệu. R(k) chuẩn hóa sai số thành tỷ lệ phần trăm, giúp ta trực tiếp quyết định điểm dừng phù hợp."*

---

## Slide 5: Ba Tiêu Chí Chọn $k$ (`layout: content`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Guttman–Kaiser: giữ $\sigma_j>\bar{\sigma}$.
  - Scree của Cattell: tìm điểm khuỷu tay/elbow.
  - Ngưỡng sai số: chọn nhỏ nhất $k$ sao cho $R(k)<\text{tol}$.
  - Ngưỡng thường $0.25$ đến $0.05$.
- **Lời dẫn**: *"Có ba cách tiếp cận. Hai cách đầu dựa trên phổ giá trị kỳ dị. Cách thứ ba dùng trực tiếp mức sai số tương đối mà người phân tích chấp nhận."*

---

## Slide 6: Ví Dụ — Trung Bình $\bar{\sigma}=4.42$ (`layout: content`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Guttman–Kaiser: $\sigma_1$ gần 19 và $\sigma_2>4.42$; từ cột 3 trở đi đều thấp hơn.
  - Scree: độ giảm mạnh từ $k=1$ tới $k=2$, sau đó bắt đầu thoải.
  - Ngưỡng sai số: $k=1$ khoảng $0.15$, $k=2$ khoảng $0.08$.
- **Lời dẫn**: *"Trong ví dụ này, Guttman–Kaiser giữ hai thành phần đầu. Biểu đồ scree cũng chỉ ra điểm khuỷu tay tại k bằng 2. Theo sai số tương đối, k bằng 2 vẫn nằm trong vùng ngưỡng hợp lý."*

---

## Slide 7: Minh Họa Bằng Figure 9.7 (`layout: content`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - Hình lớn: `assets/fig-9-7.png`.
  - Hai mức đọc: phổ $\sigma_k$ ở trên; sai số tương đối $R(k)$ ở dưới.
  - Kết luận: ba cách đều hỗ trợ chọn $k=2$ trong ví dụ này.
- **Lời dẫn**: *"Figure 9.7 minh họa trực quan hai thông tin: độ đóng góp của từng thành phần và phần thông tin còn bị bỏ khi tăng k. Đây là cơ sở để quyết định k bằng 2."*

---

## Slide 8: Kết Thúc (`layout: end`)
- **Thời lượng**: ~10 giây
- **Nội dung trên slide**:
  - Dùng nền `THANK YOU !` gốc của HUST; không chèn chữ đè.
- **Lời dẫn**: *"Tóm lại, sai số tuyệt đối và sai số tương đối giúp cân bằng giữa độ gọn và độ chính xác. Tùy mục tiêu ứng dụng, ta kết hợp tiêu chí thống kê và miền ngưỡng được chấp nhận để chọn k."*
