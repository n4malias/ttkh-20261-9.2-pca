# Báo Cáo Bài Tập Lớn — Phân Tích Thành Phần Chính (PCA)

> **Học phần**: Tính toán khoa học (SOICT — Đại học Bách khoa Hà Nội)
> **Giảng viên hướng dẫn**: `[Tên giảng viên]`
> **Nhóm thực hiện**: Nguyễn Minh Đức (`20236024`), Nguyễn Bình Minh (`20235780`), Lê Hải Anh (`20236019`), Hoàng Khánh Trình (`20236056`), Đặng Vũ Khánh Vân (`202517115`), Nguyễn Minh Đức (`202517085`)
> **Tài liệu chuẩn**: Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Chương 9, Mục 9.2 (tr. 397–418).

---

## Bảng Quy Ước Ký Hiệu

| Ký hiệu | Ý nghĩa | Miền giá trị / Kích thước |
| :---: | :--- | :--- |
| $q_{ij}$ | Giá trị thô của mẫu (hàng) thứ $i$ ở biến (cột) thứ $j$ | $i=1,\dots,n;\; j=1,\dots,m$ |
| $\bar{q}_j,\; c_j$ | Trung bình cột $j$ và vector cột quy tâm ($c_{ij} = q_{ij} - \bar{q}_j$) | $\bar{q}_j \in \mathbb{R},\; c_j \in \mathbb{R}^n$ |
| $S_j$ | Hệ số co giãn (scaling factor) cùng thứ nguyên với biến $j$ | $S_j > 0$ |
| $P$ | Ma trận dữ liệu chuẩn hóa ($p_{ij} = c_{ij}/S_j$), vô thứ nguyên | $\mathbb{R}^{n \times m}$ |
| $p_i$ | Vector điểm dữ liệu (hàng thứ $i$ của $P$) trong $\mathbb{R}^m$ | $\mathbb{R}^m$ |
| $P = U\Sigma V^T$ | Khai triển giá trị kỳ dị (SVD), $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$ | $U \in \mathbb{R}^{n\times n},\, V \in \mathbb{R}^{m\times m}$ |
| $v_j,\; \alpha_j$ | Cột thứ $j$ của $V$ (trục chính) và tọa độ chiếu $\alpha_j = p \cdot v_j$ | $\|v_j\|_2 = 1,\; \alpha_j \in \mathbb{R}$ |
| $E_k,\; \|P\|_F$ | Tổng bình phương sai số chiếu với $k$ trục và chuẩn Frobenius của $P$ | $\mathbb{R}_{\ge 0}$ |
| $R(k)$ | Sai số tương đối (tỷ lệ phương sai bị mất) khi giữ $k$ thành phần ($1 \le k < m$) | $[0, 1]$ |

---

## I. Đặt vấn đề

### 1.1. Bài toán

Trong tính toán khoa học và phân tích dữ liệu, các tập quan sát thực nghiệm thường có dạng ma trận $Q \in \mathbb{R}^{n \times m}$ với $n$ mẫu dữ liệu và $m$ biến đặc trưng. Khi $m$ lớn và các biến có tương quan tuyến tính chặt chẽ với nhau, dữ liệu chứa nhiều thông tin dư thừa, gây khó khăn cho việc trực quan hóa, lưu trữ và làm tăng nguy cơ quá khớp (overfitting) khi xây dựng mô hình dự đoán. Bài toán đặt ra là **giảm chiều dữ liệu tuyến tính**: tìm một không gian con $k$ chiều ($1 \le k < m$) đi qua gốc tọa độ sao cho hình chiếu của đám mây điểm lên không gian con đó bảo toàn tối đa cấu trúc phân tán ban đầu.

Động lực tự nhiên nhất của bài toán này xuất phát từ **hồi quy trực giao** trong ví dụ *Word Length* (Holmes, Mục 9.2.1, tr. 398–402). Xét $n = 20$ từ tiếng Anh trong từ điển Merriam-Webster với độ dài từ $L_i$ (số chữ cái) và độ dài định nghĩa $W_i$ (số từ). Khi tìm đường thẳng $W = \alpha L + \beta$:
* Nếu dùng **bình phương tối thiểu thông thường (OLS)**, hàm mục tiêu chỉ đo sai số theo **phương thẳng đứng**. Điều này tạo ra sự bất đối xứng: đường hồi quy $W$ theo $L$ cho hệ số góc $-16.97$, khác hoàn toàn với đường hồi quy $L$ theo $W$ quy đổi ngược (hệ số góc $-44.19$), dù hai biến bình đẳng nhau.
* Để khử tính bất đối xứng, cần tối thiểu hóa tổng bình phương **khoảng cách vuông góc** từ mỗi điểm $(L_i, W_i)$ đến đường thẳng $\alpha L - W + \beta = 0$:
  $$E(\alpha, \beta) = \frac{1}{1+\alpha^2}\sum_{i=1}^n (\alpha L_i + \beta - W_i)^2 \tag{9.3}$$

Giải trực tiếp `(9.3)` dẫn tới phương trình bậc ba phi tuyến theo $\alpha$. Tuy nhiên, sau khi quy tâm và co giãn chuẩn $L_\infty$ thành ma trận $P \in \mathbb{R}^{20 \times 2}$, bài toán quy gọn về khai triển giá trị kỳ dị (SVD) của $P$, cho giá trị kỳ dị $\sigma_1 = 2.9579$, $\sigma_2 = 1.4181$ và hướng trục chính $v_1 = [0.7694,\; -0.6388]^T$ ứng với hệ số góc chuẩn hóa $\alpha = v_{21}/v_{11} = -0.8302$ (tương ứng $-25.52$ trong hệ tọa độ gốc).

