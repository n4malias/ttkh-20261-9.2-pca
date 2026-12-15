# Kịch Bản Chi Tiết Báo Cáo LaTeX — Principal Component Analysis (PCA)

> **Trạng thái**: Bản nháp kịch bản (Bước 1/3) — Chờ duyệt trước khi tải dữ liệu/chạy thực nghiệm và viết bản thảo `.md` $\rightarrow$ LaTeX.
> **Nguồn chuẩn (Single Source of Truth)**: Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Chương 9, Mục 9.2 (tr. 397–418) và hệ thống ghi chú đã kiểm chứng tại `04-ttkh/projects/9.2-pca/`.
> **Yêu cầu cấu trúc**: Bám sát khung 4 phần của giảng viên (`yeu-cau-giao-vien.md`).

---

## 0. Metadata, Quy Chuẩn Định Dạng & Ký Hiệu

### 0.1. Thông số kỹ thuật bản LaTeX dự kiến (`repo/reports/`)
- **Lớp tài liệu**: `article` (hoặc `report` 1 cột chuẩn HUST/SOICT, giấy A4, lề chuẩn Việt Nam: trên/dưới `2.5 cm`, trái `3.0 cm`, phải `2.0 cm`, giãn dòng `1.25`).
- **Trang bìa & Phần đầu**: Trang bìa khung viền kép chuẩn HUST + logo, thông tin nhóm (`[Tên thành viên]`, `[MSSV]`, `[Tên GVHD]`), mục lục tự động (`\tableofcontents`).
- **Gói LaTeX trọng tâm**: `vietnam`/`babel`, `amsmath`, `amssymb`, `amsthm` (môi trường `theorem`, `proof`, `remark`), `booktabs`, `algorithm2e`/`algpseudocode`, `graphicx` (ảnh PNG 300 DPI).
- **Văn phong & Độ dài mục tiêu**: Ngắn gọn, súc tích, chính xác toán học; **không** thêm các hộp "liên hệ kiến thức trên lớp" rời rạc gây dài dòng. Trọng tâm là **công thức chuẩn xác, chứng minh đầy đủ những chỗ sách viết tắt, bảng số liệu và biểu đồ kết quả**. Tổng độ dài nội dung chính dự kiến **~10–12 trang** (chưa kể bìa, mục lục, tài liệu tham khảo).

### 0.2. Bảng quy ước ký hiệu thống nhất (theo sách Mark H. Holmes, Mục 9.2)

| Ký hiệu | Ý nghĩa | Kích thước / Miền giá trị |
| :--- | :--- | :--- |
| $q_{ij}$ | Giá trị thô của bản ghi (mẫu) thứ $i$ ở biến (feature) thứ $j$ | $i = 1,\dots,n;\; j = 1,\dots,m$ |
| $\bar{q}_j$ | Trung bình cộng cột $j$: $\bar{q}_j = \frac{1}{n}\sum_{i=1}^n q_{ij}$ | $\mathbb{R}$ |
| $c_j$ | Cột thứ $j$ sau quy tâm: $c_{ij} = q_{ij} - \bar{q}_j$ | $\mathbb{R}^n$ |
| $S_j$ | Hệ số co giãn (scaling factor) của biến $j$ (cùng thứ nguyên $q_j$) | $S_j > 0$ |
| $P$ | Ma trận dữ liệu chuẩn hóa: $p_{ij} = c_{ij} / S_j$ | $\mathbb{R}^{n \times m}$ |
| $p_i$ | Vector điểm dữ liệu (hàng thứ $i$ của $P$) trong không gian $m$ chiều *(lưu ý riêng trong Mục 9.2.4: $p = [p_1,\dots,p_8]^T$ chỉ 8 biến của một thành phố)* | $\mathbb{R}^m$ |
| $P = U\Sigma V^T$ | Khai triển giá trị kỳ dị (SVD) của $P$, $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$ | $U \in \mathbb{R}^{n\times n},\, \Sigma \in \mathbb{R}^{n\times m},\, V \in \mathbb{R}^{m\times m}$ |
| $v_j$ | Cột thứ $j$ của $V$ (thành phần chính / trục chính thứ $j$) | $\mathbb{R}^m,\; \|v_j\|_2 = 1$ |
| $\alpha_j$ | Tọa độ chiếu của một điểm $p$ lên trục $v_j$ ($\alpha_j = p \cdot v_j$) | $\mathbb{R}$ |
| $E_k$ | Tổng bình phương sai số chiếu vuông góc khi giữ $k$ thành phần chính | $\mathbb{R}_{\ge 0}$ |
| $\|P\|_F$ | Chuẩn Frobenius: $\|P\|_F = \sqrt{\sum_{i=1}^n\sum_{j=1}^m p_{ij}^2}$ | $\mathbb{R}_{\ge 0}$ |
| $R(k)$ | Sai số tương đối (tỷ lệ phương sai bị mất) khi giữ $k$ chiều ($1 \le k < m$) | $[0, 1]$ |

