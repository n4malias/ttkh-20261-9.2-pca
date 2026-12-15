# Kịch Bản Slide — Mục 9.2.3: Scaling Factors

- **Tổng thời lượng dự kiến**: ~6 phút
- **Tổng số slide**: 8 slides (tỷ lệ 16:9, mẫu HUST thuần trắng)
- **File trình chiếu**: [`slides.html`](04-ttkh/projects/repo/9-2-3/slides.html) / [`slides.pdf`](04-ttkh/projects/repo/9-2-3/slides.pdf)
- **Layout HUST sử dụng**: `title`, `content-full`, `end`

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính: `9.2.3. SCALING FACTORS`
  - Tiêu đề phụ: `Vai trò của thang đo trong Phân tích thành phần chính (PCA)`
  - Thành viên thực hiện: `<Điền tên thành viên>`
- **Lời dẫn**: *"Xin chào thầy/cô và các bạn. Phần trình bày này tập trung vào các hệ số co giãn dùng để đưa những biến có đơn vị và độ lớn khác nhau về cùng thang đo trước khi thực hiện PCA."*

---

## Slide 2: Vì Sao PCA Cần Scaling? (`layout: content-full`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - PCA tìm hướng có phương sai lớn nhất; phương sai phụ thuộc vào đơn vị đo.
  - Ví dụ: chiều cao (m) có phương sai $0.01\,\mathrm{m^2}$; cân nặng (kg) có phương sai $100\,\mathrm{kg^2}$.
  - Khi chiều cao đổi sang milimét, phương sai trở thành $10{,}000\,\mathrm{mm^2}$.
  - Dữ liệu không đổi, nhưng kết quả PCA có thể thay đổi chỉ do đơn vị đo.
- **Lời dẫn**: *"PCA tối ưu theo phương sai, nên đơn vị đo có ảnh hưởng trực tiếp. Cùng một dữ liệu chiều cao có thể tạo phương sai rất khác nhau khi ghi bằng mét hoặc milimét. Do đó, biến có thang đo lớn có thể chi phối trục chính chỉ vì quy mô số, chứ không nhất thiết chứa nhiều thông tin hơn."*

---

## Slide 3: Quy Trình Tâm Hóa Và Co Giãn (`layout: content-full`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - Dữ liệu gốc: $q_{ij}$; trung bình biến $j$: $\bar q_j$.
  - Tâm hóa: $c_{ij}=q_{ij}-\bar q_j$.
  - Co giãn: $p_{ij}=c_{ij}/S_j$, với $S_j>0$.
  - Sơ đồ: dữ liệu gốc → tâm hóa → chọn $S_j$ → co giãn → PCA.
- **Lời dẫn**: *"Trước hết, ta trừ trung bình của từng biến để được cột đã tâm hóa. Tiếp theo, chia mỗi cột cho hệ số co giãn $S_j$. Việc chọn $S_j$ quyết định dữ liệu sau chuẩn hóa phản ánh độ lệch theo cách nào."*

---

## Slide 4: Các Chuẩn Vector Chọn $S_j$ (`layout: content-full`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - Chuẩn $L_1$: $S_j=\frac{1}{n}\sum_{i=1}^{n}|c_{ij}|$.
  - Chuẩn $L_2$: $S_j=\sqrt{\frac{1}{n}\sum_{i=1}^{n}c_{ij}^{2}}$.
  - Chuẩn $L_\infty$: $S_j=\max_i|c_{ij}|$.
  - Mỗi chuẩn đo độ lệch theo một quy tắc khác nhau.
- **Lời dẫn**: *"Chuẩn $L_1$ tính độ lệch tuyệt đối trung bình và ít nhạy với ngoại lai hơn chuẩn $L_2$. Chuẩn $L_2$ là căn trung bình bình phương hay độ lệch chuẩn tổng thể. Chuẩn vô hạn lấy độ lệch lớn nhất, nên bị quyết định hoàn toàn bởi điểm xa trung bình nhất."*

---

## Slide 5: Autoscaling — Chuẩn Hóa Z-score (`layout: content-full`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - $S_j=\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}c_{ij}^{2}}$.
  - Dùng mẫu số $n-1$, $S_j$ là độ lệch chuẩn mẫu (sample standard deviation).
  - Sau co giãn, phương sai mẫu của mỗi cột không hằng bằng 1.
- **Lời dẫn**: *"Autoscaling gần giống chuẩn $L_2$, nhưng dùng $n-1$ thay cho $n$ trước khi khai căn. Vì vậy $S_j$ là độ lệch chuẩn mẫu. Chia một cột cho độ lệch chuẩn mẫu sẽ đưa phương sai mẫu của cột đó về 1, với điều kiện cột không phải cột hằng."*

---

## Slide 6: Range Scaling (`layout: content-full`)
- **Thời lượng**: ~40 giây
- **Nội dung trên slide**:
  - $S_j=\max_i q_{ij}-\min_i q_{ij}$.
  - Khoảng này được tính trên dữ liệu gốc chưa tâm hóa.
  - Phù hợp khi biên độ quan sát có ý nghĩa hoặc giới hạn rõ ràng.
  - Cực trị và ngoại lai có thể làm phần lớn dữ liệu bị co lại.
- **Lời dẫn**: *"Range scaling lấy toàn bộ biên độ biến thiên của cột dữ liệu gốc. Cách này trực quan khi mỗi biến có miền giá trị tự nhiên. Tuy nhiên, một ngoại lai có thể làm khoảng biến thiên lớn bất thường và nén phần lớn các quan sát còn lại."*

---

## Slide 7: Cách Chọn Hệ Số Co Giãn (`layout: content-full`)
- **Thời lượng**: ~50 giây
- **Nội dung trên slide**:
  - $L_1$: giảm ảnh hưởng tương đối của độ lệch lớn.
  - $L_2$: chuẩn hóa theo RMS tổng thể.
  - $L_\infty$: kiểm soát độ lệch cực đại.
  - Autoscaling: cân bằng phương sai mẫu; Range: giữ ý nghĩa của biên độ.
  - Cột hằng có $S_j=0$ cần loại bỏ cột j; hệ số phải nhất quán giữa train và test.
- **Lời dẫn**: *"Không có một hệ số co giãn tốt nhất cho mọi bài toán. Lựa chọn phụ thuộc vào mức độ nhạy ngoại lai, ý nghĩa dữ liệu và mục tiêu phân tích. Nếu chia tập huấn luyện và kiểm tra, hệ số phải được tính từ tập huấn luyện rồi dùng lại cho tập kiểm tra; biến hằng cần loại bỏ hoặc xử lý riêng vì không thể chia cho 0."*

---

## Slide 8: Kết Thúc (`layout: end`)
- **Thời lượng**: ~10 giây
- **Nội dung trên slide**:
  - Dùng nền `THANK YOU !` gốc của HUST; không chèn chữ đè.
- **Lời dẫn**: *"Cảm ơn thầy cô và các bạn đã lắng nghe!"*