![So sánh sai số đứng của OLS và sai số vuông góc của PCA trên dữ liệu Word Length](figures/fig1_ols_vs_pca.png)

### 1.2. Lịch sử phát triển

Phương pháp Phân tích Thành phần Chính (**Principal Component Analysis — PCA**) được hình thành qua hai dấu mốc nền tảng trong toán học và thống kê ứng dụng:
1. **Karl Pearson (1901)**: Trong bài báo *"On lines and planes of closest fit to systems of points in space"*, Pearson đề xuất bài toán hình học tìm đường thẳng và mặt phẳng đi qua trọng tâm đám mây điểm sao cho **tổng bình phương khoảng cách vuông góc** từ các điểm tới mặt phẳng là nhỏ nhất.
2. **Harold Hotelling (1933)**: Trong công trình *"Analysis of a complex of statistical variables into principal components"*, Hotelling tiếp cận độc lập từ góc độ thống kê bằng cách tìm các tổ hợp tuyến tính trực giao có **phương sai cực đại** và đặt tên gọi chính thức là *Principal Components* (Thành phần chính).

Cả hai cách tiếp cận (tối thiểu hóa sai số chiếu trực giao của Pearson và tối đa hóa phương sai hình chiếu của Hotelling) thực chất hoàn toàn tương đương nhau và đều dẫn về bài toán trị riêng của ma trận $P^T P$ hoặc khai triển SVD của $P$.

### 1.3. Ứng dụng thực tế

PCA là một trong những công cụ nền tảng nhất trong khoa học dữ liệu với nhiều ứng dụng đã được kiểm chứng rộng rãi:
1. **Nhận dạng khuôn mặt (*Eigenfaces* — Turk & Pentland, 1991)**: Biểu diễn ảnh khuôn mặt kích thước lớn thành tổ hợp tuyến tính của vài chục vector riêng trực giao ("khuôn mặt riêng"), giúp giảm mạnh chi phí lưu trữ và so khớp trong không gian đặc trưng.
2. **Phân tích cấu trúc di truyền quần thể (Novembre et al., *Nature*, 2008)**: Khi áp dụng PCA lên hàng trăm nghìn biến thể đơn nucleotide (SNP) của hơn $1{,}300$ người châu Âu, hai thành phần chính đầu tiên $(v_1, v_2)$ tái hiện lại gần như chính xác bản đồ địa lý châu Âu theo hai trục Bắc–Nam và Đông–Tây.
3. **Phân tích kinh tế – xã hội và tỷ lệ tội phạm (Holmes, Mục 9.2.4)**: Dùng dữ liệu *U.S. Census Bureau* (2009) của 105 thành phố lớn nhất Hoa Kỳ với 8 biến (dân số và 7 loại tội phạm) để rút trích cấu trúc ẩn, dự đoán biến thiếu và kiểm tra mức độ phụ thuộc tuyến tính giữa các loại tội phạm.

---

## II. Thuật toán, phương pháp

### 2.1. Kiến thức nền tảng và cầu nối SVD $\leftrightarrow$ PCA

Cho ma trận dữ liệu đã chuẩn hóa $P \in \mathbb{R}^{n \times m}$ có các hàng là điểm dữ liệu $p_1, \dots, p_n \in \mathbb{R}^m$. Ta cần các công cụ đại số tuyến tính sau:

1. **Chuẩn vector và chuẩn Frobenius**: Với vector $x \in \mathbb{R}^m$, chuẩn Euclid là $\|x\|_2 = \sqrt{x^T x}$. Với ma trận $P \in \mathbb{R}^{n \times m}$, chuẩn Frobenius được định nghĩa là:
   $$\|P\|_F = \sqrt{\sum_{i=1}^n \sum_{j=1}^m p_{ij}^2} = \sqrt{\sum_{i=1}^n \|p_i\|_2^2} = \sqrt{\operatorname{tr}(P^T P)} \tag{1}$$
2. **Phép chiếu trực giao**: Chiếu điểm $p_i \in \mathbb{R}^m$ lên đường thẳng đi qua gốc tọa độ theo vector đơn vị $v_1$ ($\|v_1\|_2 = 1$) cho tọa độ chiếu $\alpha_i = p_i \cdot v_1$ và điểm hình chiếu $\hat{p}_i = (p_i \cdot v_1)v_1$.
3. **Định lý Phổ (Spectral Theorem)**: Ma trận $P^T P \in \mathbb{R}^{m \times m}$ luôn đối xứng thực ($(P^T P)^T = P^T P$) và nửa xác định dương vì với mọi $v \in \mathbb{R}^m$:
   $$v^T (P^T P) v = (Pv)^T(Pv) = \|Pv\|_2^2 \ge 0 \tag{2}$$
   Do đó, $P^T P$ có đủ $m$ trị riêng thực không âm $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_m \ge 0$ và tồn tại ma trận trực giao $V = [v_1, v_2, \dots, v_m] \in \mathbb{R}^{m \times m}$ ($V^T V = V V^T = I_m$) sao cho:
   $$P^T P = V \Lambda V^T, \quad \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_m) \tag{3}$$