---

## I. Đặt vấn đề *(Dự kiến ~1.5–2 trang)*

### 1.1. Bài toán
- **Bối cảnh**: Dữ liệu khoa học và kỹ thuật thường có số chiều lớn ($m$ biến tương quan với nhau), gây dư thừa thông tin, khó trực quan hóa và dễ quá khớp (overfitting). Cần tìm không gian con tuyến tính $k$ chiều ($k < m$) đi qua gốc tọa độ sao cho giữ lại tối đa cấu trúc phân tán của dữ liệu.
- **Động lực toán học từ hồi quy trực giao (Ví dụ Word Length 9.2.1 — trình bày gọn)**:
  - Xét dữ liệu $(L_i, W_i)$ với $n=20$ từ trong Bảng `9.1` (Holmes, tr. 398).
  - Hồi quy bình phương tối thiểu thông thường (OLS) chỉ tối thiểu hóa sai số theo phương thẳng đứng nên **bất đối xứng** giữa biến độc lập và biến phụ thuộc ($W$ theo $L$ khác $L$ theo $W$).
  - Để xử lý đối xứng, ta tối thiểu hóa tổng bình phương khoảng cách **vuông góc** tới đường thẳng $\alpha L - W + \beta = 0$, dẫn tới hàm mục tiêu phi tuyến công thức `(9.3)`:
    $$E(\alpha, \beta) = \frac{1}{1+\alpha^2}\sum_{i=1}^n (\alpha L_i + \beta - W_i)^2 \tag{9.3}$$
  - Giải trực tiếp `(9.3)` dẫn tới phương trình bậc ba theo $\alpha$; nhưng sau khi quy tâm và co giãn thành ma trận $P$, bài toán quy về **Khai triển giá trị kỳ dị (SVD)** — nền tảng tự nhiên của **Principal Component Analysis (PCA)**.
- **Hình minh họa dự kiến**: 1 hình ghép so sánh khoảng cách đứng OLS vs khoảng cách vuông góc PCA (`00_ols_vs_pca_distance.png`) và đường khớp trên dữ liệu Word Length (`holmes_fig_9_1.png` / tự vẽ lại sắc nét).

### 1.2. Lịch sử phát triển
- **Karl Pearson (1901)**: Đề xuất bài toán tìm đường thẳng và mặt phẳng *"bám sát nhất"* (*closest fit*) một hệ điểm trong không gian theo nghĩa khoảng cách trực giao.
- **Harold Hotelling (1933)**: Phát triển độc lập dưới góc độ thống kê — tối đa hóa phương sai của tổ hợp tuyến tính các biến và đặt tên **Principal Components** (Thành phần chính).
- **Kỷ nguyên tính toán số hiện đại**: Gắn kết chặt chẽ với khai triển **SVD** (thuật toán Golub–Kahan) và định lý xấp xỉ hạng thấp tối ưu **Eckart–Young–Mirsky**, giúp tính PCA ổn định số học trên máy tính mà không cần lập tường minh ma trận $P^T P$.

### 1.3. Ứng dụng
- Nén và trực quan hóa dữ liệu đa chiều ($m \gg 3$ xuống 2D/3D).
- Lọc nhiễu (loại bỏ các thành phần ứng với $\sigma_j$ nhỏ).
- Phân tích liên hệ và dự đoán đa biến trong kinh tế–xã hội (điển hình: **Crime Data** của U.S. Census Bureau trong Mục 9.2.4).
- Nhận dạng ảnh/tín hiệu (Eigenfaces) và bước tiền xử lý giảm chiều/khử đa cộng tuyến trong Học máy.

