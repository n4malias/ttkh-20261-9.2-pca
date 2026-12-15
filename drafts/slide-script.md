# Kịch Bản Chi Tiết Slide LaTeX Beamer — Principal Component Analysis (PCA)

> **Trạng thái**: Bản nháp kịch bản (Bước 1/3) — Chờ duyệt trước khi tải dữ liệu/chạy thực nghiệm và dựng slide LaTeX (`repo/slides/`).
> **Thiết kế mục tiêu**: LaTeX Beamer dùng theme `beamerthemeHUST` — bảng màu **HUST Red (`#CE1628`)**, tỷ lệ `16:9`, **16 slide** (~10–15 phút thuyết trình).
> **Phong cách**: **Lai (Hybrid)** — ít chữ, bố cục thoáng đẹp nhưng có **Hộp neo / "Mớm kiến thức"** (công thức chốt hoặc 3 từ khóa cốt lõi trong Beamer `block`/`alertblock`) giúp người trình bày nhìn lướt 1 giây là nhớ ngay ý nói.
> **Cấu trúc bắt buộc (theo yêu cầu giảng viên)**: `I. Đang làm gì?` $\rightarrow$ `II. Cách làm?` $\rightarrow$ `III. Kết quả?` (kèm liên hệ ngắn gọn tới kiến thức đã học trên lớp TTKH).

---

## Tổng Quan Luồng 16 Slide

| Phần | Slide | Tiêu đề ngắn | Trọng tâm hiển thị | Thời lượng |
| :--- | :---: | :--- | :--- | :---: |
| **Mở đầu** | 1 | Trang bìa HUST Red | Tên đề tài, thành viên `[Placeholder]`, GVHD | 0.5' |
| | 2 | Nội dung trình bày | 3 chặng: Đang làm gì? $\to$ Cách làm? $\to$ Kết quả? | 0.5' |
| **I. Đang làm gì?** | 3 | Bài toán giảm chiều dữ liệu | $\mathbb{R}^m \to \mathbb{R}^k$, động lực & ứng dụng | 0.8' |
| | 4 | OLS (trên lớp) vs PCA | Sai số đứng vs vuông góc, công thức `(9.3)`, Hình | 1.0' |
| | 5 | Lịch sử & Mục tiêu đề tài | Pearson–Hotelling–SVD & phạm vi báo cáo | 0.7' |
| **II. Cách làm?** | 6 | Bước 1: Quy tâm & Co giãn $S_j$ | Lệch đơn vị, bảng 4 kiểu Scaling, Autoscaling | 1.0' |
| | 7 | Bước 2: Tối ưu & Định lý 9.1 (PCD) | Pythagoras $\to$ Lagrange $\to$ Trị riêng $P^T P$ | 1.2' |
| | 8 | Bước 3: SVD & Thuật toán số | $P = U\Sigma V^T$, tránh $\kappa(P^T P)=\kappa(P)^2$ | 1.0' |
| | 9 | Diễn giải hình học (3D $\to$ 2D) | Tịnh tiến + Xoay trục ellipsoid, Hình 3D | 0.8' |
| | 10 | Sai số $R(k)$ & Chọn số chiều $k$ | $\|P\|_F^2 = \sum\sigma_j^2$, công thức `(9.25)`, 3 tiêu chuẩn | 1.0' |
| **III. Kết quả?** | 11 | Dữ liệu Crime Data & Train/Test | 105 thành phố, 8 biến, chống Data Leakage | 0.8' |
| | 12 | Phổ $\sigma_k$, $R(k)$ & Vai trò Scaling | Scree plot + bảng tác động Scaling $\to k=2$ | 1.0' |
| | 13 | Thực nghiệm 1: Xấp xỉ 1-D (`Murder`) | Công thức $a_i = v_{i1}/v_{21}$ + biểu đồ 1-D | 1.0' |
| | 14 | Thực nghiệm 2: Xấp xỉ 7-D `(9.22)–(9.23)` | Hệ $7\times 7$ + đối chiếu `Vehicle Theft` vs `Murder` | 1.0' |
| | 15 | Hạn chế của PCA & Kết luận | Tuyến tính ($v = \Delta x/\Delta t$), ngoại lai & 3 ý chốt | 1.0' |
| **Kết thúc** | 16 | Trang kết HUST (`THANK YOU !`) | Nền gốc HUST, không viết chữ đè | 0.2' |