4. **Cầu nối đại số SVD $\leftrightarrow$ PCA**: Theo định lý Khai triển Giá trị Kỳ dị (SVD), mọi ma trận $P \in \mathbb{R}^{n \times m}$ đều viết được dưới dạng:
   $$P = U \Sigma V^T \tag{4}$$
   trong đó $U \in \mathbb{R}^{n \times n}$ và $V \in \mathbb{R}^{m \times m}$ là các ma trận trực giao, còn $\Sigma \in \mathbb{R}^{n \times m}$ chỉ có các phần tử trên đường chéo chính là các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ ($r \le \min(n, m)$, các $\sigma_j = 0$ nếu $j > r$). Thay `(4)` vào $P^T P$:
   $$P^T P = (V \Sigma^T U^T)(U \Sigma V^T) = V (\Sigma^T \Sigma) V^T \tag{5}$$
   Vì $U^T U = I_n$ và $\Sigma^T \Sigma = \operatorname{diag}(\sigma_1^2, \sigma_2^2, \dots, \sigma_m^2) \in \mathbb{R}^{m \times m}$, so sánh `(5)` với `(3)` suy ra trực tiếp:
   * Các cột $v_1, \dots, v_m$ của ma trận $V$ trong SVD **chính là các vector riêng trực chuẩn** của $P^T P$.
   * Trị riêng của $P^T P$ và giá trị kỳ dị của $P$ liên hệ chặt chẽ qua $\lambda_j = \sigma_j^2$ (với $j = 1, \dots, m$).

### 2.2. Tiền xử lý dữ liệu: Quy tâm và Co giãn (Scaling)

Trước khi áp dụng PCA lên ma trận dữ liệu thô $Q = (q_{ij}) \in \mathbb{R}^{n \times m}$, dữ liệu bắt buộc phải đi qua hai bước chuẩn hóa:

1. **Quy tâm (Centering)**: Tính trung bình cột $\bar{q}_j = \frac{1}{n}\sum_{i=1}^n q_{ij}$ và đặt $c_{ij} = q_{ij} - \bar{q}_j$. Phép biến đổi này dời trọng tâm đám mây điểm về gốc tọa độ $O(0, \dots, 0)$, nhờ đó siêu phẳng khớp tối ưu đi qua $O$ và triệt tiêu hệ số chặn.
2. **Co giãn (Scaling)**: Chia mỗi cột quy tâm $c_j \in \mathbb{R}^n$ cho một hệ số $S_j > 0$ **có cùng thứ nguyên với $q_j$**:
   $$p_{ij} = \frac{c_{ij}}{S_j} = \frac{q_{ij} - \bar{q}_j}{S_j} \tag{6}$$
   Nhờ đó ma trận $P$ trở thành **vô thứ nguyên**, tránh tình trạng một biến có đơn vị số học lớn (như dân số hàng triệu) lấn át hoàn toàn phương sai của các biến nhỏ hơn (như tỷ lệ giết người hàng đơn vị). Bảng dưới tổng hợp 5 công thức chọn $S_j$ theo Holmes (Mục 9.2.3, tr. 409–410):

| Phương pháp Scaling | Công thức $S_j$ | Đặc điểm và Phạm vi áp dụng |
| :--- | :--- | :--- |
| Chuẩn $L_1$ trung bình | $S_j = \frac{1}{n}\|c_j\|_1$ | Ít nhạy với điểm ngoại lai (outliers) hơn chuẩn $L_2$ |
| Chuẩn $L_2$ (RMS) | $S_j = \frac{1}{\sqrt{n}}\|c_j\|_2$ | Chuẩn hóa theo cỡ mẫu $n$ (Holmes dùng trong code Crime Data) |
| Autoscaling (Z-score) | $S_j = \frac{1}{\sqrt{n-1}}\|c_j\|_2$ | Chia cho độ lệch chuẩn mẫu; $\frac{1}{n-1}P^T P$ là ma trận tương quan |
| Chuẩn vô cùng ($L_\infty$) | $S_j = \|c_j\|_\infty = \max_i |c_{ij}|$ | Đưa toàn bộ dữ liệu vào $[-1, 1]$ (dùng trong Word Length 9.2.1) |
| Range scaling | $S_j = \max_i q_{ij} - \min_i q_{ij}$ | Co giãn theo biên độ lớn nhất – nhỏ nhất của biến thô |

### 2.3. Định lý 9.1 (PCD) và Chứng minh tối ưu

> **Định lý 9.1 (Principal Component Decomposition — Holmes, tr. 405).**
> Cho $P \in \mathbb{R}^{n \times m}$ có khai triển SVD là $P = U\Sigma V^T$ với các cột trực chuẩn của $V$ là $v_1, v_2, \dots, v_m$ ứng với $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$. Khi đó, với mọi $1 \le k < m$, không gian con $k$ chiều đi qua gốc tọa độ tối thiểu hóa tổng bình phương khoảng cách vuông góc $E_k$ tới các điểm $p_1, \dots, p_n$ được sinh bởi $k$ cột đầu tiên $v_1, v_2, \dots, v_k$ của ma trận $V$.

**Chứng minh đầy đủ:**

