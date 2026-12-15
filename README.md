# BTL Tính Toán Khoa Học — Mục 9.2: Principal Component Analysis (PCA)

Repository làm việc nhóm cho Bài tập lớn môn **Tính toán khoa học (SOICT — HUST)**, nội dung bám sát giáo trình **Mark H. Holmes — *Introduction to Scientific Computing and Data Analysis*** (Chương 9, Mục 9.2, trang 397–418).

> [!IMPORTANT]
> Trước khi đóng góp nội dung, mọi thành viên vui lòng đọc kỹ quy chuẩn viết báo cáo, đặt tên ảnh, gõ LaTeX và quy trình Git tại [`AGENTS.md`](AGENTS.md).

---

## Cấu Trúc Dự Án & Phân Công

| Thư mục | Mục sách | Nội dung chính | Trạng thái |
| :--- | :--- | :--- | :---: |
| [`9-2-1/`](9-2-1/) | 9.2.1 | Giới thiệu & Ví dụ Word Length | *Chờ cập nhật* |
| [`9-2-2/`](9-2-2/) | 9.2.2 | Nguyên lý PCA & Định lý 9.1 (PCD) | *Chờ cập nhật* |
| [`9-2-3/`](9-2-3/) | 9.2.3 | Các phương pháp co giãn dữ liệu (Scaling) | *Chờ cập nhật* |
| [`9-2-4/`](9-2-4/) | **9.2.4** | **Application: Crime Data** *(Báo cáo + Kịch bản + Slide PDF)* | **Hoàn thành** |
| [`9-2-5/`](9-2-5/) | 9.2.5 | Diễn giải hình học (3D → 2D) | *Chờ cập nhật* |
| [`9-2-6/`](9-2-6/) | 9.2.6 | Sai số xấp xỉ & Tiêu chuẩn chọn $k$ | *Chờ cập nhật* |
| [`9-2-7/`](9-2-7/) | 9.2.7 | Hạn chế của PCA | *Chờ cập nhật* |
| [`templates/`](templates/) | — | Mẫu báo cáo & mẫu kịch bản slide | **Sẵn sàng** |
| [`slides/`](slides/) | — | Bộ sinh Slide HUST 16:9 (HTML/CSS + KaTeX + `build_pdf.py`) | **Sẵn sàng** |

---

## Hướng Dẫn Nhanh Cho Thành Viên Mới

1. **Tạo thư mục phần của bạn** (ví dụ `9-2-1/`):
   ```bash
   mkdir -p 9-2-1/assets
   cp templates/report-template.md 9-2-1/README.md
   cp templates/slide-script-template.md 9-2-1/slide-script.md
   ```
2. **Thêm ảnh cắt từ sách** vào `9-2-1/assets/` theo đúng tên `fig-9-x.png`, `table-9-x.png`.
3. **Tạo Slide HUST 16:9 & Xuất PDF**:
   - Copy `slides/slide-template.html` sang `9-2-1/slides.html` (trỏ CSS về `../slides/hust-slide.css` hoặc tham khảo [`9-2-4/slides.html`](04-ttkh/projects/repo/9-2-4/slides.html)).
   - Chạy lệnh xuất PDF bằng Chromium headless:
     ```bash
     python3 slides/build_pdf.py 9-2-1/slides.html 9-2-1/slides.pdf
     ```
4. **Commit & Push** đúng thư mục của mình:
   ```bash
   git add 9-2-1/
   git commit -m "docs(9-2-1): add report, slide script and slides"
   git pull --rebase origin main && git push origin main
   ```