---

## II. Thuật toán, phương pháp *(Dự kiến ~3.5–4 trang — Trọng tâm toán học)*

### 2.1. Kiến thức cơ bản
- **Chuẩn vector và ma trận**: Chuẩn Euclid $\|x\|_2 = \sqrt{x^T x}$, chuẩn Frobenius $\|P\|_F = \sqrt{\sum_{i,j} p_{ij}^2} = \sqrt{\operatorname{tr}(P^T P)}$ (nhấn mạnh ngắn gọn $\|P\|_F$ là chuẩn không cảm sinh từ chuẩn vector).
- **Phép chiếu trực giao**: Chiếu điểm $p_i \in \mathbb{R}^m$ lên không gian con sinh bởi hệ trực chuẩn $\{v_1,\dots,v_k\}$ cho $\hat{p}_i = \sum_{j=1}^k (p_i \cdot v_j) v_j$ và tính trực giao $(p_i - \hat{p}_i) \perp \hat{p}_i$.
- **Định lý Phổ (Spectral Theorem)**: Vì $P^T P \in \mathbb{R}^{m\times m}$ đối xứng thực và nửa xác định dương ($v^T P^T P v = \|Pv\|_2^2 \ge 0$), mọi trị riêng $\lambda_1 \ge \dots \ge \lambda_m \ge 0$ đều thực không âm và tồn tại cơ sở trực chuẩn các vector riêng $\{v_1, \dots, v_m\}$ thỏa $P^T P = V \Lambda V^T$.
- **Khai triển giá trị kỳ dị (SVD)**: $P = U \Sigma V^T \implies P^T P = V(\Sigma^T \Sigma) V^T$, từ đó đồng nhất các cột của $V$ là vector riêng của $P^T P$ và $\lambda_j = \sigma_j^2$.

### 2.2. Tiền xử lý dữ liệu: Quy tâm (Centering) & Co giãn (Scaling $S_j$)
- Xây dựng ma trận $P \in \mathbb{R}^{n\times m}$ qua hai bước: $c_{ij} = q_{ij} - \bar{q}_j$ (đưa trọng tâm đám mây về gốc $O$, triệt tiêu hệ số chặn $\beta$) và $p_{ij} = c_{ij} / S_j$ (đưa $P$ về dạng **vô thứ nguyên**).
- **Bảng tổng hợp 5 phương pháp Scaling $S_j$ (Holmes 9.2.3, tr. 409–410)**:
  1. Trung bình chuẩn $L_1$: $S_j = \frac{1}{n}\|c_j\|_1$ (bền hơn với ngoại lai).
  2. Chuẩn $L_2$ (RMS): $S_j = \frac{1}{\sqrt{n}}\|c_j\|_2$.
  3. Chuẩn vô cùng $L_\infty$: $S_j = \|c_j\|_\infty = \max_i |c_{ij}|$ (đưa về $[-1, 1]$, dùng trong Word Length 9.2.1).
  4. **Autoscaling (Z-score)**: $S_j = \frac{1}{\sqrt{n-1}}\|c_j\|_2$ (độ lệch chuẩn mẫu; dùng trong **Crime Data 9.2.4**, khi đó $\frac{1}{n-1}P^T P$ chính là ma trận tương quan).
  5. Range scaling: $S_j = \max_i q_{ij} - \min_i q_{ij}$.
- **Nguyên tắc bắt buộc**: $S_j$ phải có cùng thứ nguyên với $q_j$; nếu bỏ qua bước co giãn khi các biến lệch đơn vị, biến có độ lớn số học lớn sẽ chi phối hoàn toàn $v_1$.