*Bước 1 — Trường hợp $k = 1$ (Bài toán tối ưu một trục đơn vị $v_1$).*
Với một vector đơn vị $v_1 \in \mathbb{R}^m$ ($\|v_1\|_2^2 = v_1^T v_1 = 1$), hình chiếu vuông góc của điểm $p_i$ lên đường thẳng sinh bởi $v_1$ là $\hat{p}_i = (p_i \cdot v_1)v_1$. Vì $(p_i - \hat{p}_i) \perp \hat{p}_i$, áp dụng định lý Pythagoras trong $\mathbb{R}^m$ ta có bình phương khoảng cách vuông góc từ $p_i$ tới đường thẳng là:
$$d_i^2 = \|p_i - \hat{p}_i\|_2^2 = \|p_i\|_2^2 - \|\hat{p}_i\|_2^2 = p_i \cdot p_i - (p_i \cdot v_1)^2 \tag{7}$$
Cộng theo toàn bộ $n$ điểm và lưu ý vector cột $P v_1$ có phần tử thứ $i$ đúng bằng $p_i \cdot v_1$, nên $\sum_{i=1}^n (p_i \cdot v_1)^2 = \|P v_1\|_2^2 = v_1^T (P^T P) v_1$. Tổng bình phương sai số trở thành:
$$E_1(v_1) = \sum_{i=1}^n d_i^2 = \sum_{i=1}^n \|p_i\|_2^2 - v_1^T (P^T P) v_1 = \|P\|_F^2 - v_1^T (P^T P) v_1 \tag{8}$$
Để tìm cực tiểu của $E_1(v_1)$ dưới ràng buộc $v_1^T v_1 - 1 = 0$, ta lập hàm Lagrange:
$$\mathcal{L}(v_1, \lambda_1) = \|P\|_F^2 - v_1^T (P^T P) v_1 + \lambda_1 (v_1^T v_1 - 1) \tag{9}$$
Lấy gradient theo $v_1$ và cho bằng không (sử dụng tính đối xứng của $P^T P$):
$$\nabla_{v_1}\mathcal{L} = -2(P^T P)v_1 + 2\lambda_1 v_1 = 0 \iff (P^T P)v_1 = \lambda_1 v_1 \tag{10}$$
Nhân trái `(10)` với $v_1^T$ và dùng $v_1^T v_1 = 1$, ta được $v_1^T (P^T P) v_1 = \lambda_1$. Thay vào `(8)` cho $E_1(v_1) = \|P\|_F^2 - \lambda_1$. Do đó $E_1$ đạt giá trị nhỏ nhất khi và chỉ khi chọn trị riêng lớn nhất $\lambda_1 = \sigma_1^2$, tức $v_1$ là cột đầu tiên của $V$.

*Bước 2 — Quy nạp cho $k$ chiều ($2 \le k < m$).*
Giả sử không gian con $k$ chiều được sinh bởi cơ sở trực chuẩn $\{w_1, \dots, w_k\}$ thỏa mãn ràng buộc $w_r^T w_r = 1$ và $w_r^T w_s = 0$ ($\forall r \ne s$). Hình chiếu của $p_i$ lên không gian con này là $\hat{p}_i = \sum_{r=1}^k (p_i \cdot w_r)w_r$, và do tính trực chuẩn của $\{w_r\}$ nên $\|\hat{p}_i\|_2^2 = \sum_{r=1}^k (p_i \cdot w_r)^2$. Theo Pythagoras:
$$E_k(w_1,\dots,w_k) = \|P\|_F^2 - \sum_{r=1}^k w_r^T (P^T P) w_r \tag{11}$$
Từ `(11)` thấy ngay **tính tương đương hai góc nhìn**: tối thiểu hóa tổng bình phương khoảng cách vuông góc $E_k$ hoàn toàn tương đương với tối đa hóa tổng năng lượng/phương sai chiếu $\sum_{r=1}^k \|P w_r\|_2^2$, vì $\|P\|_F^2$ là hằng số.

Theo quy nạp, giả sử $k-1$ trục tối ưu đầu tiên đã chọn là $w_1 = v_1, \dots, w_{k-1} = v_{k-1}$ thỏa $(P^T P)v_s = \lambda_s v_s$ với $s = 1, \dots, k-1$. Để tìm trục $w_k$ tiếp theo, lập hàm Lagrange với ràng buộc chuẩn hóa $w_k^T w_k = 1$ và các ràng buộc trực giao $v_s^T w_k = 0$ ($s = 1, \dots, k-1$):
$$\mathcal{L}_k(w_k, \lambda_k, \mu) = \|P\|_F^2 - \sum_{s=1}^{k-1} \lambda_s - w_k^T(P^T P)w_k + \lambda_k(w_k^T w_k - 1) + \sum_{s=1}^{k-1} \mu_s (v_s^T w_k) \tag{12}$$
Lấy gradient theo $w_k$ và cho bằng không:
$$-2(P^T P)w_k + 2\lambda_k w_k + \sum_{s=1}^{k-1} \mu_s v_s = 0 \tag{13}$$
Nhân trái `(13)` với $v_r^T$ ($1 \le r \le k-1$): vì $v_r^T v_s = \delta_{rs}$, $v_r^T w_k = 0$, và $v_r^T (P^T P) w_k = ((P^T P)v_r)^T w_k = \lambda_r (v_r^T w_k) = 0$, ta thu được ngay $\mu_r = 0$ với mọi $r = 1, \dots, k-1$. Do vậy `(13)` rút gọn thành $(P^T P)w_k = \lambda_k w_k$ và sai số là:
$$E_k = \|P\|_F^2 - (\lambda_1 + \lambda_2 + \dots + \lambda_k) \tag{14}$$
Để $E_k$ nhỏ nhất, phải chọn $\lambda_k$ là trị riêng lớn thứ $k$ của $P^T P$ ($\lambda_k = \sigma_k^2$), tương ứng với $w_k = v_k$. $\square$

### 2.4. Diễn giải hình học và Sai số xấp xỉ $R(k)$

Về mặt hình học trong không gian $\mathbb{R}^3$ (Holmes, Mục 9.2.5), một đám mây điểm thường tạo thành một khối bầu dục (ellipsoid). Quy trình PCA thực hiện đúng hai phép biến hình cứng: (1) **tịnh tiến** đưa trọng tâm đám mây về gốc tọa độ $O$, và (2) **xoay hệ trục** bằng ma trận trực giao $V$ sao cho trục $v_1$ hướng dọc theo chiều trải dài nhất của ellipsoid, $v_2$ vuông góc theo chiều dài thứ hai, và $v_3$ hướng theo độ dày mỏng nhất. Khi độ dày theo $v_3$ rất nhỏ ($\sigma_3 \ll \sigma_1, \sigma_2$), phép chiếu xuống mặt phẳng $(v_1, v_2)$ làm phẳng khối 3D về 2D mà vẫn bảo toàn gần trọn cấu trúc điểm.

