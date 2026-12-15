# 9.2. Principal Component Analysis & 9.2.1. Example: Word Length

> **Phạm vi**: Sách *Mark H. Holmes — Introduction to Scientific Computing and Data Analysis*, Mục 9.2 và 9.2.1 (trang 397–402).  
> **Người phụ trách**: Hải Anh

---

## 1. Bối Cảnh & Mục Tiêu (Context & Objective)

### 9.2. Principal Component Analysis (PCA)

- **Mục tiêu**: xây dựng phương pháp **tìm mối liên hệ giữa các đại lượng đo được từ thực nghiệm**, kể cả khi không có lý do hiển nhiên nào để chúng phải liên hệ với nhau.
- **Hiểu nôm na**: coi dữ liệu là một đám mây điểm. PCA tìm **hướng mà đám mây trải dài nhất** (thành phần chính thứ nhất), rồi đến hướng vuông góc trải dài thứ hai, v.v. Nếu đám mây gần như nằm dọc một đường thẳng thì các biến có quan hệ tuyến tính với nhau.

> **VD**: đo chiều cao và cân nặng của một lớp học. Hai đại lượng thường tăng cùng nhau nên đám điểm chạy chéo lên. Hướng chéo đó là thành phần chính, có thể hiểu là "tầm vóc": chỉ cần 1 con số thay cho 2 con số mà vẫn giữ phần lớn thông tin.

- **Cách tiếp cận**: phương pháp được giới thiệu qua ví dụ 9.2.1 Word Length, cho thấy:
  - Cách dùng **SVD** để tìm ra các mối liên hệ.
  - PCA **giao thoa với bài toán hồi quy** ở chương 8.
- **Ý nghĩa**: ví dụ chỉ có 2 biến nên vẽ được lên mặt phẳng, dễ thấy bằng mắt PCA làm gì. Trường hợp tổng quát với $m$ biến được xây dựng ở 9.2.2.

### 9.2.1. Bài toán Word Length

- Câu hỏi: **có mối liên hệ nào giữa độ dài của một từ và số từ dùng trong định nghĩa của nó trong từ điển không?**
- Dữ liệu mẫu: Bảng 9.1, lấy từ từ điển Merriam-Webster ($n = 20$ từ).
  - $L$: số chữ cái của một từ.
  - $W$: số từ xuất hiện trong định nghĩa của từ đó.
  - $X, Y$: giá trị đã quy tâm (*centered*).
  - $x, y$: giá trị đã chia tỷ lệ (*scaled*).

![Table 9.1: Số chữ cái L, số từ W trong định nghĩa, giá trị quy tâm X, Y và giá trị chia tỷ lệ x, y (Sách Holmes, tr. 398)](04-ttkh/projects/repo/9-2-1/assets/table-9-1.png)

- Kiểm tra xem có **quan hệ tuyến tính** hay không, tức là khớp:

$$
W = \alpha L + \beta \qquad (9.1)
$$

- $\alpha$: hệ số góc — khi từ dài thêm 1 chữ cái thì số từ trong định nghĩa thay đổi bao nhiêu.
- $\beta$: hệ số tự do (giao điểm với trục $W$).

> **VD**: *bag* có $L = 3, W = 223$ (từ ngắn, định nghĩa dài); *scoundrel* có $L = 9, W = 4$ (từ dài, định nghĩa ngắn). Có vẻ từ ngắn thường có định nghĩa dài hơn, nhưng các điểm khá phân tán (*if* có $L = 2$ nhưng $W$ chỉ bằng 101) ➔ cần một phương pháp để định lượng mối liên hệ.

---

## 2. Phương Pháp / Quy Trình Thực Hiện

```mermaid
flowchart LR
    A["Bảng 9.1<br/>(L, W)"] --> B["Center<br/>X = L − L̄, Y = W − W̄"]
    B --> C["Scale<br/>x = X/X_c, y = Y/Y_c"]
    C --> D["Cực tiểu E(α)<br/>→ α ≈ −0.830"]
    D --> E["Đổi về biến gốc<br/>W ≈ 258.4 − 25.5L"]
    C --> F["SVD: P = UΣVᵀ<br/>v₁ cho cùng α"]
```

### Biến độc lập và biến phụ thuộc

- Viết theo (9.1) ngầm coi $L$ là biến độc lập, $W$ là biến phụ thuộc. Ở đây việc chọn là **gần như tùy ý**, có thể viết:

$$
L = aW + b \qquad (9.2)
$$

- Về mặt toán học, (9.1) và (9.2) tương đương với $\alpha = 1/a$, $\beta = -b/a$.
- Tuy nhiên (mục 8.3.3): **bình phương tối thiểu tuyến tính truyền thống** áp dụng cho (9.1) **không cho ra các hệ số tương đương** với khi áp dụng cho (9.2).
- **Vì sao?**
  - Bình phương tối thiểu cho (9.1) cực tiểu $\sum(\alpha L_i + \beta - W_i)^2$ ➔ đo sai số theo **phương thẳng đứng**.
  - Bình phương tối thiểu cho (9.2) cực tiểu $\sum(aW_i + b - L_i)^2$ ➔ đo sai số theo **phương nằm ngang**.
  - Hai bài toán cực tiểu hóa hai đại lượng khác nhau ➔ hai đường thẳng khác nhau (chỉ trùng khi mọi điểm nằm đúng trên một đường).
- ➔ Kết quả phụ thuộc vào việc chọn biến độc lập, trong khi ở bài toán này việc chọn đó là tùy ý.

### Hồi quy trực giao (Orthogonal regression)

- Dùng **khoảng cách thật** (vuông góc) giữa điểm và đường thẳng (Hình 8.5), tránh được vấn đề trên. Hàm sai số:

$$
E(\alpha, \beta) = \frac{1}{1+\alpha^2} \sum_{i=1}^{n} (\alpha L_i + \beta - W_i)^2 \qquad (9.3)
$$

- **Cách tính**: đường thẳng $\alpha L - W + \beta = 0$; khoảng cách từ $(L_i, W_i)$ đến đường là $\dfrac{|\alpha L_i + \beta - W_i|}{\sqrt{1+\alpha^2}}$. Bình phương rồi cộng cho $n$ điểm ➔ (9.3).
- **Ý nghĩa**: hệ số $\frac{1}{1+\alpha^2}$ đổi khoảng cách theo phương đứng thành khoảng cách vuông góc thật. Khoảng cách vuông góc không phụ thuộc việc chọn biến độc lập ➔ (9.1) hay (9.2) đều cho **cùng một đường thẳng**.
- (9.3) còn **2 vấn đề**:
  1. Tìm cực tiểu của $E$ khó ➔ **Center the Data**.
  2. Các biến khác nhau về đơn vị và độ lớn ➔ **Scale Data**.

### Center the Data (đưa dữ liệu về tâm)

- Vấn đề: dù chỉ có 2 biến, tìm cực tiểu của $E$ vẫn phải **giải một phương trình bậc 3**.
- Cách giải quyết: quy tâm dữ liệu bằng giá trị trung bình:

$$
\bar{L} = \frac{1}{n}\sum_{i=1}^{n} L_i, \qquad \bar{W} = \frac{1}{n}\sum_{i=1}^{n} W_i \qquad (9.4)
$$

> **VD**: $\sum L_i = 120 \Rightarrow \bar{L} = 120/20 = 6$; $\sum W_i = 2106 \Rightarrow \bar{W} = 2106/20 = 105.3$.

$$
X_i = L_i - \bar{L}, \qquad Y_i = W_i - \bar{W} \qquad (9.5)
$$

> **VD**: *bag*: $X = 3 - 6 = -3$, $Y = 223 - 105.3 = 117.7$; *scoundrel*: $X = 9 - 6 = 3$, $Y = 4 - 105.3 = -101.3$.

- **Hiểu nôm na**: dời gốc tọa độ về đúng **tâm của đám mây điểm** $(6;\ 105.3)$. Hình dạng đám điểm không đổi.
- Khi đó thay cho (9.1) có thể giả sử:

$$
Y = \alpha X \qquad (9.6)
$$

- Lý do: để (9.6) đúng cần $\sum Y_i = \alpha \sum X_i$; với dữ liệu đã quy tâm $\sum Y_i = 0$ và $\sum X_i = 0$ nên luôn thỏa.
- **Ý nghĩa**: đường khớp tốt nhất luôn đi qua tâm $(\bar{L}, \bar{W})$ ➔ $\beta = 0$, bài toán từ 2 ẩn chỉ còn **1 ẩn $\alpha$**.

### Scale Data (chia tỷ lệ dữ liệu)