---

## Kịch Bản Chi Tiết Từng Slide

### Slide 1 — Trang Bìa (Title Slide)
- **Thời lượng**: 30 giây
- **Bố cục**: Frame bìa chuẩn `beamerthemeHUST` (`[red, 169]`), căn lề trái vùng trắng.
- **Nội dung hiển thị**:
  - **Tiêu đề chính**: PHÂN TÍCH THÀNH PHẦN CHÍNH (PCA)
  - **Phụ đề**: Cơ sở Toán học, Chứng minh Thuật toán & Ứng dụng Crime Data *(Holmes, Mục 9.2)*
  - **Thông tin**: Học phần Tính toán khoa học (SOICT – HUST) | Nhóm: `[Tên thành viên 1, ...]` | GVHD: `[Tên giảng viên]`
- **Lời thoại gợi ý**: *"Kính chào thầy/cô và các bạn. Hôm nay nhóm trình bày báo cáo về Phương pháp Phân tích Thành phần Chính (PCA) theo giáo trình Mark H. Holmes, gồm 3 phần: Chúng ta đang giải quyết bài toán gì, Cách làm bằng toán học ra sao, và Kết quả thực nghiệm trên dữ liệu tội phạm."*

---

### Slide 2 — Mục Lục Trình Bày (Outline)
- **Thời lượng**: 30 giây
- **Bố cục**: 3 khối ngang (3 Beamer `block` đánh số I, II, III) nối mũi tên tiến trình.
- **Nội dung hiển thị**:
  1. **I. Đang làm gì?** — Bài toán giảm chiều, hồi quy trực giao và mục tiêu nghiên cứu.
  2. **II. Cách làm?** — Tiền xử lý, Định lý 9.1 (PCD), SVD và tiêu chuẩn chọn $k$.
  3. **III. Kết quả?** — Thực nghiệm Crime Data (1-D, 7-D, Scaling), hạn chế và kết luận.
- **Hộp neo ("Mớm kiến thức")**: `Dữ liệu m chiều` $\xrightarrow{\text{Quy tâm + Co giãn}}$ `SVD (P = UΣV^T)` $\xrightarrow{\text{Giữ k trục}}$ `Xấp xỉ tối ưu`
- **Lời thoại gợi ý**: *"Bài trình bày đi qua 3 câu hỏi cốt lõi: Đang làm bài toán gì, Cách giải quyết bằng đại số tuyến tính và SVD như thế nào, và Kết quả kiểm chứng trên bộ dữ liệu thực tế ra sao."*

---

## PHẦN I. ĐANG LÀM GÌ?

### Slide 3 — Bài Toán Giảm Chiều Dữ Liệu & Động Lực
- **Thời lượng**: 45 giây
- **Bố cục**: Cột trái (ý ngắn + ứng dụng) | Cột phải (Alertblock neo công thức ánh xạ).
- **Nội dung trên slide**:
  - Dữ liệu thực tế $P \in \mathbb{R}^{n \times m}$ có nhiều biến tương quan $\to$ dư thừa, khó trực quan hóa, dễ nhiễu.
  - **Bài toán**: Tìm không gian con $k$ chiều ($k \ll m$) đi qua gốc tọa độ "bám sát" đám mây điểm nhất.
  - **Ứng dụng**: Nén dữ liệu, lọc nhiễu, phân tích kinh tế–xã hội (Crime Data), nhận dạng ảnh.