![Minh họa hình học xoay trục khối ellipsoid 3D và hình chiếu xuống mặt phẳng (v1, v2)](figures/fig2_svd_ellipsoid.png)

Để định lượng lượng thông tin bị mất khi chỉ giữ lại $k$ trục đầu tiên, xét đẳng thức bảo toàn năng lượng từ tính bất biến vết ma trận dưới phép biến đổi trực giao:
$$\|P\|_F^2 = \operatorname{tr}(P^T P) = \operatorname{tr}(V \Sigma^T \Sigma V^T) = \operatorname{tr}(\Sigma^T \Sigma V^T V) = \operatorname{tr}(\Sigma^T \Sigma) = \sum_{j=1}^m \sigma_j^2 \tag{15}$$
Thay `(15)` và $\lambda_j = \sigma_j^2$ vào `(14)`, tổng bình phương sai số còn lại khi bỏ qua $m-k$ trục cuối là công thức `(9.24)` trong sách Holmes:
$$E_k = \sum_{j=1}^m \sigma_j^2 - \sum_{j=1}^k \sigma_j^2 = \sum_{j=k+1}^m \sigma_j^2 \tag{9.24}$$
Từ đó thu được **sai số tương đối $R(k)$** (tỷ lệ phương sai bị mất, công thức `(9.25)` của Holmes, tr. 416):
$$R(k) = \frac{E_k}{\|P\|_F^2} = \frac{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \cdots + \sigma_m^2}{\sigma_1^2 + \sigma_2^2 + \cdots + \sigma_m^2}, \quad (1 \le k < m) \tag{9.25}$$
Tỷ lệ thông tin (phương sai) giữ lại tương ứng bằng $1 - R(k)$.

### 2.5. Thuật toán PCA qua SVD và Tiêu chuẩn chọn $k$

Quy trình tính toán PCA cho một ma trận dữ liệu $Q \in \mathbb{R}^{n \times m}$ được thực hiện theo 5 bước sau:
1. **Quy tâm**: Tính vector trung bình $\bar{q}_j = \frac{1}{n}\sum_{i=1}^n q_{ij}$ và ma trận quy tâm $C = (c_{ij})$ với $c_{ij} = q_{ij} - \bar{q}_j$.
2. **Co giãn**: Chọn công thức $S_j > 0$ phù hợp (ví dụ RMS/Autoscaling) và tính $P = (p_{ij})$ với $p_{ij} = c_{ij}/S_j$.
3. **Khai triển SVD**: Tính trực tiếp $P = U \Sigma V^T$ bằng thuật toán SVD số học để thu $\sigma_1 \ge \dots \ge \sigma_m$ và $V = [v_1, \dots, v_m]$.
4. **Chọn số chiều $k$**: Dựa vào một trong ba tiêu chuẩn bên dưới.
5. **Chiếu và Tái tạo**: Lấy $V_k = [v_1, \dots, v_k] \in \mathbb{R}^{m \times k}$; tọa độ giảm chiều là $Z_k = P V_k \in \mathbb{R}^{n \times k}$ và xấp xỉ tái tạo trong không gian chuẩn hóa là $\hat{P}_k = Z_k V_k^T$.

**Lưu ý ổn định số học**: Trong cài đặt thực tế, luôn chạy SVD trực tiếp trên $P$ thay vì tính tường minh ma trận $P^T P$ rồi giải bài toán trị riêng. Lý do là số điều kiện của tích bị bình phương lên ($\kappa(P^T P) = \kappa(P)^2$), khiến phép tính dấu phẩy động dễ làm mất chữ số có nghĩa ở các giá trị kỳ dị nhỏ $\sigma_m$.