- Vấn đề: các biến **khác nhau về đơn vị đo và độ lớn**.
  - Đơn vị: $L$ đo bằng chữ cái, $W$ bằng số từ ➔ khoảng cách trong (9.3) cộng lẫn (chữ cái)² với (từ)², không có ý nghĩa.
  - Độ lớn: $X \in [-4, 5]$ còn $Y \in [-101.3, 153.7]$ ➔ $Y$ chi phối gần như toàn bộ sai số.
  - Hệ quả: đổi đơn vị đo sẽ làm thay đổi đường khớp, dù dữ liệu không đổi.
- Cách giải quyết: chia mỗi biến cho một **giá trị đặc trưng (characteristic value)** $X_c, Y_c$:

$$
x_i = \frac{X_i}{X_c}, \qquad y_i = \frac{Y_i}{Y_c} \qquad (9.7)
$$

- Có nhiều cách chọn $X_c, Y_c$ (xem 9.2.3 Scaling Factors). Ở đây chọn **giá trị lớn nhất theo trị tuyệt đối** (chuẩn $L_\infty$):
  - $X_c = \max|X_i| = 5$ (từ *pretentious*: $X = 11 - 6 = 5$).
  - $Y_c = \max|Y_i| = 153.7$ (từ *solid*: $Y = 259 - 105.3 = 153.7$).

> **VD**: *bag*: $x = -3/5 = -0.6$; $y = 117.7/153.7 \approx 0.766$.

- **Ý nghĩa**: $x, y$ **không còn đơn vị**, nằm trong $[-1, 1]$ ➔ hai biến cùng thang đo, không biến nào lấn át biến nào.

---

## 3. Cơ Sở Toán Học (LaTeX)

### Tìm hệ số $\alpha$

- Sau center và scale, khớp đường $y = \alpha x$ với hàm sai số:

$$
E(\alpha) = \frac{1}{1+\alpha^2} \sum_{i=1}^{n} (\alpha x_i - y_i)^2 \qquad (9.8)
$$

- Lấy đạo hàm và cho bằng 0 ➔ $\alpha^2 + \lambda\alpha - 1 = 0$, với:

$$
\lambda = \frac{\sum (x_i^2 - y_i^2)}{\sum x_i y_i} \qquad (9.9)
$$

- **Biến đổi chi tiết**:
  1. Đặt $A = \sum x_i^2$, $B = \sum x_i y_i$, $C = \sum y_i^2$ ⇒ $E(\alpha) = \dfrac{A\alpha^2 - 2B\alpha + C}{1+\alpha^2}$.
  2. Cho tử số của đạo hàm bằng 0: $(2A\alpha - 2B)(1+\alpha^2) - (A\alpha^2 - 2B\alpha + C)\cdot 2\alpha = 0$.
  3. Rút gọn: $B\alpha^2 + (A - C)\alpha - B = 0$.
  4. Chia cho $B$: $\alpha^2 + \lambda\alpha - 1 = 0$ với $\lambda = (A - C)/B$ — đúng (9.9).
- Nghiệm:

$$
\alpha = \frac{1}{2}\left(-\lambda \pm \sqrt{\lambda^2 + 4}\right) \qquad (9.10)
$$

- Chọn dấu **+** nếu $\sum x_i y_i > 0$, dấu **−** nếu $\sum x_i y_i < 0$.
- **Hiểu nôm na**: tích hai nghiệm bằng $-1$ ➔ hai đường tương ứng **vuông góc**; một cho $E$ nhỏ nhất, một cho $E$ lớn nhất. Dấu của $\sum x_i y_i$ cho biết xu hướng dữ liệu ➔ chọn nghiệm cùng dấu.
- Điều kiện: $x$ và $y$ **không trực giao** ($x \cdot y = \sum x_i y_i \neq 0$), nếu không $\lambda$ không xác định.

> **VD** (thay số Bảng 9.1): $\sum x_i^2 = 6.00$; $\sum y_i^2 = 4.76$; $\sum x_i y_i = -3.31 < 0$ ➔ dấu −.  
> $\lambda = (6.00 - 4.76)/(-3.31) \approx -0.374$  
> $\alpha = \tfrac{1}{2}\left(0.374 - \sqrt{0.374^2 + 4}\right) \approx \mathbf{-0.830}$  
> Nghiệm còn lại $\approx 1.205 = -1/\alpha$ (đường vuông góc, bị loại).

### Kết quả theo biến ban đầu

$$
W = \bar{W} + m(L - \bar{L}) \qquad (9.11)
$$