### 2.3. Định lý 9.1 (Principal Component Decomposition) & Các chứng minh đầy đủ
- **Phát biểu Định lý 9.1 (Holmes tr. 405)**: Với $P = U\Sigma V^T$ ($\sigma_1 \ge \dots \ge \sigma_m \ge 0$), không gian con $k$ chiều đi qua gốc tọa độ tối thiểu hóa tổng bình phương khoảng cách vuông góc $E_k$ được sinh bởi $k$ cột đầu tiên $v_1, \dots, v_k$ của $V$.
- **4 chứng minh toán học chi tiết cần trình bày tường minh** *(bù những bước sách Holmes viết tắt)*:
  1. **Chứng minh trường hợp $k=1$ (Pythagoras + Nhân tử Lagrange)**:
     - Với $\|v_1\|_2 = 1$, hình chiếu của $p_i$ là $\hat{p}_i = (p_i \cdot v_1)v_1$. Từ $(p_i - \hat{p}_i) \perp \hat{p}_i$, chứng minh:
       $$d_i^2 = \|p_i - \hat{p}_i\|_2^2 = \|p_i\|_2^2 - (p_i \cdot v_1)^2$$
     - Cộng theo $i=1..n$, biến đổi đại số $\sum_{i=1}^n (p_i \cdot v_1)^2 = \|Pv_1\|_2^2 = v_1^T (P^T P) v_1$ để thu được:
       $$E_1(v_1) = \|P\|_F^2 - v_1^T(P^T P)v_1$$
     - Thiết lập hàm Lagrange $\mathcal{L}(v_1, \lambda_1) = \|P\|_F^2 - v_1^T(P^T P)v_1 + \lambda_1(v_1^T v_1 - 1)$, tính gradient $\nabla_{v_1}\mathcal{L} = 0 \implies (P^T P)v_1 = \lambda_1 v_1$.
     - Chứng minh giá trị nhỏ nhất của $E_1$ đạt tại trị riêng lớn nhất $\lambda_1 = \sigma_1^2$ (với $E_1 = \|P\|_F^2 - \sigma_1^2$).
  2. **Chứng minh mở rộng quy nạp cho $k$ chiều ($1 \le k < m$)**:
     - Xét không gian con trực chuẩn $\{v_1,\dots,v_k\}$ với ràng buộc $v_r^T v_s = \delta_{rs}$.
     - Lập hàm Lagrange tổng quát với các nhân tử $\lambda_r$ (chuẩn hóa) và $\mu_{rs}$ (trực giao). Lấy đạo hàm theo từng $v_r$, nhân trái với $v_s^T$ ($s < r$) cùng giả thiết quy nạp $(P^T P)v_s = \lambda_s v_s$ để **chứng minh $\mu_{rs} = 0$**, suy ra $(P^T P)v_r = \lambda_r v_r$ với mọi $r=1..k$ và $E_k = \|P\|_F^2 - \sum_{j=1}^k \sigma_j^2$.
  3. **Chứng minh tương đương hai góc nhìn tối ưu**:
     - Chứng minh vắn tắt: $\min_{\|v_j\|_2=1,\, v_r\perp v_s} E_k \iff \max_{\|v_j\|_2=1,\, v_r\perp v_s} \sum_{j=1}^k \operatorname{Var}_{\text{chiếu}}(Pv_j)$ (do $\|P\|_F^2$ bất biến).
  4. **Chứng minh đẳng thức bảo toàn năng lượng & công thức sai số `(9.24)`–`(9.25)`**:
     - Chứng minh $\|P\|_F^2 = \operatorname{tr}(P^T P) = \operatorname{tr}(V\Sigma^T \Sigma V^T) = \operatorname{tr}(\Sigma^T\Sigma) = \sum_{j=1}^m \sigma_j^2$.
     - Suy ra công thức sai số bỏ đi:
       $$E_k = \sum_{j=k+1}^m \sigma_j^2 \tag{9.24}$$
     - Và công thức sai số tương đối:
       $$R(k) = \frac{\sigma_{k+1}^2 + \dots + \sigma_m^2}{\sigma_1^2 + \dots + \sigma_m^2} = \frac{E_k}{\|P\|_F^2} \tag{9.25}$$

