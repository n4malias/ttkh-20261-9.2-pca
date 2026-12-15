# Báo Cáo Bài Tập Lớn — Phân Tích Thành Phần Chính (PCA)

> **Học phần**: Tính toán khoa học (SOICT — Đại học Bách khoa Hà Nội)
> **Giảng viên hướng dẫn**: `[Tên giảng viên]`
> **Nhóm thực hiện**: Nguyễn Minh Đức (`20236024`), Nguyễn Bình Minh (`20235780`), Lê Hải Anh (`20236019`), Hoàng Khánh Trình (`20236056`), Đặng Vũ Khánh Vân (`202517115`), Nguyễn Minh Đức (`202517085`)
> **Tài liệu chuẩn**: Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Chương 9, Mục 9.2 (tr. 397–418).

---

## I. Đặt vấn đề

### 1.1. Bài toán

Trong tính toán khoa học và phân tích dữ liệu, các tập quan sát thực nghiệm thường được biểu diễn dưới dạng ma trận dữ liệu $Q \in \mathbb{R}^{n \times m}$, gồm $n$ mẫu quan sát (hàng) và $m$ biến đặc trưng (cột). Khi số chiều $m$ lớn và các biến có tương quan tuyến tính chặt chẽ với nhau, dữ liệu gặp ba vấn đề chính:
* **Dư thừa thông tin**: Nhiều biến phản ánh cùng một xu hướng nền tảng, gây tốn kém lưu trữ và tính toán.
* **Khó trực quan hóa**: Không thể quan sát trực tiếp cấu trúc phân bố của đám mây điểm trong không gian $m > 3$.
* **Giảm tính ổn định mô hình**: Đa cộng tuyến làm tăng sai số và nguy cơ quá khớp (overfitting) khi xây dựng mô hình dự đoán.

Từ đó đặt ra bài toán **giảm chiều dữ liệu tuyến tính**: tìm một không gian con $k$ chiều ($1 \le k < m$) đi qua gốc tọa độ sao cho hình chiếu của đám mây điểm lên không gian con đó bảo toàn tối đa cấu trúc phân tán ban đầu.

Ví dụ dẫn nhập trực quan trong giáo trình Holmes (trường hợp riêng $m = 2$, $k = 1$) xét $n = 20$ cặp quan sát $(L_i, W_i)$ giữa độ dài từ $L_i$ (số chữ cái) và độ dài định nghĩa $W_i$ (số từ) để khớp đường thẳng $W = \alpha L + \beta$:
* **Bất đối xứng của bình phương tối thiểu thông thường (OLS)**: OLS chỉ tối thiểu hóa sai số theo phương của biến phụ thuộc (phương thẳng đứng trên đồ thị). Về nguyên lý, nếu hai biến $L$ và $W$ bình đẳng nhau và tồn tại đường thẳng khớp chung $W = \alpha L + \beta$, thì hệ số góc khi hồi quy $W$ theo $L$ phải bằng nghịch đảo hệ số góc khi hồi quy $L$ theo $W$ ($\alpha_{W|L} = 1/\alpha_{L|W}$). Tuy nhiên trong thực nghiệm:
  * Hồi quy $W$ theo $L$ cho hệ số góc $\alpha_{W|L} = -16.97$.
  * Hồi quy $L$ theo $W$ khi quy đổi ngược lại cho hệ số góc $-44.19$.
  Hai đường thẳng thu được hoàn toàn khác nhau.
* **Hồi quy trực giao**: Để khử tính bất đối xứng, ta tối thiểu hóa tổng bình phương **khoảng cách vuông góc** từ mỗi điểm $(L_i, W_i)$ đến đường thẳng $\alpha L - W + \beta = 0$:
  $$E(\alpha, \beta) = \frac{1}{1+\alpha^2}\sum_{i=1}^n (\alpha L_i + \beta - W_i)^2 \tag{1}$$

Giải trực tiếp `(1)` dẫn tới một phương trình bậc ba phi tuyến theo $\alpha$.
Để tránh giải phương trình bậc ba đó, ta chuẩn hóa dữ liệu qua hai bước: dịch chuyển tâm (trừ trung bình cột để triệt tiêu hệ số chặn $\beta$) và chuẩn hóa tỷ lệ theo chuẩn $L_\infty$ để thu ma trận $P \in \mathbb{R}^{20 \times 2}$. Khi đó, bài toán quy gọn trực tiếp về **Khai triển giá trị kỳ dị (SVD)** $P = U\Sigma V^T$. Vì khoảng cách vuông góc $d_i$ bất biến khi hoán đổi hai trục tọa độ $(L, W) \leftrightarrow (W, L)$, nghiệm đường thẳng thu được từ SVD là **duy nhất và đối xứng hoàn toàn** cho cả hai biến.

![So sánh sai số đứng của OLS và sai số vuông góc của PCA trên dữ liệu Word Length](figures/fig1_ols_vs_pca.png)

### 1.2. Lịch sử phát triển

Phương pháp Phân tích Thành phần Chính (**Principal Component Analysis — PCA**) được hình thành qua hai dấu mốc nền tảng:
1. **Karl Pearson (1901)**: Đề xuất bài toán hình học tìm đường thẳng và mặt phẳng đi qua trọng tâm đám mây điểm sao cho **tổng bình phương khoảng cách vuông góc** từ các điểm tới mặt phẳng là nhỏ nhất.
2. **Harold Hotelling (1933)**: Tiếp cận độc lập từ góc độ thống kê bằng cách tìm các tổ hợp tuyến tính trực giao có **phương sai cực đại** và đặt tên gọi chính thức là *Principal Components* (Thành phần chính).