- **Hộp neo ("Mớm kiến thức")**:
  - **Từ khóa**: *Đa cộng tuyến $\cdot$ Không gian con $k$-D $\cdot$ Bảo toàn thông tin*
  - **Ánh xạ**: $p_i \in \mathbb{R}^m \;\longmapsto\; \hat{p}_i = \sum_{j=1}^k \alpha_{ij} v_j \in \mathbb{R}^k$
- **Lời thoại gợi ý**: *"Khi dữ liệu có hàng chục hay hàng trăm biến tương quan nhau, ta cần nén từ m chiều xuống k chiều mà ít mất thông tin nhất. Điểm mấu chốt của PCA là chiếu dữ liệu lên một mặt phẳng k chiều đi qua gốc tọa độ sao cho giữ lại được tối đa cấu trúc phân tán."*

---

### Slide 4 — Liên Hệ Bài Học Trên Lớp: OLS vs. PCA
- **Thời lượng**: 1 phút
- **Bố cục**: Cột trái (Hình `fig1_ols_vs_pca.png` to rõ) | Cột phải (So sánh 2 dòng + Công thức `(9.3)` + Box liên hệ lớp).
- **Liên hệ bài học trên lớp TTKH**:
  - **Trên lớp (Chương 3 — Đường cong khớp)**: Học hồi quy bình phương tối thiểu **OLS**, đo sai số theo **phương thẳng đứng** $\to$ phân biệt biến độc lập/phụ thuộc.
  - **Trong PCA (Holmes 9.2.1)**: Hai biến bình đẳng $\to$ đo khoảng cách **vuông góc** tới đường thẳng/siêu phẳng!
- **Nội dung trên slide**:
  - OLS cho đường khớp $W$ theo $L$ **khác** $L$ theo $W$ (bất đối xứng).
  - Hồi quy trực giao tối thiểu hóa hàm sai số `(9.3)`:
    $$E(\alpha, \beta) = \frac{1}{1+\alpha^2}\sum_{i=1}^n (\alpha L_i + \beta - W_i)^2 \tag{9.3}$$
- **Hộp neo ("Mớm kiến thức")**: `OLS = Sai số ĐỨNG (có y mục tiêu)` $\;\neq\;$ `PCA = Sai số VUÔNG GÓC (các biến bình đẳng)`
- **Hình minh họa**: `fig1_ols_vs_pca.png` (trực quan 2 hình đặt cạnh nhau).
- **Lời thoại gợi ý**: *"Ở Chương 3 trên lớp, ta đã học hồi quy OLS tối thiểu hóa sai số đứng, điều này ngầm coi một biến là đầu vào và biến kia là đầu ra. Nhưng với PCA, mọi biến đều bình đẳng, nên ta tối thiểu hóa khoảng cách vuông góc như hình bên phải."*

---

### Slide 5 — Lịch Sử & Mục Tiêu Báo Cáo
- **Thời lượng**: 40 giây
- **Bố cục**: Timeline ngang 3 mốc trên + 1 Block mục tiêu bên dưới.
- **Nội dung trên slide**:
  - **1901 — Karl Pearson**: Bài toán tìm đường/mặt phẳng gần nhất theo nghĩa trực giao.
  - **1933 — Harold Hotelling**: Cực đại hóa phương sai các tổ hợp tuyến tính (*Principal Components*).
  - **Hiện đại — SVD**: Thuật toán số ổn định (Golub–Kahan) tránh tính ma trận hiệp phương sai bình phương.
- **Hộp neo ("Mớm kiến thức")**: **Mục tiêu bài làm**: (1) Chứng minh chặt chẽ Định lý 9.1 & $R(k)$ $\cdot$ (2) Thực nghiệm Crime Data chuẩn Holmes.
- **Lời thoại gợi ý**: *"Phương pháp này xuất phát từ ý tưởng hình học của Pearson năm 1901, được Hotelling hoàn thiện theo hướng phương sai năm 1933, và ngày nay được tính toán ổn định bằng SVD. Nhóm tập trung chứng minh chặt chẽ lý thuyết và kiểm chứng thực nghiệm trên bộ dữ liệu Crime Data."*