### 2.4. Thuật toán PCA qua SVD, Diễn giải hình học & Tiêu chuẩn chọn $k$
- **Khối thuật toán (Pseudocode)**: Nhập ma trận thô $Q \in \mathbb{R}^{n\times m}$ và kiểu scaling $\rightarrow$ Tính $\bar{q}_j, S_j, P$ $\rightarrow$ SVD $P = U\Sigma V^T$ $\rightarrow$ Chọn $k$ $\rightarrow$ Tọa độ giảm chiều $Z_k = P V_k = U_k \Sigma_k$ và ma trận tái tạo $\hat{P}_k = Z_k V_k^T$.
- **Ghi chú ổn định số**: Giải thích ngắn vì sao tính SVD trực tiếp trên $P$ tốt hơn giải trị riêng trên $P^T P$ (tránh bình phương số điều kiện $\kappa(P^T P) = \kappa(P)^2$ gây mất chữ số có nghĩa ở $\sigma_j$ nhỏ).
- **Diễn giải hình học (Mục 9.2.5)**: Tịnh tiến tâm đám mây ellipsoid về $O$, rồi phép biến đổi trực giao $V$ xoay các trục tọa độ khớp lần lượt với bán trục dài nhất đến ngắn nhất ($\sigma_1 \ge \sigma_2 \ge \sigma_3$). Hình minh họa `01_svd_ellipse_geometry.png` / `holmes_fig_9_6.png`.
- **3 tiêu chuẩn chọn $k$ (Mục 9.2.6)**:
  1. **Guttman–Kaiser**: Theo Holmes là $\sigma_j > \bar{\sigma} = \frac{1}{m}\sum_{j=1}^m \sigma_j$ *(kèm chú thích tương đương $\lambda_j > 1$ khi chuẩn hóa trên ma trận tương quan)*.
  2. **Cattell's Scree Test**: Điểm khuỷu tay trên đồ thị $\sigma_k$ (hoặc $\sigma_k^2$) theo $k$.
  3. **Ngưỡng sai số tương đối**: Chọn $k$ nhỏ nhất thỏa $R(k) < \text{tol}$ (thường $\text{tol} \in [0.05, 0.25]$, giữ lại $75\%\text{–}95\%$ phương sai).

---

## III. Ứng dụng, thực nghiệm *(Dự kiến ~3.5–4 trang)*

### 3.1. Môi trường thực nghiệm
- **Ngôn ngữ & Thư viện**: Python 3.x (quản lý môi trường bằng `uv`), `numpy` (SVD/đại số tuyến tính), `pandas` (xử lý bảng dữ liệu), `scipy`, `matplotlib` (vẽ đồ thị 300 DPI).
- **Phần cứng & Khả năng tái lập**: Ghi rõ cấu hình CPU/RAM máy chạy thực tế ở Bước 2, cố định random seed chia Train/Test và cung cấp script tái lập toàn bộ bảng/hình.

### 3.2. Dữ liệu thực nghiệm
- **Tập dữ liệu ưu tiên**: **Crime Data gốc của Mark H. Holmes (Mục 9.2.4, Bảng 9.4, tr. 411)** — số liệu tội phạm năm 2009 từ *U.S. Census Bureau* cho **105 thành phố lớn nhất Hoa Kỳ** *(đã loại 3 thành phố thiếu dữ liệu từ danh sách 108 thành phố ban đầu)* với **$m = 8$ biến**:
  - `Population` (dân số), và 7 tỷ lệ tội phạm trên $100{,}000$ dân: `Murder`, `Rape`, `Robbery`, `Assault`, `Burglary`, `Larceny`, `Vehicle Theft`.
  - *(Ghi chú phương án dự phòng: Nếu quá trình tìm nguồn ở Bước 2 không thu được đủ CSV gốc 105 thành phố của Holmes, sẽ sử dụng bộ dữ liệu FBI UCR 2009 / dữ liệu tội phạm công khai tương đương để chạy thực nghiệm Python và đối chiếu song song với các giá trị/hình gốc của Holmes)*.
- **Tiền xử lý & Tách Train / Test chống rò rỉ dữ liệu (Data Leakage)**:
  - Áp dụng **Autoscaling** do chênh lệch thang đo giữa `Population` ($10^5\text{–}10^6$) và `Murder` ($10^0\text{–}10^1$).
  - Tính $\bar{q}_j^{\text{train}}$ và $S_j^{\text{train}}$ **chỉ trên tập Training**, chạy SVD trên $P_{\text{train}}$ để thu $V$; khi đánh giá trên tập Testing, bắt buộc chuẩn hóa theo đúng $\bar{q}_j^{\text{train}}, S_j^{\text{train}}$.