Hai cách tiếp cận trên thực chất hoàn toàn tương đương nhau về mặt toán học và đều dẫn về bài toán trị riêng của ma trận $P^T P$ hoặc khai triển SVD của $P$.

### 1.3. Ứng dụng thực tế

Trong giáo trình *Mark H. Holmes* (Chương 9, Mục 9.2), PCA được trình bày gắn liền với các ứng dụng xử lý và phân tích dữ liệu đa chiều:
1. **Nén thông tin và khử nhiễu**: Giảm số chiều dữ liệu từ $m$ xuống $k$ nhưng vẫn giữ lại phần lớn năng lượng ($1 - R(k)$), hỗ trợ lưu trữ và trực quan hóa dữ liệu nhiều chiều (như dữ liệu hình ảnh hoặc tín hiệu đo đạc).
2. **Khớp tuyến tính đối xứng (Ví dụ minh họa *Word Length*, Mục 9.2.1)**: Xử lý bài toán hồi quy giữa các biến có vai trò bình đẳng, khắc phục sự phụ thuộc chiều của OLS.
3. **Phân tích và dự đoán dữ liệu kinh tế – xã hội (Ứng dụng *Crime Data*, Mục 9.2.4)**: Phân tích bảng số liệu dân số và tội phạm của 105 thành phố lớn nhất Hoa Kỳ (*U.S. Census Bureau*, 2009) để đánh giá mức độ liên hệ tuyến tính giữa các biến và dự đoán biến chưa biết từ một phần dữ liệu.

---

## II. Thuật toán, phương pháp

*Quy ước ký hiệu chính trong Phần II:*

| Ký hiệu | Ý nghĩa | Miền giá trị / Kích thước |
| :---: | :--- | :--- |
| $Q = (q_{ij})$ | Ma trận dữ liệu thô gồm $n$ mẫu (hàng) và $m$ biến (cột) | $\mathbb{R}^{n \times m}$ |
| $\bar{q}_j,\; c_j$ | Trung bình cột $j$ và vector cột đã quy tâm ($c_{ij} = q_{ij} - \bar{q}_j$) | $\bar{q}_j \in \mathbb{R},\; c_j \in \mathbb{R}^n$ |
| $S_j,\; P$ | Hệ số tỷ lệ (scaling factor) cùng thứ nguyên $q_j$ và ma trận chuẩn hóa $p_{ij} = c_{ij}/S_j$ | $S_j > 0,\; P \in \mathbb{R}^{n \times m}$ |
| $p_i$ | Vector điểm dữ liệu (hàng thứ $i$ của $P$) | $\mathbb{R}^m$ |
| $P = U\Sigma V^T$ | Khai triển SVD của $P$, $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$ | $U \in \mathbb{R}^{n\times n},\, V \in \mathbb{R}^{m\times m}$ |
| $v_j,\; E_k,\; R(k)$ | Cột thứ $j$ của $V$, tổng bình phương sai số và sai số tương đối với $k$ chiều | $\|v_j\|_2=1,\; R(k)\in[0,1]$ |

### 2.1. Kiến thức nền tảng

Từ ma trận dữ liệu thô $Q \in \mathbb{R}^{n \times m}$, sau khi thực hiện chuẩn hóa qua hai bước (trừ trung bình cột và chia cho hệ số tỷ lệ $S_j$, trình bày chi tiết ở Mục 2.2), ta thu được ma trận chuẩn hóa $P \in \mathbb{R}^{n \times m}$ với các hàng là điểm dữ liệu $p_1, \dots, p_n \in \mathbb{R}^m$. Phương pháp PCA dựa trên bốn công cụ đại số tuyến tính sau:

1. **Chuẩn vector và chuẩn Frobenius**: Với vector $x \in \mathbb{R}^m$, chuẩn Euclid là $\|x\|_2 = \sqrt{x^T x}$. Với ma trận $P \in \mathbb{R}^{n \times m}$, chuẩn Frobenius được định nghĩa là:
   $$\|P\|_F = \sqrt{\sum_{i=1}^n \sum_{j=1}^m p_{ij}^2} = \sqrt{\sum_{i=1}^n \|p_i\|_2^2} \tag{2}$$
2. **Phép chiếu trực giao**: Chiếu điểm $p_i \in \mathbb{R}^m$ lên đường thẳng đi qua gốc tọa độ theo vector đơn vị $v_1$ ($\|v_1\|_2 = 1$) cho tọa độ chiếu $\alpha_i = p_i \cdot v_1$ và điểm hình chiếu $\hat{p}_i = (p_i \cdot v_1)v_1$.
3. **Định lý Phổ (Spectral Theorem)**: Ma trận $P^T P \in \mathbb{R}^{m \times m}$ luôn đối xứng thực ($(P^T P)^T = P^T P$) và nửa xác định dương vì với mọi $v \in \mathbb{R}^m$:
   $$v^T (P^T P) v = (Pv)^T(Pv) = \|Pv\|_2^2 \ge 0 \tag{3}$$
   Do đó, $P^T P$ có đủ $m$ trị riêng thực không âm $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_m \ge 0$ và tồn tại ma trận trực giao $V = [v_1, v_2, \dots, v_m] \in \mathbb{R}^{m \times m}$ ($V^T V = V V^T = I_m$) sao cho:
   $$P^T P = V \Lambda V^T, \quad \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_m) \tag{4}$$