---

## PHẦN II. CÁCH LÀM?

### Slide 6 — Bước 1: Tiền Xử Lý — Quy Tâm & Co Giãn ($S_j$)
- **Thời lượng**: 1 phút
- **Bố cục**: Trên (Công thức 2 bước $q_{ij} \to c_{ij} \to p_{ij}$) | Dưới (Bảng gọn 4 phương pháp $S_j$ + Alertblock cảnh báo).
- **Nội dung trên slide**:
  - **Quy tâm**: $c_{ij} = q_{ij} - \bar{q}_j \implies$ đưa trọng tâm về $O(0,\dots,0)$, bỏ hệ số chặn.
  - **Co giãn**: $p_{ij} = \frac{c_{ij}}{S_j}$ ($S_j$ cùng đơn vị với $q_j \implies P$ **vô thứ nguyên**).
  - Bảng tóm tắt $S_j$: $L_1$ trung bình | $L_\infty$ (Word Length 9.2.1) | **Autoscaling** $\frac{1}{\sqrt{n-1}}\|c_j\|_2$ (Crime Data 9.2.4) | Range.
- **Hộp neo ("Mớm kiến thức")**: `Không co giãn` $\implies$ biến có đơn vị lớn (`Population`) **nuốt chửng** hướng trục chính $v_1$!
- **Lời thoại gợi ý**: *"Trước khi chạy PCA, ta phải quy tâm để đám mây đi qua gốc tọa độ, và chia cho hệ số co giãn S_j cùng đơn vị. Nếu quên co giãn khi một cột tính bằng triệu dân còn cột kia chỉ vài chục ca, biến lớn sẽ áp đảo hoàn toàn trục chính đầu tiên."*

---

### Slide 7 — Bước 2: Tối Ưu Hóa & Định Lý 9.1 (PCD)
- **Thời lượng**: 1 phút 15 giây
- **Bố cục**: Cột trái (Chuỗi suy diễn 3 bước từ Pythagoras $\to$ Lagrange) | Cột phải (Block Định lý 9.1 + Box liên hệ lớp).
- **Liên hệ bài học trên lớp TTKH**:
  - **Trên lớp (Chương 7)**: Tối ưu **không ràng buộc** ($\nabla f(x) = 0$).
  - **Ở đây**: Tối ưu **có ràng buộc** $\|v_1\|_2^2 = 1 \implies$ dùng **nhân tử Lagrange** dẫn về bài toán trị riêng!
- **Nội dung trên slide**:
  1. **Pythagoras ($k=1$)**: $d_i^2 = \|p_i\|_2^2 - (p_i\cdot v_1)^2 \implies E_1(v_1) = \|P\|_F^2 - v_1^T(P^T P)v_1$.
  2. **Hàm Lagrange**: $\mathcal{L}(v_1, \lambda_1) = E_1(v_1) + \lambda_1(v_1^T v_1 - 1)$.
  3. **Điều kiện dừng ($\nabla_{v_1}\mathcal{L} = 0$)**:
     $$(P^T P)v_1 = \lambda_1 v_1 \implies E_{1,\min} = \|P\|_F^2 - \lambda_{\max}$$
  - Quy nạp cho $k$ chiều: Chọn $k$ vector riêng $v_1, \dots, v_k$ ứng với $k$ trị riêng lớn nhất.
- **Hộp neo ("Mớm kiến thức")**: **MIN sai số vuông góc $E_k$** $\;\Longleftrightarrow\;$ **MAX phương sai hình chiếu** $\;\Longleftrightarrow\;$ **Vector riêng của $P^T P$**
- **Lời thoại gợi ý**: *"Khác với tối ưu không ràng buộc ở Chương 7, ở đây ta phải khóa độ dài vector trục chính bằng 1. Áp dụng định lý Pythagoras và nhân tử Lagrange, điều kiện cực tiểu biến ngay thành phương trình trị riêng của ma trận đối xứng P^T P."*