### 3.3. Mô tả kết quả thực nghiệm
1. **Phổ giá trị kỳ dị $\sigma_k$ & Sai số tương đối $R(k)$**:
   - **Bảng 1**: Thống kê mô tả 8 biến ($\bar{q}_j$, $S_j$, min, max) trên tập Train.
   - **Bảng 2**: Giá trị kỳ dị $\sigma_j$, tỷ lệ phương sai từng thành phần $\sigma_j^2 / \|P\|_F^2$, sai số $R(k)$ và phương sai tích lũy $1-R(k)$ với $k=1,\dots,7$.
   - **Hình minh họa (đối chiếu Hình 9.7)**: Scree plot $\sigma_k$ (kèm đường trung bình $\bar{\sigma}$ của Guttman–Kaiser) và đường cong $R(k)$ theo $k \implies$ khẳng định mốc chọn $k = 2$.
2. **Thí nghiệm 1 — Xấp xỉ 1-D (dùng `Murder` dự đoán 7 biến còn lại)**:
   - Thiết lập công thức: Với vector $p = [p_1,\dots,p_8]^T$ ($p_2$: `Murder`), từ $p \approx \alpha v_1 \implies \alpha = p_2 / v_{21}$ và $p_i \approx a_i p_2$ với $a_i = v_{i1}/v_{21}$ ($i \ne 2$).
   - **Hình minh họa (đối chiếu Hình 9.4)** + **Bảng 3**: Sai số dự đoán trên tập Test (RMSE, MAE, $R^2$) cho 7 biến khi chỉ dùng $k=1$.
3. **Thí nghiệm 2 — Xấp xỉ 7-D (dùng 7 biến dự đoán 1 biến còn lại)**:
   - Hoán đổi cột để biến mục tiêu ở vị trí $p_1$, thiết lập hệ $8\times 7$ từ `(9.22)`:
     $$\begin{bmatrix} p_1 \\ \hline p_2 \\ \vdots \\ p_8 \end{bmatrix} = \begin{bmatrix} v_{11} & \cdots & v_{17} \\ \hline v_{21} & \cdots & v_{27} \\ \vdots & \ddots & \vdots \\ v_{81} & \cdots & v_{87} \end{bmatrix} \begin{bmatrix} \alpha_1 \\ \vdots \\ \alpha_7 \end{bmatrix} \tag{9.22}$$
   - Giải hệ $7 \times 7$ phía dưới $\alpha = V_{\text{dưới}}^{-1} p_{\text{dưới}}$ rồi thế lên hàng 1 thu công thức tuyến tính `(9.23)`:
     $$p_1 = a_2 p_2 + a_3 p_3 + \cdots + a_8 p_8, \quad a_j = \sum_{i=1}^7 v_{1i} a_{ij} \tag{9.23}$$
   - **Hình minh họa (đối chiếu Hình 9.5)** + **Bảng 4**: Đối chiếu giá trị dự đoán vs thực tế trên tập Test cho `Vehicle Theft` và `Murder` (so sánh độ bám đường $y=x$ giữa 1-D và 7-D).
4. **Thí nghiệm 3 (Kiểm chứng độ nhạy Scaling)**:
   - **Bảng 5**: So sánh $\sigma_1 / \sum\sigma_j$, thành phần tải trọng của `Population` trên $v_1$, và $R(1)$ giữa 3 phương án: Không Scaling vs Autoscaling vs $L_\infty$.