4. **Khai triển giá trị kỳ dị (SVD)**: Theo định lý SVD, mọi ma trận $P \in \mathbb{R}^{n \times m}$ đều phân tích được thành:
   $$P = U \Sigma V^T \tag{5}$$
   trong đó:
   * $U \in \mathbb{R}^{n \times n}$ và $V \in \mathbb{R}^{m \times m}$ là các ma trận trực giao ($U^T U = I_n$, $V^T V = V V^T = I_m$).
   * $\Sigma \in \mathbb{R}^{n \times m}$ là ma trận đường chéo chứa các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ ($r \le \min(n, m)$, và $\sigma_j = 0$ nếu $j > r$).

   Thay `(5)` vào $P^T P$:
   $$P^T P = (V \Sigma^T U^T)(U \Sigma V^T) = V (\Sigma^T \Sigma) V^T \tag{6}$$
   Vì $U^T U = I_n$ và $\Sigma^T \Sigma = \operatorname{diag}(\sigma_1^2, \sigma_2^2, \dots, \sigma_m^2) \in \mathbb{R}^{m \times m}$, đối chiếu `(6)` với `(4)` suy ra các cột của $V$ trong SVD chính là các vector riêng trực chuẩn của $P^T P$ và $\lambda_j = \sigma_j^2$ ($j = 1, \dots, m$).

### 2.2. Tiền xử lý dữ liệu: Dịch chuyển tâm và Chuẩn hóa tỷ lệ (Centering & Scaling)

Trước khi phân tích ma trận dữ liệu thô $Q = (q_{ij}) \in \mathbb{R}^{n \times m}$, dữ liệu bắt buộc phải trải qua hai bước biến đổi chuẩn hóa (Holmes, Mục 9.2.2–9.2.3):

1. **Dịch chuyển về tâm dữ liệu (Centering)**: Tính trung bình cộng cột $\bar{q}_j = \frac{1}{n}\sum_{i=1}^n q_{ij}$ và đặt $c_{ij} = q_{ij} - \bar{q}_j$. Phép tịnh tiến này đưa trọng tâm đám mây điểm về gốc tọa độ $O(0, \dots, 0)$, nhờ đó siêu phẳng khớp tối ưu đi qua $O$ và triệt tiêu hệ số chặn.
2. **Chuẩn hóa tỷ lệ (Scaling)**: Chia mỗi cột đã quy tâm $c_j \in \mathbb{R}^n$ cho một hệ số tỷ lệ $S_j > 0$ **có cùng đơn vị đo với $q_j$**:
   $$p_{ij} = \frac{c_{ij}}{S_j} = \frac{q_{ij} - \bar{q}_j}{S_j} \tag{7}$$
   Nhờ đó ma trận $P$ trở thành **vô thứ nguyên**, ngăn tình trạng một biến có độ lớn số học hàng triệu (như dân số) lấn át hoàn toàn phương sai của các biến nhỏ hơn hàng trăm lần (như số vụ giết người). Bảng dưới tổng hợp 5 công thức chọn $S_j$ trong giáo trình Holmes (Mục 9.2.3, tr. 409–410):

| Phương pháp chuẩn hóa                                  | Công thức $S_j$                                     | Đặc điểm và Phạm vi áp dụng                                                                                            |
| :----------------------------------------------------- | :-------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------- |
| Chuẩn $L_1$ trung bình                                 | $S_j = \frac{1}{n}\|c_j\|_1$                        | Ít nhạy với điểm ngoại lai (outliers) hơn chuẩn $L_2$                                                                  |
| Chuẩn $L_2$ (RMS — căn bậc hai trung bình bình phương) | $S_j = \frac{1}{\sqrt{n}}\|c_j\|_2$                 | Chuẩn hóa theo cỡ mẫu $n$; được Holmes dùng trực tiếp trong mã nguồn thực nghiệm Crime Data                           |
| Autoscaling (Z-score)                                  | $S_j = \frac{1}{\sqrt{n-1}}\|c_j\|_2$               | Chia cho độ lệch chuẩn mẫu; $\frac{1}{n-1}P^T P$ là ma trận tương quan                                                 |
| Chuẩn vô cùng ($L_\infty$)                             | $S_j = \|c_j\|_\infty = \max_i \lvert c_{ij}\rvert$ | Đưa toàn bộ dữ liệu vào $[-1, 1]$ (dùng trong ví dụ Word Length)                                                       |
| Range scaling                                          | $S_j = \max_i q_{ij} - \min_i q_{ij}$               | Chuẩn hóa theo biên độ lớn nhất – nhỏ nhất của biến thô                                                                |

### 2.3. Định lý Principal Component Decomposition (PCD) và Chứng minh tối ưu

> **Định lý PCD (Holmes — Theorem 9.1, tr. 405).**
> Cho $P \in \mathbb{R}^{n \times m}$ có khai triển SVD là $P = U\Sigma V^T$ với các cột trực chuẩn của $V$ là $v_1, v_2, \dots, v_m$ ứng với $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$. Khi đó, với mọi $1 \le k < m$, không gian con $k$ chiều đi qua gốc tọa độ tối thiểu hóa tổng bình phương khoảng cách vuông góc $E_k$ tới các điểm $p_1, \dots, p_n$ được sinh bởi $k$ cột đầu tiên $v_1, v_2, \dots, v_k$ của ma trận $V$.