---

### Slide 8 — Bước 3: Kết Nối SVD & Thuật Toán Tính Toán
- **Thời lượng**: 1 phút
- **Bố cục**: Cột trái (Quan hệ SVD $\leftrightarrow P^T P$ + Mã giả 4 dòng) | Cột phải (Alertblock liên hệ Chương 2 TTKH).
- **Liên hệ bài học trên lớp TTKH**:
  - **Trên lớp (Chương 2)**: Chuẩn ma trận & **Số điều kiện $\kappa(A)$** (đo độ nhạy sai số làm tròn).
  - **Thực tế tính số**: Tránh lập $P^T P$ vì $\kappa(P^T P) = \kappa(P)^2$ $\to$ **dùng SVD trực tiếp trên $P$**!
- **Nội dung trên slide**:
  - Khai triển $P = U\Sigma V^T \implies P^T P = V(\Sigma^T \Sigma)V^T \implies \lambda_j = \sigma_j^2$ và cột của $V$ là trục chính.
  - **Pipeline 4 bước**: (1) Chuẩn hóa $P$ $\to$ (2) SVD $P = U\Sigma V^T$ $\to$ (3) Chọn $k$ $\to$ (4) Chiếu $Z_k = P V_k$.
- **Hộp neo ("Mớm kiến thức")**:
  - **$\sigma_j$**: độ dài bán trục (bậc 1) $\cdot$ **$\lambda_j = \sigma_j^2$**: năng lượng / phương sai (bậc 2).
  - **SVD trên $P$**: bảo toàn chữ số có nghĩa cho các $\sigma_j$ nhỏ.
- **Lời thoại gợi ý**: *"Từ khai triển SVD P = U Sigma V^T, ta thu được ngay ma trận trục chính V và các giá trị kỳ dị sigma_j = căn lambda_j. Nhờ kiến thức về số điều kiện ở Chương 2, ta chạy SVD trực tiếp trên P thay vì nhân P^T P để không bị bình phương số điều kiện gây mất chính xác."*

---

### Slide 9 — Diễn Giải Hình Học (Xoay Trục 3D $\rightarrow$ 2D)
- **Thời lượng**: 45 giây
- **Bố cục**: Cột trái (Hình `fig3_svd_ellipsoid.png` kích thước lớn) | Cột phải (3 ý ngắn gọn + Block neo).
- **Nội dung trên slide**:
  - Đám mây điểm 3D có dạng **khối bầu dục (ellipsoid)**.
  - **2 phép biến hình cứng**:
    1. *Tịnh tiến* (quy tâm) trọng tâm về gốc $O$.
    2. *Xoay hệ trục* ($V$) để $v_1$ dọc trục dài nhất, $v_2$ trục dài nhì, $v_3$ dọc độ dày mỏng nhất.
  - Nếu $\sigma_3 \ll \sigma_1, \sigma_2$: chiếu xuống mặt phẳng $(v_1, v_2)$ mà hầu như không mất thông tin.
- **Hộp neo ("Mớm kiến thức")**: `PCA về hình học` = **Dời gốc $O$** + **Xoay trục theo thân ellipsoid** + **Cắt trục mỏng nhất**
- **Hình minh họa**: `fig3_svd_ellipsoid.png` (đối chiếu Hình 9.3 / 9.6).
- **Lời thoại gợi ý**: *"Về mặt trực quan, PCA chỉ làm đúng hai phép biến hình cứng: dời tâm đám mây về gốc tọa độ, rồi xoay hệ trục sao cho trục v1 ôm dọc chiều dài nhất của khối ellipsoid. Khi trục thứ ba quá mỏng, ta bỏ nó để ép dữ liệu từ 3D xuống mặt phẳng 2D."*

---