### 3.4. Phân tích kết quả & Hạn chế của PCA
- **Diễn giải thực nghiệm 1-D**: `Murder` dự đoán tốt `Assault` (và tương đối tốt `Population`) vì cùng tải trọng lớn trên trục tội phạm bạo lực $v_1$; ngược lại phân tán mạnh ở `Robbery`, `Burglary`, `Vehicle Theft` do nhóm tội phạm tài sản chịu chi phối bởi $v_2, v_3$.
- **Diễn giải thực nghiệm 7-D**: Loại bỏ chiều nhiễu nhỏ nhất $v_8$ tạo ra siêu phẳng ràng buộc giúp `Vehicle Theft` đạt độ chính xác cao sát đường $y=x$; nhưng `Murder` vẫn lệch đáng kể trên tập Test, cho thấy `Murder` mang thành phần riêng biệt ở $v_8$ hoặc có liên hệ phi tuyến/ngoại lai với 7 biến còn lại.
- **Tác động của Scaling**: Khi không co giãn, `Population` chiếm gần $100\%$ phương sai ($R(1) \approx 0$), làm PCA mù hoàn toàn với cấu trúc tội phạm.
- **Hạn chế của PCA (Mục 9.2.7) & Hướng mở rộng**:
  1. *Giả định quan hệ tuyến tính* (ví dụ vật lý vận tốc–vị trí–thời gian $v \approx \Delta x/\Delta t$ trong Holmes tr. 417 không thể biểu diễn bằng mặt phẳng tuyến tính).
  2. *Nhạy với ngoại lai (outliers)* do tối thiểu hóa bình phương sai số $L_2$.
  3. *Khó diễn giải trực tiếp* trục mới $v_j$ và *không sử dụng nhãn mục tiêu* (unsupervised).
  4. *Mở rộng*: Kernel PCA, Isomap, Diffusion Maps, Laplacian Eigenmaps cho cấu trúc phi tuyến; Randomized PCA cho ma trận cỡ lớn.

---

## IV. Kết luận *(Dự kiến ~0.5–1 trang)*

- **Tổng kết kết quả lý thuyết**: Đã trình bày hệ thống và chứng minh đầy đủ cơ sở toán học của PCA từ phép chiếu trực giao, bài toán tối ưu có ràng buộc Lagrange, Định lý Phổ, SVD đến công thức sai số tương đối $R(k)$.
- **Tổng kết thực nghiệm**: Triển khai hoàn chỉnh pipeline Train/Test chống rò rỉ dữ liệu trên Crime Data; kiểm chứng bằng thực nghiệm các tiêu chuẩn chọn $k=2$, so sánh định lượng mô hình 1-D và 7-D cũng như vai trò quyết định của Autoscaling.
- **Hạn chế & Hướng phát triển**: Nhận diện rõ ranh giới áp dụng của PCA tuyến tính và đề xuất hướng mở rộng phi tuyến (Kernel PCA / Manifold learning) hoặc Robust PCA (chống ngoại lai) cho các bài toán thực tế phức tạp hơn.

---

## V. Danh Mục Hình Ảnh, Bảng Biểu & Tài Liệu Tham Khảo Dự Kiến

### Mapping hình ảnh dự kiến (tất cả lưu dưới `repo/reports/figures/` ở Bước 3)
| Mã hình | Nội dung | Nguồn sinh | Dùng ở mục |
| :--- | :--- | :--- | :--- |
| `fig1_ols_vs_pca.png` | So sánh khoảng cách đứng (OLS) vs vuông góc (PCA) | Python (`pca_toolkit.py`) | I.1 |
| `fig2_word_length.png` | Dữ liệu Word Length $n=20$ & trục $v_1, v_2$ (đối chiếu Hình 9.1–9.2) | Python / Holmes | I.1 |
| `fig3_svd_ellipsoid.png` | Minh họa SVD & xoay trục ellipsoid 3D $\rightarrow$ 2D (đối chiếu Hình 9.3, 9.6) | Python | II.4 |
| `fig4_crime_scree_rk.png` | Giá trị kỳ dị $\sigma_k$, $\bar{\sigma}$ và sai số $R(k)$ (đối chiếu Hình 9.7) | Python thực nghiệm | III.3 |
| `fig5_crime_1d.png` | Dự đoán 1-D từ `Murder` trên tập Test (đối chiếu Hình 9.4) | Python thực nghiệm | III.3 |
| `fig6_crime_7d.png` | Dự đoán 7-D `Vehicle Theft` & `Murder` trên tập Test (đối chiếu Hình 9.5) | Python thực nghiệm | III.3 |

### Tài liệu tham khảo chính
1. Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Springer (2016), Chapter 9 (Section 9.2, pp. 397–418).
2. Vũ Văn Thiệu, Ban Hà Bằng, Tạ Duy Hoàng, *Giáo trình Tính toán khoa học*, Đại học Bách khoa Hà Nội (SOICT).
3. Pearson, K. (1901), *On lines and planes of closest fit to systems of points in space*, Philosophical Magazine.
4. Hotelling, H. (1933), *Analysis of a complex of statistical variables into principal components*, Journal of Educational Psychology.