**Chứng minh:**

*Bước 1 — Trường hợp $k = 1$ (Bài toán tối ưu một trục đơn vị $v_1$).*
Với một vector đơn vị $v_1 \in \mathbb{R}^m$ ($\|v_1\|_2^2 = v_1^T v_1 = 1$), hình chiếu vuông góc của điểm $p_i$ lên đường thẳng sinh bởi $v_1$ là $\hat{p}_i = (p_i \cdot v_1)v_1$. Vì $(p_i - \hat{p}_i) \perp \hat{p}_i$, áp dụng định lý Pythagoras trong $\mathbb{R}^m$ ta có bình phương khoảng cách vuông góc từ $p_i$ tới đường thẳng là:
$$d_i^2 = \|p_i - \hat{p}_i\|_2^2 = \|p_i\|_2^2 - \|\hat{p}_i\|_2^2 = p_i \cdot p_i - (p_i \cdot v_1)^2 \tag{8}$$
Cộng theo toàn bộ $n$ điểm và lưu ý vector cột $P v_1$ có phần tử thứ $i$ đúng bằng $p_i \cdot v_1$, nên $\sum_{i=1}^n (p_i \cdot v_1)^2 = \|P v_1\|_2^2 = v_1^T (P^T P) v_1$. Tổng bình phương sai số trở thành:
$$E_1(v_1) = \sum_{i=1}^n d_i^2 = \sum_{i=1}^n \|p_i\|_2^2 - v_1^T (P^T P) v_1 = \|P\|_F^2 - v_1^T (P^T P) v_1 \tag{9}$$
Để tìm cực tiểu của $E_1(v_1)$ dưới ràng buộc $v_1^T v_1 - 1 = 0$, ta lập hàm Lagrange:
$$\mathcal{L}(v_1, \lambda_1) = \|P\|_F^2 - v_1^T (P^T P) v_1 + \lambda_1 (v_1^T v_1 - 1) \tag{10}$$
Lấy gradient theo $v_1$ và cho bằng không (sử dụng tính đối xứng của $P^T P$):
$$\nabla_{v_1}\mathcal{L} = -2(P^T P)v_1 + 2\lambda_1 v_1 = 0 \iff (P^T P)v_1 = \lambda_1 v_1 \tag{11}$$
Nhân trái `(11)` với $v_1^T$ và dùng $v_1^T v_1 = 1$, ta được $v_1^T (P^T P) v_1 = \lambda_1$. Thay vào `(9)` cho $E_1(v_1) = \|P\|_F^2 - \lambda_1$. Vì kết quả phân rã SVD `(6)` ở Mục 2.1 đã chỉ ra các cột của $V$ là vector riêng trực chuẩn của $P^T P$ ứng với $\lambda_1 = \sigma_1^2 \ge \dots \ge \lambda_m = \sigma_m^2$, nên $E_1$ đạt giá trị nhỏ nhất khi chọn trị riêng lớn nhất $\lambda_{\max} = \sigma_1^2$, tức $v_1$ chính là cột đầu tiên của $V$.

*Bước 2 — Quy nạp cho $k$ chiều ($2 \le k < m$).*
Giả sử không gian con $k$ chiều được sinh bởi cơ sở trực chuẩn $\{w_1, \dots, w_k\}$ thỏa mãn $w_r^T w_r = 1$ và $w_r^T w_s = 0$ ($\forall r \ne s$). Hình chiếu của $p_i$ lên không gian con này là $\hat{p}_i = \sum_{r=1}^k (p_i \cdot w_r)w_r$. Do các vector thành phần $(p_i \cdot w_r)w_r$ đôi một trực giao với nhau ($w_r \cdot w_s = 0$ khi $r \ne s$), áp dụng định lý Pythagoras nhiều chiều ta thu được:
$$\|\hat{p}_i\|_2^2 = \left\|\sum_{r=1}^k (p_i \cdot w_r)w_r\right\|_2^2 = \sum_{r=1}^k (p_i \cdot w_r)^2 \tag{12}$$
Cộng theo $i = 1, \dots, n$ tương tự `(9)`, tổng bình phương khoảng cách vuông góc $E_k$ viết gọn thành:
$$E_k(w_1,\dots,w_k) = \|P\|_F^2 - \sum_{r=1}^k w_r^T (P^T P) w_r = \|P\|_F^2 - \sum_{r=1}^k \|P w_r\|_2^2 \tag{13}$$
Từ `(13)` thấy rõ **tính tương đương hai góc nhìn**: vì $\|P\|_F^2$ là hằng số không phụ thuộc vào $\{w_r\}$, bài toán tối thiểu hóa tổng bình phương khoảng cách vuông góc $E_k$ (cách tiếp cận của Pearson) hoàn toàn tương đương với bài toán tối đa hóa tổng bình phương tọa độ chiếu $\sum_{r=1}^k \|P w_r\|_2^2$ (tức tổng phương sai chiếu theo cách tiếp cận của Hotelling).