### Slide 10 — Đánh Giá Sai Số $R(k)$ & Tiêu Chuẩn Chọn $k$
- **Thời lượng**: 1 phút
- **Bố cục**: Trên (Đẳng thức Frobenius + Công thức `(9.25)`) | Dưới (3 cột nhỏ cho 3 tiêu chuẩn chọn $k$).
- **Liên hệ bài học trên lớp TTKH**:
  - **Trên lớp (Chương 2)**: **Chuẩn Frobenius $\|P\|_F$** (chuẩn không cảm sinh từ chuẩn vector).
  - **Trong PCA**: $\|P\|_F^2 = \sum_{j=1}^m \sigma_j^2$ đóng vai trò **Tổng năng lượng bảo toàn**!
- **Nội dung trên slide**:
  - Sai số tương đối khi giữ $k$ chiều (công thức `(9.25)`):
    $$R(k) = \frac{\sigma_{k+1}^2 + \cdots + \sigma_m^2}{\sigma_1^2 + \cdots + \sigma_m^2} = \frac{E_k}{\|P\|_F^2}$$
  - **3 tiêu chuẩn chọn $k$**:
    1. *Guttman–Kaiser*: giữ $\sigma_j > \bar{\sigma}$ (tương đương $\lambda_j > 1$ trên ma trận tương quan).
    2. *Cattell's Scree Test*: tìm "điểm khuỷu tay" trên đồ thị $\sigma_k$.
    3. *Ngưỡng $R(k) < \text{tol}$*: giữ lại $75\%\text{–}95\%$ phương sai ($\text{tol} \in [0.05, 0.25]$).
- **Hộp neo ("Mớm kiến thức")**: **Mất mát tính theo BÌNH PHƯƠNG $\sigma_j^2$** (không phải $\sigma_j$!) — Giữ lại = $1 - R(k)$.
- **Lời thoại gợi ý**: *"Sử dụng chuẩn Frobenius đã học ở Chương 2, tổng bình phương các phần tử của P bằng đúng tổng bình phương các giá trị kỳ dị. Nhờ đó ta định lượng chính xác tỷ lệ thông tin mất đi R(k) theo bình phương sigma, và chọn k dựa vào Guttman-Kaiser, điểm khuỷu tay hoặc ngưỡng R(k)."*

---

## PHẦN III. KẾT QUẢ?

### Slide 11 — Tập Dữ Liệu Crime Data & Quy Trình Train / Test
- **Thời lượng**: 45 giây
- **Bố cục**: Cột trái (Thông số tập dữ liệu + 8 biến) | Cột phải (Sơ đồ quy trình Train/Test + Cảnh báo Data Leakage).
- **Nội dung trên slide**:
  - **Nguồn**: Dữ liệu tội phạm 2009 (*U.S. Census Bureau*, Holmes 9.2.4, Bảng 9.4) — **105 thành phố lớn nhất Hoa Kỳ** *(loại 3 thành phố thiếu dữ liệu)*, **$m = 8$ biến**:
    `Population`, `Murder`, `Rape`, `Robbery`, `Assault`, `Burglary`, `Larceny`, `Vehicle Theft`.
  - **Môi trường**: Python (`numpy`, `pandas`, `matplotlib`), chuẩn hóa **Autoscaling**.
  - **Tách Train / Test**: Tính $\bar{q}_j, S_j, V$ **chỉ trên Train**; áp dụng nguyên $\bar{q}_j^{\text{train}}, S_j^{\text{train}}$ để chuẩn hóa **Test**.
- **Hộp neo ("Mớm kiến thức")**: **Chống rò rỉ dữ liệu (Data Leakage)**: Tuyệt đối không tính lại $\bar{q}_j, S_j$ trên tập Test!
- **Lời thoại gợi ý**: *"Sang phần thực nghiệm, nhóm sử dụng bộ dữ liệu tội phạm năm 2009 của 105 thành phố Mỹ với 8 biến. Để đánh giá khách quan, ta chia tập Train/Test và áp dụng đúng trung bình, độ lệch chuẩn của tập Train cho tập Test để tránh rò rỉ dữ liệu."*

---