Để xác định ngưỡng cắt $k$ ở Bước 4, sách Holmes (Mục 9.2.6, tr. 416–417) đề xuất 3 tiêu chuẩn:
* **Tiêu chuẩn Guttman–Kaiser**: Tính giá trị kỳ dị trung bình $\bar{\sigma} = \frac{1}{m}\sum_{j=1}^m \sigma_j$ và chỉ giữ lại các thành phần thỏa $\sigma_j > \bar{\sigma}$ (những trục mang thông tin trên mức trung bình). *(Lưu ý: trong thống kê chuẩn hóa trên ma trận tương quan $\frac{1}{n-1}P^T P$, tiêu chuẩn này thường được viết tương đương dưới dạng trị riêng $\lambda_j > 1$).*
* **Kiểm tra khuỷu tay (Cattell's Scree Test)**: Vẽ đồ thị $\sigma_k$ giảm dần theo $k$ và chọn điểm gãy nơi đường cong chuyển từ dốc đứng sang đi ngang thoải.
* **Ngưỡng sai số tương đối $R(k) < \text{tol}$**: Chọn $k$ nhỏ nhất sao cho phần mất mát nhỏ hơn ngưỡng cho trước (thường $\text{tol} \in [0.05, 0.25]$, tức giữ lại $75\%\text{–}95\%$ tổng phương sai).

---

## III. Ứng dụng, thực nghiệm

### 3.1. Môi trường thực nghiệm

Toàn bộ thí nghiệm được cài đặt tự viết hoàn toàn bằng **Python 3.13** thông qua các thư viện chuẩn tính toán khoa học: `numpy` (tính toán ma trận và khai triển SVD), `matplotlib` (xuất đồ thị 300 DPI). Mã nguồn được tách thành 4 module độc lập dưới thư mục `experiments/`:
* `pca_core.py`: cài đặt các hàm chuẩn hóa (`compute_scaling_factors`, `normalize_data`), SVD (`fit_pca_svd`), dự đoán 1-D (`predict_1d`), dự đoán 7-D (`predict_7d`) và đánh giá sai số (`regression_metrics`).
* `run_experiments.py`: thực thi toàn bộ kịch bản thực nghiệm trên dữ liệu gốc và xuất kết quả định lượng ra `outputs/results.json`.
* `plot_figures.py` và `plot_crime_figures.py`: vẽ 6 biểu đồ phục vụ báo cáo và thuyết trình.

### 3.2. Dữ liệu thực nghiệm

Dữ liệu thực nghiệm là tập **Crime Data gốc** (`crime_data_2009.txt`) trích xuất từ kho tài liệu đi kèm giáo trình Mark H. Holmes (*U.S. Census Bureau*, số liệu tội phạm năm 2009 cho các thành phố lớn nhất Hoa Kỳ). Sau khi loại bỏ 3 thành phố bị khuyết dữ liệu (Chicago, Tucson, Toledo) từ danh sách 108 thành phố ban đầu, tập dữ liệu gồm **$n = 105$ thành phố** và **$m = 8$ biến**: `Population` (dân số) cùng 7 tỷ lệ tội phạm trên $100{,}000$ dân (`Murder`, `Rape`, `Robbery`, `Assault`, `Burglary`, `Larceny`, `Vehicle Theft`).

**Quy trình Train / Test chống rò rỉ dữ liệu (Data Leakage)**: Tuân thủ đúng thiết lập trong mã nguồn mẫu của Holmes, các hàng được tách xen kẽ (hàng lẻ vào tập Training $n_{\text{train}} = 52$, hàng chẵn vào tập Testing $n_{\text{test}} = 52$). Các biến được co giãn theo chuẩn RMS của Holmes $S_j = \frac{1}{\sqrt{n_{\text{train}}}}\|c_j\|_2$. Toàn bộ tham số chuẩn hóa ($\bar{q}_j^{\text{train}}$, $S_j^{\text{train}}$) và ma trận trục chính $V$ chỉ được học trên tập Training, sau đó giữ nguyên $\bar{q}_j^{\text{train}}, S_j^{\text{train}}$ để chuẩn hóa tập Testing trước khi đánh giá.

### 3.3. Mô tả kết quả thực nghiệm

#### a) Thống kê mô tả và Phổ giá trị kỳ dị trên tập Training

Bảng dưới tóm tắt phân bố thô của 8 biến trên tập Training ($n_{\text{train}} = 52$), cho thấy sự chênh lệch hàng nghìn lần về thang đo giữa `Population` và các biến tỷ lệ tội phạm:

| Biến đặc trưng | Trung bình $\bar{q}_j$ | Hệ số co giãn $S_j$ (RMS) | Giá trị nhỏ nhất | Giá trị lớn nhất |
| :--- | :---: | :---: | :---: | :---: |
| `Population` | $640{,}405.67$ | $1{,}154{,}732.78$ | $202{,}714$ | $8{,}400{,}907$ |
| `Murder` | $5{,}268.12$ | $7{,}517.66$ | $153$ | $46{,}357$ |
| `Rape` | $70.58$ | $97.11$ | $2$ | $471$ |
| `Robbery` | $221.56$ | $205.70$ | $19$ | $896$ |
| `Assault` | $2{,}122.37$ | $3{,}163.11$ | $55$ | $18{,}597$ |
| `Burglary` | $25{,}812.33$ | $27{,}371.50$ | $2{,}996$ | $142{,}000$ |
| `Larceny` | $5{,}875.96$ | $5{,}891.17$ | $481$ | $29{,}279$ |
| `Vehicle Theft` | $17{,}015.08$ | $19{,}688.83$ | $2{,}365$ | $112{,}526$ |

Chạy SVD trên $P_{\text{train}} \in \mathbb{R}^{52 \times 8}$ thu được phổ giá trị kỳ dị $\sigma_k$, tỷ lệ phương sai và sai số tương đối $R(k)$ như sau (trung bình Guttman–Kaiser $\bar{\sigma} = 4.4231$):

| Thành phần $k$ | Giá trị kỳ dị $\sigma_k$ | Phương sai đóng góp ($\sigma_k^2 / \|P\|_F^2$) | Phương sai tích lũy $1 - R(k)$ | Sai số tương đối $R(k)$ |
| :---: | :---: | :---: | :---: | :---: |
| **1** | **18.8063** | $85.02\%$ | $85.02\%$ | $14.98\%$ |
| **2** | **5.4178** | $7.06\%$ | $92.07\%$ | **$7.93\%$** |
| **3** | $4.2784$ | $4.40\%$ | $96.47\%$ | $3.53\%$ |
| **4** | $3.1603$ | $2.40\%$ | $98.88\%$ | $1.12\%$ |
| **5** | $1.6044$ | $0.62\%$ | $99.49\%$ | $0.51\%$ |
| **6** | $1.2829$ | $0.40\%$ | $99.89\%$ | $0.11\%$ |
| **7** | $0.6506$ | $0.10\%$ | $99.99\%$ | $0.01\%$ |
| **8** | $0.1837$ | $0.01\%$ | $100.00\%$ | $0.00\%$ |

![Phổ giá trị kỳ dị và đường cong sai số tương đối R(k) trên Crime Data](figures/fig3_crime_scree_rk.png)

Cả tiêu chuẩn Guttman–Kaiser ($\sigma_1, \sigma_2 > \bar{\sigma} = 4.4231$, trong khi $\sigma_3 = 4.2784 < \bar{\sigma}$), điểm khuỷu tay trên Scree plot lẫn ngưỡng $R(k) < 10\%$ đều hội tụ tại **$k = 2$** (bảo toàn $92.07\%$ phương sai gốc).

#### b) Thí nghiệm 1 — Xấp xỉ 1-D (Dùng `Murder` dự đoán 7 biến còn lại)

Xét một thành phố bất kỳ trên tập Test có vector chuẩn hóa $p = [p_1, p_2, \dots, p_8]^T$ (với $p_2$ là `Murder`). Theo xấp xỉ $k=1$ của Định lý 9.1, $p \approx \alpha v_1$. Biết $p_2$, suy ra tọa độ $\alpha = p_2 / v_{21}$ và dự đoán 7 biến còn lại theo:
$$p_i \approx a_i p_2, \quad a_i = \frac{v_{i1}}{v_{21}} \quad (i \ne 2) \tag{16}$$

| Biến mục tiêu | Hệ số góc $a_i$ | MSPE (Test) | MAD (Test) | Hệ số $R^2$ (Test) |
| :--- | :---: | :---: | :---: | :---: |
| `Assault` | $0.995$ | $0.0213$ | $0.0900$ | **$0.950$** |
| `Rape` | $0.910$ | $0.0343$ | $0.1493$ | $0.916$ |
| `Burglary` | $0.998$ | $0.0693$ | $0.1703$ | $0.826$ |
| `Vehicle Theft` | $0.980$ | $0.0735$ | $0.1875$ | $0.772$ |
| `Robbery` | $0.902$ | $0.2465$ | $0.3765$ | $0.769$ |
| `Population` | $0.908$ | $0.0671$ | $0.2018$ | $0.757$ |
| `Larceny` | $0.893$ | $0.1405$ | $0.2494$ | $0.743$ |

![Thí nghiệm 1-D: Dùng Murder dự đoán 4 biến đại diện trên tập Test](figures/fig4_crime_1d.png)

#### c) Thí nghiệm 2 — Xấp xỉ 7-D (Dùng 7 biến dự đoán 1 biến còn lại)

Giữ $k = 7$ thành phần chính đầu tiên (loại bỏ chiều nhiễu nhỏ nhất $v_8$) và hoán đổi biến cần dự đoán lên vị trí $p_1$, theo Holmes (Mục 9.2.4, tr. 413):
$$\begin{bmatrix} p_1 \\ \hline p_2 \\ \vdots \\ p_8 \end{bmatrix} = \begin{bmatrix} v_{11} & v_{12} & \cdots & v_{17} \\ \hline v_{21} & v_{22} & \cdots & v_{27} \\ \vdots & \vdots & \ddots & \vdots \\ v_{81} & v_{82} & \cdots & v_{87} \end{bmatrix} \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_7 \end{bmatrix} \tag{9.22}$$
Giải hệ vuông $7 \times 7$ từ 7 hàng dưới cho $\alpha = V_{\text{dưới}}^{-1} p_{\text{dưới}}$ rồi thế lên hàng 1 thu công thức dự đoán tuyến tính `(9.23)`:
$$p_1 = a_2 p_2 + a_3 p_3 + \cdots + a_8 p_8, \quad a_j = \sum_{i=1}^7 v_{1i} a_{ij} \tag{9.23}$$

| Biến mục tiêu (7-D) | MSPE (Test) | RMSE (Test) | MAD (Test) | Hệ số $R^2$ (Test) | So với 1-D |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Vehicle Theft` | **$0.0110$** | **$0.1047$** | **$0.0634$** | **$0.973$** | Cải thiện mạnh ($R^2: 0.772 \to 0.973$) |
| `Murder` | $144.0781$ | $12.0033$ | $7.2685$ | $0.233$ | Sai lệch rất lớn |

![Thí nghiệm 7-D: Dự đoán Vehicle Theft và Murder trên tập Test đối chiếu đường y=x](figures/fig5_crime_7d.png)

#### d) Thí nghiệm 3 — Độ nhạy của phép Co giãn (Scaling)

So sánh kết quả chạy SVD trên tập Training dưới 3 chế độ co giãn khác nhau:

| Phương pháp Scaling | $\sigma_1$ | Phương sai giữ bởi PC1 ($1 - R(1)$) | Sai số $R(2)$ | Trọng số $|v_{11}|$ của `Population` trên $v_1$ |
| :--- | :---: | :---: | :---: | :---: |
| **Không Scaling** | $8{,}329{,}604.49$ | **$99.972\%$** | $0.0013\%$ | **$0.9997$** |
| **RMS ($L_2/\sqrt{n}$)** | $18.8063$ | $85.019\%$ | $7.925\%$ | $0.3382$ |
| **Chuẩn $L_\infty$** | $4.2206$ | $84.445\%$ | $8.467\%$ | $0.2116$ |

![So sánh phân bố phương sai qua các thành phần chính theo 3 kiểu Scaling](figures/fig6_scaling_comparison.png)

### 3.4. Phân tích kết quả và Hạn chế của PCA

1. **Giải thích kết quả 1-D**: Trong thí nghiệm 1-D, `Murder` dự đoán rất chính xác `Assault` ($R^2 = 0.950$) và tốt cho `Rape` ($R^2 = 0.916$), nhưng phân tán rộng ở `Robbery` ($R^2 = 0.769$) và `Larceny` ($R^2 = 0.743$). Nguyên nhân là trục chính thứ nhất $v_1$ đại diện cho nhóm tội phạm bạo lực/mức độ quy mô chung, còn tội phạm tài sản chịu chi phối mạnh bởi trục thứ hai $v_2$ (nơi `Larceny` có tải trọng $0.572$ và `Robbery` có tải trọng $0.419$).
2. **Giải thích hiện tượng nghịch lý ở 7-D**:
   * Tại sao cắt bỏ $v_8$ mới dự đoán được $p_1$? Nếu giữ đủ 8 trục, ma trận $V \in \mathbb{R}^{8 \times 8}$ khả nghịch nên mọi vector đều biểu diễn tự do mà không tạo ràng buộc giữa các biến; chỉ khi bỏ $v_8$ (ép dữ liệu lên siêu phẳng 7-D), ta mới suy ra được `(9.23)`.
   * Với `Vehicle Theft`, thành phần bị bỏ đi ở $v_8$ rất nhỏ nên dự đoán bám sát đường $y = x$ ($R^2 = 0.973$). Ngược lại, `Murder` lại nổ sai số ($R^2 = 0.233$) do hệ số $a_j$ trong `(9.23)` khuếch đại lên cỡ hàng trăm ($a_6 \approx 156.5$, $a_8 \approx -114.7$) khi giải $V_{\text{dưới}}^{-1}$: thành phần đặc thù của `Murder` chứa thông tin không nằm trong siêu phẳng 7 chiều hoặc bị ảnh hưởng bởi các yếu tố kinh tế – xã hội phi tuyến.
3. **Vai trò sống còn của Scaling**: Khi bỏ qua Scaling, `Population` chiếm $99.972\%$ tổng phương sai với tải trọng $|v_{11}| = 0.9997$, biến $v_1$ thành gần như trùng khít trục dân số và làm PCA mất hoàn toàn khả năng phân tích cấu trúc 7 loại tội phạm.
4. **Hạn chế của PCA (Holmes, Mục 9.2.7) và Hướng mở rộng**:
   * *Giả định quan hệ tuyến tính*: PCA không biểu diễn được các cấu trúc phi tuyến; ví dụ trong vật lý chuyển động (Holmes tr. 417), liên hệ giữa vận tốc $v$, vị trí $x$ và thời gian $t$ ($v \approx \Delta x / \Delta t$) là quan hệ tỷ số phi tuyến nên không thể xấp xỉ tốt bằng mặt phẳng tuyến tính.
   * *Nhạy cảm với ngoại lai (outliers)*: Do tối thiểu hóa tổng bình phương khoảng cách $L_2$, các thành phố ngoại lai lớn kéo lệch đáng kể hướng trục chính.
   * *Khó diễn giải và không giám sát*: Các trục $v_j$ là tổ hợp tuyến tính của toàn bộ biến gốc và chỉ tối ưu phương sai mà không dùng nhãn mục tiêu.
   * *Hướng mở rộng*: Sử dụng **Kernel PCA**, **Isomap**, **Laplacian Eigenmaps** cho dữ liệu phi tuyến hoặc **Robust PCA** khi dữ liệu có ngoại lai mạnh.

---

## IV. Kết luận

Báo cáo đã trình bày có hệ thống cơ sở toán học, quy trình thuật toán và thực nghiệm ứng dụng của phương pháp Phân tích Thành phần Chính (PCA):
1. **Về mặt lý thuyết**: Làm rõ cầu nối đại số giữa khai triển giá trị kỳ dị $P = U\Sigma V^T$ và bài toán trị riêng của $P^T P$; chứng minh đầy đủ Định lý 9.1 (cả trường hợp $k=1$ và quy nạp tổng quát $k$ chiều với hệ số Lagrange $\mu_r = 0$), đẳng thức bảo toàn năng lượng Frobenius $\|P\|_F^2 = \sum \sigma_j^2$ và công thức sai số tương đối $R(k)$.
2. **Về mặt thực nghiệm**: Triển khai hoàn chỉnh pipeline Train/Test chống rò rỉ dữ liệu trên bộ *Crime Data* gốc (105 thành phố, 8 biến) của Mark H. Holmes. Kết quả thực nghiệm khẳng định mốc giảm chiều hợp lý $k = 2$ (giữ lại $92.07\%$ phương sai), chỉ rõ giới hạn dự đoán 1-D so với 7-D và chứng minh định lượng vai trò bắt buộc của bước co giãn dữ liệu.
3. **Hướng phát triển**: Kết hợp PCA với các kỹ thuật phi tuyến (Kernel PCA, Manifold Learning) hoặc tiền xử lý chống ngoại lai để xử lý hiệu quả hơn những biến đặc thù có quan hệ phi tuyến như tỷ lệ tội phạm bạo lực nghiêm trọng.

---

## Tài liệu tham khảo

1. Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Springer (2016), Chapter 9 (Section 9.2, pp. 397–418) và bộ dữ liệu kèm theo tại `HolmesRPI/IntroSciComp2nd`.
2. Vũ Văn Thiệu, Ban Hà Bằng, Tạ Duy Hoàng, *Giáo trình Tính toán khoa học*, Đại học Bách khoa Hà Nội (SOICT).
3. Pearson, K. (1901), *On lines and planes of closest fit to systems of points in space*, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 2(11), 559–572.
4. Hotelling, H. (1933), *Analysis of a complex of statistical variables into principal components*, Journal of Educational Psychology, 24(6), 417–441.
5. Turk, M., & Pentland, A. (1991), *Eigenfaces for recognition*, Journal of Cognitive Neuroscience, 3(1), 71–86.
6. Novembre, J., et al. (2008), *Genes mirror geography within Europe*, Nature, 456(7218), 98–101.