- Hệ số góc $m = \alpha Y_c / X_c$.
- **Cách tính**: thay $x = (L - \bar{L})/X_c$, $y = (W - \bar{W})/Y_c$ vào $y = \alpha x$ ⇒ $W = \bar{W} + \alpha\dfrac{Y_c}{X_c}(L - \bar{L})$.

> **VD**: $m \approx -0.830 \times 153.7 / 5 \approx -25.5$ ➔ $W \approx 105.3 - 25.5(L - 6) \approx 258.4 - 25.5L$.  
> Từ 3 chữ cái: $W \approx 182$ từ; từ 10 chữ cái: $W \approx 3$ từ.

### Liên hệ với SVD

- Đường khớp cực tiểu (9.8) **cũng tìm được bằng SVD** của ma trận dữ liệu đã chuẩn hóa $P$ ($20 \times 2$, các hàng là $(x_i, y_i)$). Theo SVD (mục 4.5.2):

$$
P = U \Sigma V^T \qquad (9.12)
$$

- $V$: ma trận trực giao $2 \times 2$, các cột $v_i$ là **vectơ riêng trực chuẩn của $P^TP$**.
- $\Sigma$: ma trận $20 \times 2$ dạng đường chéo, chứa $\sigma_1, \sigma_2$; $\sigma_i = \sqrt{\lambda_i}$ với $\lambda_i$ là trị riêng của $P^TP$, $\lambda_1 \ge \lambda_2$.
- Với Bảng 9.1: $\sigma_1 = 2.96$, $\sigma_2 = 1.42$ và

$$
V = \begin{pmatrix} 0.7694 & -0.6388 \\ -0.6388 & -0.7694 \end{pmatrix}
$$

- **Hiểu nôm na**: các cột của $V$ là các **hướng** trong mặt phẳng $(x, y)$; $\sigma_i^2$ = tổng bình phương hình chiếu của dữ liệu lên $v_i$ ➔ đo dữ liệu **trải rộng bao nhiêu** theo hướng đó. $\sigma_1 \ge \sigma_2$ ➔ $v_1$ là hướng trải rộng nhất.

---

## 4. Kết Quả & Phân Tích

![Figure 9.1: Đường khớp tuyến tính giữa độ dài của từ và số từ trong định nghĩa (Sách Holmes, tr. 401)](fig-9-1.png)

- $m < 0$ ➔ **từ càng dài thì định nghĩa càng ngắn**; mỗi chữ cái thêm vào thì định nghĩa ngắn đi khoảng 25 từ.
- Đường thẳng đi qua tâm dữ liệu $(6;\ 105.3)$.
- Các điểm phân tán khá xa đường khớp ➔ đây là một **xu hướng**, không phải quan hệ chặt chẽ.

![Figure 9.2: Vectơ v1, v2 từ SVD, dữ liệu đã chuẩn hóa và đường khớp cực tiểu (9.8) (Sách Holmes, tr. 401)](04-ttkh/projects/repo/9-2-1/assets/fig-9-2.png)

- $v_1 = (0.7694;\ -0.6388)$: hệ số góc $-0.6388/0.7694 \approx \mathbf{-0.830 = \alpha}$ ➔ $v_1$ trùng hướng đường khớp.
- $v_2 = (-0.6388;\ -0.7694)$: hệ số góc $\approx 1.205 = -1/\alpha$ (đúng nghiệm bị loại) ➔ $v_2 \perp v_1$.
- Kiểm tra: $\sigma_1^2 + \sigma_2^2 \approx 8.76 + 2.02 = 10.78 \approx \sum x_i^2 + \sum y_i^2 = 10.76$ (sai khác do làm tròn) ➔ $v_1$ chứa phần lớn độ trải của dữ liệu.
- Lưu ý: Hình 9.2 vẽ $v_2$ ngược chiều (lên trên bên phải). Đổi dấu vectơ riêng vẫn là vectơ riêng trên cùng đường thẳng, nên cả hai đều đúng.

---

## 5. Kết Luận Ngắn

- Hồi quy trực giao cho đường khớp **không phụ thuộc việc chọn biến độc lập**; center + scale đưa bài toán về 1 ẩn $\alpha$, không đơn vị.
- Với Word Length: $\alpha \approx -0.830$, $W \approx 258.4 - 25.5L$ ➔ từ càng dài, định nghĩa càng ngắn.
- **Cột đầu tiên của $V$** trong SVD cho đúng đường khớp đó — điều này **không phải ngẫu nhiên** (xem 9.2.2).