### Slide 12 — Kết Quả Phổ $\sigma_k$, $R(k)$ & Độ Nhạy Scaling
- **Thời lượng**: 1 phút
- **Bố cục**: Cột trái (Hình `fig4_crime_scree_rk.png` đối chiếu Hình 9.7) | Cột phải (Bảng so sánh Scaling + Chọn $k=2$).
- **Nội dung trên slide**:
  - **Scree & Guttman–Kaiser**: $\bar{\sigma}$ cắt giữa thành phần 2 và 3 $\implies$ chọn **$k = 2$** (giữ phần lớn phương sai dữ liệu).
  - **So sánh Scaling** *(bảng số thực nghiệm chạy từ Python)*:
    - *Không Scaling*: `Population` chiếm gần $100\%$ phương sai ($R(1) \approx 0$), bỏ qua mọi loại tội phạm.
    - *Autoscaling*: cân bằng đóng góp của cả 8 biến $\implies$ phân tách rõ cấu trúc ẩn.
- **Hộp neo ("Mớm kiến thức")**: **Scree + Guttman–Kaiser $\implies k = 2$** $\cdot$ **Autoscaling bắt buộc vì `Population` $\gg$ `Murder`**
- **Hình minh họa**: `fig4_crime_scree_rk.png`.
- **Lời thoại gợi ý**: *"Đồ thị phổ giá trị kỳ dị cho thấy điểm khuỷu tay và đường trung bình Guttman-Kaiser đều hội tụ tại k = 2 thành phần chính. Bảng đối chiếu bên phải cũng chứng minh nếu không dùng Autoscaling, biến Dân số sẽ chiếm gần trọn phương sai và làm mô hình vô nghĩa."*

---

### Slide 13 — Thực Nghiệm 1: Xấp Xỉ 1-D (Dùng `Murder` Dự Đoán)
- **Thời lượng**: 1 phút
- **Bố cục**: Cột trái (Hình `fig5_crime_1d.png` đối chiếu Hình 9.4) | Cột phải (Công thức $k=1$ + Phân tích tốt/kém).
- **Nội dung trên slide**:
  - Xấp xỉ 1-D: $p \approx \alpha v_1$. Biết `Murder` ($p_2$) $\implies \alpha = \frac{p_2}{v_{21}} \implies p_i \approx \frac{v_{i1}}{v_{21}} p_2$.
  - **Kết quả trên tập Test**:
    - Dự đoán **tốt**: `Assault`, `Population` (cùng nhóm tội phạm bạo lực trên trục $v_1$).
    - Dự đoán **kém (phân tán rộng)**: `Robbery`, `Burglary`, `Vehicle Theft` (chịu ảnh hưởng bởi $v_2, v_3$).
- **Hộp neo ("Mớm kiến thức")**: **`1-D (v_1)` = Trục bạo lực** $\implies$ chỉ đoán tốt `Assault`, chưa đủ cho tội phạm tài sản!
- **Hình minh họa**: `fig5_crime_1d.png`.
- **Lời thoại gợi ý**: *"Ở thí nghiệm 1-D, giả sử ta chỉ biết tỷ lệ Murder của một thành phố mới và dùng trục v1 để suy ra 7 biến còn lại. Kết quả trên tập Test cho thấy dự đoán khá sát với Assault nhưng phân tán mạnh ở nhóm trộm cắp tài sản — chứng tỏ 1 chiều là chưa đủ."*

---