Theo giả thiết quy nạp, $k-1$ trục tối ưu đầu tiên đã chọn là $w_s = v_s$ ($s = 1, \dots, k-1$) thỏa $(P^T P)v_s = \lambda_s v_s$ và $v_s^T v_s = 1$. Tách số hạng $r = k$ trong `(13)` và thay:
$$w_s^T (P^T P) w_s = v_s^T (\lambda_s v_s) = \lambda_s (v_s^T v_s) = \lambda_s \quad (s = 1, \dots, k-1)$$
ta được hàm mục tiêu chỉ còn phụ thuộc vào ẩn $w_k$:
$$E_k(w_k) = \|P\|_F^2 - \sum_{s=1}^{k-1} \lambda_s - w_k^T (P^T P) w_k \tag{14}$$
Lập hàm Lagrange cho bài toán cực tiểu hóa $E_k(w_k)$ với ràng buộc chuẩn hóa $w_k^T w_k = 1$ và các ràng buộc trực giao $v_s^T w_k = 0$ ($s = 1, \dots, k-1$):
$$\mathcal{L}_k(w_k, \lambda_k, \mu) = \|P\|_F^2 - \sum_{s=1}^{k-1} \lambda_s - w_k^T(P^T P)w_k + \lambda_k(w_k^T w_k - 1) + \sum_{s=1}^{k-1} \mu_s (v_s^T w_k) \tag{15}$$
Lấy gradient theo $w_k$ và cho bằng không:
$$-2(P^T P)w_k + 2\lambda_k w_k + \sum_{s=1}^{k-1} \mu_s v_s = 0 \tag{16}$$
Nhân trái `(16)` với $v_r^T$ ($1 \le r \le k-1$):
* Vì hệ $\{v_1,\dots,v_{k-1}\}$ trực chuẩn, trong tổng $\sum_{s=1}^{k-1} \mu_s (v_r^T v_s)$ mọi số hạng $s \ne r$ bị triệt tiêu ($v_r^T v_s = 0$), chỉ còn duy nhất số hạng $s = r$ có $v_r^T v_r = 1$, cho kết quả $\mu_r$.
* Hai số hạng đầu đều triệt tiêu vì $v_r^T w_k = 0$ và $v_r^T (P^T P) w_k = ((P^T P)v_r)^T w_k = \lambda_r (v_r^T w_k) = 0$.

Suy ra $\mu_r = 0$ với mọi $r = 1, \dots, k-1$. Do đó `(16)` rút gọn thành $(P^T P)w_k = \lambda_k w_k$ và sai số là:
$$E_k = \|P\|_F^2 - (\lambda_1 + \lambda_2 + \dots + \lambda_k) \tag{17}$$
Để $E_k$ nhỏ nhất, phải chọn $\lambda_k$ là trị riêng lớn thứ $k$ của $P^T P$ ($\lambda_k = \sigma_k^2$), tương ứng với $w_k = v_k$. $\square$

### 2.4. Diễn giải hình học và Sai số xấp xỉ $R(k)$

Trong không gian $\mathbb{R}^3$ (Holmes, Mục 9.2.5), một đám mây điểm thường phân bố dạng khối bầu dục (ellipsoid). Về mặt hình học, PCA thực hiện hai phép biến đổi: (1) đưa tâm đám mây về gốc tọa độ $O$, và (2) xoay hệ trục sang các vector trực chuẩn $(v_1, v_2, v_3)$ sao cho $v_1$ hướng theo phương phân tán dài nhất, $v_2$ theo phương phân tán lớn thứ hai (vuông góc $v_1$), và $v_3$ theo phương có độ trải nhỏ nhất. Khi độ trải theo $v_3$ rất nhỏ ($\sigma_3 \ll \sigma_1, \sigma_2$), phép chiếu xuống mặt phẳng $(v_1, v_2)$ làm phẳng dữ liệu từ 3D về 2D mà hầu như không làm mất thông tin.

![Minh họa hình học xoay trục khối ellipsoid 3D và hình chiếu xuống mặt phẳng (v1, v2)](figures/fig2_svd_ellipsoid.png)

Để định lượng sai số khi chỉ giữ $k$ trục đầu tiên, từ định nghĩa `(2)` và khai triển SVD `(5)` ta viết lại tổng bình phương mọi phần tử của $P$ theo các cột $v_j$:
$$\|P\|_F^2 = \sum_{i=1}^n \|p_i\|_2^2 = \sum_{j=1}^m \|P v_j\|_2^2 = \sum_{j=1}^m \sigma_j^2 \tag{18}$$
*(Vì khi dùng đủ toàn bộ $m$ cột trực chuẩn của $V$, sai số xấp xỉ $E_m = 0$, nên từ `(17)` với $k=m$ suy ra trực tiếp $\|P\|_F^2 = \sum_{j=1}^m \sigma_j^2$).*

Thay `(18)` và $\lambda_j = \sigma_j^2$ vào `(17)`, tổng bình phương sai số bị bỏ đi khi giữ $k$ thành phần (tương ứng công thức 9.24 trong sách Holmes) là:
$$E_k = \sum_{j=1}^m \sigma_j^2 - \sum_{j=1}^k \sigma_j^2 = \sum_{j=k+1}^m \sigma_j^2 \tag{19}$$
Từ đó thu được **sai số tương đối $R(k)$** (tỷ lệ phương sai bị mất, tương ứng công thức 9.25 của Holmes, tr. 416):
$$R(k) = \frac{E_k}{\|P\|_F^2} = \frac{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \cdots + \sigma_m^2}{\sigma_1^2 + \sigma_2^2 + \cdots + \sigma_m^2}, \quad (1 \le k < m) \tag{20}$$
Tỷ lệ thông tin (phương sai) giữ lại tương ứng bằng $1 - R(k)$.

### 2.5. Thuật toán PCA qua SVD và Tiêu chuẩn chọn $k$

