# Kịch Bản Slide — Mục 9.2.7: Lời kết (Parting Comments)

- **Tổng thời lượng dự kiến**: ~4 phút
- **Tổng số slide**: 5 slides (tỷ lệ 16:9, mẫu HUST thuần trắng)
- **File trình chiếu**: [`slides.html`](04-ttkh/projects/repo/9-2-7/slides.html) / [`slides.pdf`](04-ttkh/projects/repo/9-2-7/slides.pdf)

---

## Slide 1: Tiêu Đề (`layout: title`)
- **Thời lượng**: ~20 giây
- **Nội dung trên slide**:
  - Tiêu đề chính: `9.2.7. Lời kết (Parting Comments)`
  - Tiêu đề phụ: `PCA — Dùng ở đâu và khi nào dễ “vấp”`
  - Thành viên thực hiện: `<Điền tên thành viên>`
- **Lời dẫn**: *"Xin chào thầy/cô và các bạn, phần 9.2.7 sẽ tổng kết phạm vi ứng dụng và những giới hạn cần lưu ý của PCA."*

---

## Slide 2: PCA Trong Nghiên Cứu Dữ Liệu Quy Mô Lớn (`layout: content`)
- **Thời lượng**: ~1 phút
- **Nội dung trên slide**:
  - PCA tìm mối liên hệ tuyến tính giữa các biến trong dữ liệu lớn.
  - Các ví dụ: MRI não, cháy rừng, biểu hiện gen và ung thư, gian lận bảo hiểm, năng lượng bền vững, thiên văn học.
  - Với dữ liệu siêu lớn: dùng thuật toán ngẫu nhiên (randomized algorithm) để tính xấp xỉ nhanh.
- **Lời dẫn**: *"PCA hữu ích khi cần nén dữ liệu, tìm cấu trúc chung và giảm số chiều trong các dữ liệu có nhiều biến. Tuy nhiên, với dữ liệu siêu lớn, khai triển chính xác có thể tốn kém nên người ta dùng thuật toán ngẫu nhiên để lấy xấp xỉ nhanh."*

---

## Slide 3: Phạm Vi Áp Dụng Dưới Dạng Sơ Đồ (`layout: content`)
- **Thời lượng**: ~45 giây
- **Nội dung trên slide**:
  - Sơ đồ: Dữ liệu nhiều chiều → PCA → Hướng chính &amp; giảm chiều → Giám sát, khoa học, y sinh hoặc vũ trụ học.
  - Nhấn mạnh từ khóa: khám phá mối liên hệ, nén dữ liệu, dự đoán/xấp xỉ.
- **Lời dẫn**: *"Ở dạng quy trình, đầu vào là dữ liệu nhiều chiều. PCA tìm các hướng biến thiên chính để có thể nén hoặc phân tích, sau đó kết quả được áp dụng trong nhiều lĩnh vực khoa học và công nghệ."*

---

## Slide 4: Hạn Chế Tuyến Tính &amp; Cách Thích Ứng (`layout: content`)
- **Thời lượng**: ~1 phút 20 giây
- **Nội dung trên slide**:
  - Giả định tuyến tính: PCA giả định quan hệ giữa các biến có thể mô tả bằng tổ hợp tuyến tính.
  - Ví dụ phi tuyến: quỹ đạo, tốc độ, vị trí và thời gian không nhất thiết liên hệ tuyến tính đơn giản.
  - Khi quan hệ phi tuyến chi phối dữ liệu: cần PCA phi tuyến hoặc phương pháp phi tuyến khác.
  - Công thức minh họa: $p = Av$ là tổ hợp tuyến tính; không mô tả trực tiếp mọi quan hệ cong/phi tuyến.
- **Lời dẫn**: *"Giới hạn lớn nhất là PCA là mô hình tuyến tính. Nếu cấu trúc dữ liệu cong hoặc quan hệ giữa các biến phi tuyến, phép chiếu tuyến tính có thể che khuất cấu trúc thực. Trong trường hợp đó, cần PCA phi tuyến hoặc các kỹ thuật phi tuyến phù hợp hơn."*

---

## Slide 5: Kết Thúc (`layout: end`)
- **Thời lượng**: ~10 giây
- **Nội dung trên slide**:
  - Dùng nền `THANK YOU !` gốc của HUST.
- **Lời dẫn**: *"Tóm lại, PCA rất mạnh trong dữ liệu tuyến tính quy mô lớn, nhưng không nên áp dụng máy móc khi dữ liệu có cấu trúc phi tuyến. Cảm ơn thầy/cô và các bạn đã lắng nghe!"*