### Slide 14 — Thực Nghiệm 2: Xấp Xỉ 7-D (Công Thức `(9.22)–(9.23)`)
- **Thời lượng**: 1 phút
- **Bố cục**: Cột trái (Ma trận `(9.22)` & Hệ rút gọn `(9.23)` ngắn gọn) | Cột phải (Hình `fig6_crime_7d.png` đối chiếu Hình 9.5 + Nhận xét).
- **Nội dung trên slide**:
  - Giữ $k = 7$ trục (bỏ $v_8$), đổi biến cần đoán lên $p_1$:
    $$p_{\text{dưới}} = V_{\text{dưới}}\alpha \implies \alpha = V_{\text{dưới}}^{-1}p_{\text{dưới}} \implies p_1 = \sum_{j=2}^8 a_j p_j \tag{9.23}$$
  - **Kết quả trên tập Test** (đối chiếu đường chuẩn $y = x$):
    - `Vehicle Theft`: cải thiện vượt bậc, bám sát đường chéo $y = x$.
    - `Murder`: sai số vẫn lớn $\implies$ mang thông tin đặc thù ở $v_8$ hoặc quan hệ phi tuyến.
- **Hộp neo ("Mớm kiến thức")**: **Tại sao bỏ $v_8$?** Giữ đủ 8 trục thì $V$ khả nghịch $\to$ *không có ràng buộc để suy $p_1$ từ 7 biến kia!*
- **Hình minh họa**: `fig6_crime_7d.png`.
- **Lời thoại gợi ý**: *"Khi nâng lên xấp xỉ 7 chiều bằng cách loại bỏ chiều nhiễu nhỏ nhất v8, ta thu được ràng buộc tuyến tính (9.23) để dự đoán 1 biến từ 7 biến còn lại. Trên tập Test, Vehicle Theft bám rất sát đường chuẩn y = x, trong khi Murder vẫn lệch vì mang yếu tố đặc thù không nằm trên siêu phẳng 7 chiều."*

---

### Slide 15 — Hạn Chế Của PCA & Kết Luận
- **Thời lượng**: 1 phút
- **Bố cục**: Cột trái (Alertblock Hạn chế PCA — Mục 9.2.7) | Cột phải (Block Kết luận tổng quát — 3 ý chốt).
- **Nội dung trên slide**:
  - **Hạn chế của PCA**:
    1. *Giả định tuyến tính*: Thất bại với quan hệ phi tuyến (ví dụ Holmes tr. 417: $v \approx \Delta x/\Delta t$ giữa vận tốc–vị trí–thời gian).
    2. *Nhạy với ngoại lai (outliers)* do tối thiểu hóa bình phương sai số $L_2$.
    3. *Mất khả năng diễn giải trực tiếp* & *không giám sát* (bỏ qua biến mục tiêu).
    - *Mở rộng*: Kernel PCA, Isomap, Diffusion Maps, Randomized PCA.
  - **Kết luận**:
    1. Chứng minh chặt chẽ PCA quy về SVD qua Lagrange & Định lý Phổ.
    2. Thực nghiệm Crime Data khẳng định vai trò sống còn của Autoscaling & chọn $k=2$.
    3. Hiểu rõ ranh giới tuyến tính giúp áp dụng đúng mô hình cho dữ liệu thực tế.
- **Hộp neo ("Mớm kiến thức")**: **PCA mạnh về giảm chiều & lọc nhiễu tuyến tính** $\cdot$ **Cần phi tuyến $\to$ Kernel PCA / Isomap**
- **Lời thoại gợi ý**: *"Cuối cùng, điểm yếu lớn nhất của PCA là giả định tuyến tính và nhạy với ngoại lai, ví dụ như quan hệ vận tốc-quãng đường-thời gian không thể ép vào một mặt phẳng. Tóm lại, báo cáo đã chứng minh đầy đủ nền tảng toán học của PCA qua SVD, thực nghiệm thành công trên Crime Data và chỉ ra ranh giới áp dụng của phương pháp."*

---

### Slide 16 — Trang Kết (End Slide)
- **Thời lượng**: 15 giây
- **Bố cục**: Trang kết `end` gốc của `beamerthemeHUST` (`THANK YOU !`), **tuyệt đối không viết chữ đè lên hình nền**.
- **Lời thoại gợi ý**: *"Phần trình bày của nhóm đến đây là kết thúc. Cảm ơn thầy/cô và các bạn đã lắng nghe, nhóm rất mong nhận được câu hỏi và góp ý."*