Quy trình tính toán PCA cho một ma trận dữ liệu $Q \in \mathbb{R}^{n \times m}$ gồm 5 bước:
1. **Dịch chuyển tâm**: Tính trung bình cột $\bar{q}_j = \frac{1}{n}\sum_{i=1}^n q_{ij}$ và $c_{ij} = q_{ij} - \bar{q}_j$.
2. **Chuẩn hóa tỷ lệ**: Chọn hệ số $S_j > 0$ phù hợp và tính $P = (p_{ij})$ với $p_{ij} = c_{ij}/S_j$.
3. **Khai triển SVD**: Tính trực tiếp $P = U \Sigma V^T$ bằng thuật toán SVD số học để thu $\sigma_1 \ge \dots \ge \sigma_m$ và $V = [v_1, \dots, v_m]$.
4. **Chọn số chiều $k$**: Áp dụng một trong ba tiêu chuẩn: **Guttman–Kaiser**, **Cattell's Scree Test**, hoặc **Ngưỡng sai số $R(k) < \text{tol}$**.
5. **Xấp xỉ không gian con $k$ chiều**: Lấy $V_k = [v_1, \dots, v_k] \in \mathbb{R}^{m \times k}$; mỗi điểm dữ liệu $p_i$ được xấp xỉ bởi hình chiếu $\hat{p}_i = \sum_{j=1}^k \alpha_{ij} v_j$ với hệ số $\alpha_{ij} = p_i \cdot v_j$.

**Lưu ý ổn định số học**: Luôn chạy SVD trực tiếp trên $P$ thay vì tính tường minh ma trận $P^T P$ rồi tìm trị riêng, vì $\kappa(P^T P) = \kappa(P)^2$ dễ làm mất chữ số có nghĩa ở các giá trị kỳ dị nhỏ $\sigma_m$.

