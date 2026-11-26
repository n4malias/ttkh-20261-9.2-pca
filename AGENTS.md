# AGENTS.md — Quy Chuẩn Viết Báo Cáo & Làm Việc Nhóm

Tài liệu này quy định các tiêu chuẩn bắt buộc cho tất cả thành viên (và AI Agent hỗ trợ) khi đóng góp nội dung vào repository **BTL Tính toán khoa học — Mục 9.2: Principal Component Analysis (PCA)** (theo sách *Mark H. Holmes — Introduction to Scientific Computing and Data Analysis*, Chương 9, Mục 9.2).

---

## 1. Cấu Trúc Thư Mục Độc Lập Theo Mục

Mỗi mục nhỏ trong 9.2 được quản lý trong **một thư mục riêng** (`9-2-1/`, `9-2-2/`, ..., `9-2-4/`, ...) để các thành viên làm việc và push code độc lập, không xung đột:

```text
9-2-x/
├── README.md          # Báo cáo chi tiết của mục (theo templates/report-template.md)
├── slide-script.md    # Kịch bản thuyết trình từng slide (theo templates/slide-script-template.md)
├── slides.html        # Slide trình chiếu HTML (sinh từ templates/hust-slide-kit/)
├── slides.pdf         # Bản xuất PDF 16:9 từ slides.html
└── assets/            # Toàn bộ hình ảnh, bảng biểu cắt từ sách của riêng mục này
```

- **Không** lưu ảnh của mục mình vào thư mục gốc hay thư mục của mục khác.
- **Không** sửa đổi `AGENTS.md`, `README.md` (root), hoặc `templates/` khi chưa thống nhất với cả nhóm.

---

## 2. Quy Chuẩn Hình Ảnh, Bảng Biểu & Sơ Đồ

1. **Biểu đồ từ sách**:
   - Lấy trực tiếp từ ảnh cắt màn hình sắc nét trong sách *Mark H. Holmes*.
   - Đặt tên file thống nhất theo số hiệu trong sách (chữ thường, dùng dấu gạch ngang):
     - Ví dụ: `fig-9-1.png`, `fig-9-4.png`, `fig-9-5.png`, `fig-9-7.png`.
2. **Bảng số liệu (Tables)**:
   - Các bảng số liệu lớn hoặc bảng mẫu từ sách chụp màn hình thành ảnh rõ nét, đặt tên theo số hiệu bảng:
     - Ví dụ: `table-9-1.png`, `table-9-4.png`.
   - Các bảng tổng hợp ngắn tự lập (như bảng tóm tắt tiêu chuẩn chọn $k$) có thể viết trực tiếp bằng bảng Markdown.
3. **Sơ đồ quy trình / Luồng xử lý**:
   - Ưu tiên vẽ bằng khối ```` ```mermaid ```` trực tiếp trong Markdown (và trong `slides.html`) để dễ chỉnh sửa và sắc nét.
4. **Đường dẫn nhúng ảnh**:
   - Luôn dùng đường dẫn tương đối từ file `.md` trong thư mục mục đó:
     ```markdown
     ![Figure 9.4: Mô tả ngắn gọn (Sách Holmes, tr. 412)](assets/fig-9-4.png)
     ```

---

## 3. Quy Chuẩn Công Thức Toán Học (Bắt Buộc LaTeX)

1. **Tuyệt đối KHÔNG dùng ảnh chụp cho công thức toán học**:
   - Mọi vector, ma trận, phương trình, hệ phương trình phải gõ bằng **LaTeX** (`$...$` cho inline và `$$...$$` cho block) để đảm bảo hiển thị sắc nét trên Markdown, GitHub và Slide HTML/PDF.
2. **Đánh số biểu thức giống hệt sách để tham chiếu chéo**:
   - Sử dụng `\tag{...}` cho các phương trình được đánh số trong sách *Mark H. Holmes*.
   - Ví dụ:
     ```latex
     $$
     p_1 = a_2 p_2 + a_3 p_3 + \cdots + a_8 p_8 \tag{9.23}
     $$
     ```
   - Khi nhắc lại trong văn bản, ghi rõ số hiệu: *"Từ công thức `(9.22)`..."* hoặc *"Theo phương trình (9.23)..."*.

---

## 4. Quy Chuẩn Nội Dung Báo Cáo & Kịch Bản Slide

1. **Template bắt buộc**:
   - Tạo `README.md` theo khung [`templates/report-template.md`](templates/report-template.md).
   - Tạo `slide-script.md` theo khung [`templates/slide-script-template.md`](templates/slide-script-template.md).
   - Tạo slide trình chiếu từ bộ sinh chung [`slides/`](slides/) (`slides/hust-slide.css`, `slides/slide-template.html`, `slides/build_pdf.py`).
2. **Quy chuẩn thiết kế Slide HUST (HTML → PDF)**:
   - **Trang bìa (Title)**: Căn lề trái trong vùng trắng bên trái (Title đỏ to, Subtitle đỏ vừa, danh sách thành viên ở dưới), không thêm badge/hộp thừa, không đè họa tiết chấm đỏ bên phải.
   - **Trang nội dung (Content)**: Tiêu đề viết bằng **chữ trắng nằm gọn trong thanh đỏ trên cùng**; vùng nội dung bên dưới **thuần trắng** (không khung xám, không viền đỏ dày, không nhãn màu thừa).
   - **Cỡ chữ & Bố cục ảnh**: Viết ít chữ và giữ cỡ chữ to rõ (`22–28px`). Nếu slide có bảng/ảnh lớn hoặc sơ đồ Mermaid, **tách thành slide nội dung & slide minh họa riêng** để ảnh và chữ đều to, cân đối.
   - **Trang cuối (End)**: Dùng ảnh nền `THANK YOU !` gốc của HUST, **không viết chữ đè lên**.
3. **Ngôn ngữ & Thuật ngữ**:
   - Viết bằng **Tiếng Việt** súc tích, rõ ràng, chính xác về mặt toán học.
   - Các thuật ngữ chuyên ngành giữ nguyên tiếng Anh trong ngoặc ở lần đầu xuất hiện (ví dụ: *giá trị kỳ dị (singular value)*, *độ phân tán (scatter)*, *rò rỉ dữ liệu (data leakage)*).
3. **Kiểm tra trước khi commit**:
   - Đảm bảo không có link ảnh chết (`assets/...` tồn tại đúng tên).
   - Đảm bảo mọi công thức LaTeX đóng mở đúng cặp `$` / `$$`.
   - Nếu có `slides.html`, phải render thử ra `slides.pdf` để kiểm tra không bị tràn chữ hay lỗi font/công thức.

---

## 5. Quy Ước Git Workflow (Chống Conflict)

1. **Phân vùng sở hữu**: Mỗi thành viên chỉ tạo/chỉnh sửa các file nằm trong thư mục `9-2-x/` được phân công.
2. **Đồng bộ trước khi đẩy**:
   ```bash
   git pull --rebase origin main
   ```
3. **Quy ước Commit Message** (Conventional Commits kèm scope là mã mục):
   - `docs(9-2-4): add crime data report and figures`
   - `feat(9-2-4): add slide script and HUST pdf slides`
   - `fix(9-2-4): fix LaTeX tag (9.23) formatting`