Ba tiêu chuẩn chọn số thành phần chính $k$ theo Holmes (Mục 9.2.6, tr. 416–417):
* **Tiêu chuẩn Guttman–Kaiser**: Tính giá trị kỳ dị trung bình $\bar{\sigma} = \frac{1}{m}\sum_{j=1}^m \sigma_j$ và chỉ giữ lại các thành phần thỏa $\sigma_j > \bar{\sigma}$ (các trục mang thông tin trên mức trung bình).
* **Kiểm tra khuỷu tay (Cattell's Scree Test)**: Vẽ đồ thị $\sigma_k$ giảm dần theo $k$ và chọn điểm gãy ("khuỷu tay") nơi đường cong chuyển từ dốc đứng sang đi ngang thoải.
* **Ngưỡng sai số tương đối $R(k) < \text{tol}$**: Chọn $k$ nhỏ nhất sao cho phần mất mát nhỏ hơn ngưỡng cho trước (thường $\text{tol} \in [0.05, 0.25]$, giữ lại $75\%\text{–}95\%$ tổng phương sai).

*(Minh họa trực quan đồ thị $\sigma_k$ kèm ngưỡng Guttman–Kaiser và đường cong $R(k)$ được trình bày trực tiếp trên dữ liệu Crime Data ở Hình 3, Mục 3.3).*

---

## III. Ứng dụng, thực nghiệm

### 3.1. Môi trường thực nghiệm

Toàn bộ thí nghiệm được cài đặt tự viết bằng **Python 3.13** sử dụng hai thư viện chính: `numpy` (tính toán ma trận và khai triển SVD) và `matplotlib`.

### 3.2. Dữ liệu thực nghiệm

Dữ liệu thực nghiệm là tập **Crime Data gốc** (`crime_data_2009.txt`) từ bộ tài liệu đi kèm giáo trình Mark H. Holmes (*U.S. Census Bureau*, số liệu tội phạm năm 2009 tại các thành phố lớn nhất Hoa Kỳ). Đối chiếu với tệp bảng gốc (`original_crime_dataset.xlsx`), sau khi loại 3 thành phố khuyết dữ liệu (Chicago, Tucson, Toledo) từ 108 thành phố ban đầu, tập dữ liệu gồm **$n = 105$ thành phố** và **$m = 8$ biến** *(trong đó 7 cột tội phạm là số vụ báo cáo tại từng thành phố trong năm 2009)*:
* `Population` (dân số thành phố), `Murder` (cột 2 trong file dữ liệu rút gọn của tác giả), `Rape`, `Robbery`, `Assault`, `Burglary`, `Larceny`, `Vehicle Theft`.

**Quy trình Train / Test và phương pháp thực nghiệm**:
* **Chia dữ liệu**: Tuân thủ đúng thiết lập trong mã nguồn mẫu của Holmes, các hàng được tách xen kẽ thành tập Training ($n_{\text{train}} = 52$, hàng lẻ) và tập Testing ($n_{\text{test}} = 52$, hàng chẵn).
* **Chuẩn hóa chống rò rỉ dữ liệu (Data Leakage)**: Tính trung bình $\bar{q}_j^{\text{train}}$ và hệ số tỷ lệ **RMS** (*Root Mean Square*: $S_j^{\text{train}} = \frac{1}{\sqrt{n_{\text{train}}}}\|c_j\|_2$) **chỉ trên tập Training**; giữ nguyên hai giá trị này để chuẩn hóa tập Testing.
* **Kịch bản đánh giá**: (1) Xác định phổ $\sigma_k$ và ngưỡng chọn $k$; (2) Kiểm định dự đoán 1-D từ 1 biến (`Murder`) sang 7 biến còn lại; (3) Kiểm định dự đoán 7-D từ 7 biến sang 1 biến (`Vehicle Theft` và `Murder`).

### 3.3. Mô tả kết quả thực nghiệm

#### a) Thống kê mô tả và Phổ giá trị kỳ dị trên tập Training

Bảng dưới tóm tắt phân bố thô của 8 biến trên tập Training ($n_{\text{train}} = 52$), cho thấy sự chênh lệch hàng trăm nghìn lần về thang đo giữa `Population` và các biến tội phạm:

| Biến đặc trưng  | Trung bình $\bar{q}_j$ | Hệ số tỷ lệ $S_j$ (RMS) | Giá trị nhỏ nhất | Giá trị lớn nhất |
| :-------------- | :--------------------: | :---------------------: | :--------------: | :--------------: |
| `Population`    |     $640{,}405.67$     |    $1{,}154{,}732.78$   |   $202{,}714$    | $8{,}400{,}907$  |
| `Murder`        |      $5{,}268.12$      |       $7{,}517.66$      |      $153$       |    $46{,}357$    |
| `Rape`          |        $70.58$         |         $97.11$         |       $2$        |      $471$       |
| `Robbery`       |        $221.56$        |        $205.70$         |       $19$       |      $896$       |
| `Assault`       |      $2{,}122.37$      |       $3{,}163.11$      |       $55$       |    $18{,}597$    |
| `Burglary`      |     $25{,}812.33$      |      $27{,}371.50$      |    $2{,}996$     |   $142{,}000$    |
| `Larceny`       |      $5{,}875.96$      |       $5{,}891.17$      |      $481$       |    $29{,}279$    |
| `Vehicle Theft` |     $17{,}015.08$      |      $19{,}688.83$      |    $2{,}365$     |   $112{,}526$    |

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

Xét một thành phố bất kỳ trên tập Test có vector chuẩn hóa $p = [p_1, p_2, \dots, p_8]^T$ (với $p_2$ là `Murder`). Theo xấp xỉ $k=1$ của Định lý PCD, $p \approx \alpha v_1$. Biết $p_2$, suy ra tọa độ $\alpha = p_2 / v_{21}$ và dự đoán 7 biến còn lại theo:
$$p_i \approx a_i p_2, \quad a_i = \frac{v_{i1}}{v_{21}} \quad (i \ne 2) \tag{21}$$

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

Chọn mô hình xấp xỉ $k = 7$ thành phần chính đầu tiên theo Định lý PCD và hoán đổi cột dữ liệu sao cho biến cần dự đoán nằm ở vị trí $p_1$, xấp xỉ $p \approx \sum_{i=1}^7 \alpha_i v_i$ được viết thành hệ ma trận (tương ứng công thức 9.22 trong sách Holmes, tr. 413):
$$\begin{bmatrix} p_1 \\ \hline p_2 \\ \vdots \\ p_8 \end{bmatrix} = \begin{bmatrix} v_{11} & v_{12} & \cdots & v_{17} \\ \hline v_{21} & v_{22} & \cdots & v_{27} \\ \vdots & \vdots & \ddots & \vdots \\ v_{81} & v_{82} & \cdots & v_{87} \end{bmatrix} \begin{bmatrix} \alpha_1 \\ \alpha_2 \\ \vdots \\ \alpha_7 \end{bmatrix} \tag{22}$$

Tách phần khối dưới gồm 7 phương trình và 7 ẩn $\alpha = [\alpha_1, \dots, \alpha_7]^T$:
$$\begin{bmatrix} p_2 \\ \vdots \\ p_8 \end{bmatrix} = \underbrace{\begin{bmatrix} v_{21} & \cdots & v_{27} \\ \vdots & \ddots & \vdots \\ v_{81} & \cdots & v_{87} \end{bmatrix}}_{V_{\text{dưới}} \in \mathbb{R}^{7\times 7}} \begin{bmatrix} \alpha_1 \\ \vdots \\ \alpha_7 \end{bmatrix} \implies \alpha_i = \sum_{j=2}^8 a_{ij} p_j, \quad (A_{\text{inv}} = V_{\text{dưới}}^{-1}) \tag{23}$$
Thế biểu thức của $\alpha_i$ từ `(23)` vào hàng thứ nhất $p_1 = \sum_{i=1}^7 v_{1i}\alpha_i$ của `(22)`:
$$p_1 = \sum_{i=1}^7 v_{1i}\left(\sum_{j=2}^8 a_{ij} p_j\right) = \sum_{j=2}^8 \left(\sum_{i=1}^7 v_{1i} a_{ij}\right) p_j = a_2 p_2 + a_3 p_3 + \cdots + a_8 p_8 \tag{24}$$
với $a_j = \sum_{i=1}^7 v_{1i} a_{ij}$ (tương ứng công thức 9.23 trong sách Holmes).

| Biến mục tiêu (7-D) | MSPE (Test) | RMSE (Test) | MAD (Test) | Hệ số $R^2$ (Test) | So với 1-D |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `Vehicle Theft` | **$0.0110$** | **$0.1047$** | **$0.0634$** | **$0.973$** | Cải thiện mạnh ($R^2: 0.772 \to 0.973$) |
| `Murder` | $144.0781$ | $12.0033$ | $7.2685$ | $0.233$ | Sai lệch rất lớn |

![Thí nghiệm 7-D: Dự đoán Vehicle Theft và Murder trên tập Test đối chiếu đường y=x](figures/fig5_crime_7d.png)

### 3.4. Phân tích kết quả

* **Kết quả thực nghiệm 1-D**:
  * Khi chỉ dùng `Murder` để dự đoán các biến khác trên tập Test, mô hình ước lượng khá chính xác `Assault` ($R^2 = 0.950$) và đạt mức khá đối với `Population` ($R^2 = 0.757$).
  * Ngược lại, các loại tội phạm khác (như `Robbery` $R^2 = 0.769$ hay `Larceny` $R^2 = 0.743$) có độ phân tán rộng hơn, cho thấy một thành phần chính $v_1$ chưa đủ để mô tả toàn bộ cấu trúc dữ liệu.
* **Kết quả thực nghiệm 7-D**:
  * Theo Định lý PCD ($1 \le k < m$), khi chọn xấp xỉ $k = 7$ chiều ($p \approx \sum_{i=1}^7 \alpha_i v_i$), 7 biến đã biết giúp giải hệ vuông $7 \times 7$ xác định duy nhất $(\alpha_1, \dots, \alpha_7)$, từ đó dự đoán biến còn lại qua `(24)`.
  * Mô hình dự đoán rất chính xác `Vehicle Theft` (bám sát đường chuẩn $y = x$, $R^2 = 0.973$), ngược lại dự đoán `Murder` sai lệch mạnh ($R^2 = 0.233$; về mặt số học, các hệ số $a_j$ của `Murder` bị khuếch đại lớn khi nghịch đảo $V_{\text{dưới}}$).
  * Như vậy, PCA giúp làm rõ sự tồn tại hay không tồn tại của mối liên hệ tuyến tính giữa các biến; còn nguyên nhân thực tế vì sao `Murder` không thể suy ra từ 7 biến còn lại liên quan tới các yếu tố kinh tế – xã hội phức tạp nằm ngoài phạm vi toán học.

### 3.5. Hạn chế của PCA và Hướng mở rộng

Theo Holmes (Mục 9.2.7, tr. 417–418), dù hiệu quả trong giảm chiều tuyến tính, PCA vẫn tồn tại các hạn chế cốt lõi:
* **Giả định quan hệ tuyến tính**: PCA không biểu diễn được các cấu trúc phi tuyến; ví dụ trong vật lý chuyển động (Holmes tr. 417), liên hệ giữa vận tốc $v$, vị trí $x$ và thời gian $t$ ($v \approx \Delta x / \Delta t$) là quan hệ tỷ số phi tuyến nên không thể xấp xỉ bằng mặt phẳng tuyến tính.
* **Nhạy cảm với ngoại lai (outliers)**: Do tối thiểu hóa tổng bình phương khoảng cách $L_2$, các điểm dị thường kéo lệch đáng kể hướng trục chính.
* **Khó diễn giải và không giám sát**: Các trục $v_j$ là tổ hợp tuyến tính của toàn bộ biến gốc và chỉ tối ưu phương sai mà không sử dụng nhãn mục tiêu.
* **Hướng mở rộng**: Áp dụng **Kernel PCA**, **Isomap**, **Laplacian Eigenmaps** cho dữ liệu phi tuyến hoặc **Robust PCA** khi dữ liệu có nhiễu ngoại lai mạnh.

---

## IV. Kết luận

Báo cáo đã trình bày có hệ thống cơ sở toán học, quy trình thuật toán và thực nghiệm ứng dụng của phương pháp Phân tích Thành phần Chính (PCA):
1. **Về mặt lý thuyết**: Làm rõ nền tảng đại số tuyến tính và mối liên hệ trực tiếp giữa khai triển giá trị kỳ dị $P = U\Sigma V^T$ với bài toán trị riêng của $P^T P$; chứng minh đầy đủ Định lý PCD (cả trường hợp $k=1$ và quy nạp tổng quát $k$ chiều với $\mu_r = 0$), đẳng thức bảo toàn năng lượng $\|P\|_F^2 = \sum \sigma_j^2$ và công thức sai số tương đối $R(k)$.
2. **Về mặt thực nghiệm**: Triển khai hoàn chỉnh quy trình Train/Test chống rò rỉ dữ liệu trên bộ *Crime Data* gốc (105 thành phố, 8 biến) của Mark H. Holmes. Kết quả thực nghiệm khẳng định mốc giảm chiều hợp lý $k = 2$ (giữ lại $92.07\%$ phương sai) và làm rõ khả năng dự đoán của mô hình 1-D so với 7-D trên từng loại biến.
3. **Hướng phát triển**: Kết hợp PCA với các kỹ thuật phi tuyến (Kernel PCA, Manifold Learning) hoặc tiền xử lý chống ngoại lai để xử lý hiệu quả hơn những biến đặc thù có quan hệ phi tuyến.

---

## Tài liệu tham khảo

1. Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Springer (2016), Chapter 9 (Section 9.2, pp. 397–418) và bộ dữ liệu kèm theo tại `HolmesRPI/IntroSciComp2nd`.
2. Vũ Văn Thiệu, Ban Hà Bằng, Tạ Duy Hoàng, *Giáo trình Tính toán khoa học*, Đại học Bách khoa Hà Nội (SOICT).
3. Pearson, K. (1901), *On lines and planes of closest fit to systems of points in space*, Philosophical Magazine, 2(11), 559–572.
4. Hotelling, H. (1933), *Analysis of a complex of statistical variables into principal components*, Journal of Educational Psychology, 24(6), 417–441.
