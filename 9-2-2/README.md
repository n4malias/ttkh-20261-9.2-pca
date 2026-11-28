# 9.2.2. Principal Component Decomposition

> **Phạm vi:** Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, mục 9.2.2.
>
> **Nội dung:** Chuẩn hóa dữ liệu, xấp xỉ tuyến tính, hàm sai số, bài toán cực tiểu hóa, liên hệ với SVD và Định lý 9.1, cùng ví dụ Word Length.

---

## 1. Chuẩn hóa dữ liệu (Normalization)

Xét tập dữ liệu có \(n\) quan sát và \(m\) thuộc tính. Quan sát thứ \(i\) được biểu diễn bởi vector hàng

\[
q_i=(q_{i1},q_{i2},\ldots,q_{im}), \qquad i=1,\ldots,n.
\]

Tập dữ liệu được biểu diễn bằng ma trận \(Q\in\mathbb{R}^{n\times m}\), trong đó hàng thứ \(i\) chứa các thuộc tính của quan sát thứ \(i\), còn cột thứ \(j\) chứa giá trị của thuộc tính \(j\) trên tất cả quan sát.

Trước khi áp dụng PCA, dữ liệu được chuẩn hóa theo hai bước.

### 1.1. Căn giữa theo cột (Centering)

Tính trung bình của thuộc tính thứ \(j\):

\[
\bar q_j=\frac{1}{n}\sum_{i=1}^{n}q_{ij}.
\]

Sau đó trừ trung bình cột khỏi từng phần tử:

\[
Q_{ij}=q_{ij}-\bar q_j.
\]

Trong đó, \(\bar q_j\) là giá trị trung bình của cột \(j\), còn \(Q_{ij}\) là độ lệch của quan sát \(i\) so với trung bình cột tương ứng.

**Ý nghĩa:** Nếu không căn giữa, hướng phương sai lớn nhất có thể bị chi phối bởi vị trí của cụm dữ liệu so với gốc tọa độ, thay vì chỉ phản ánh hướng phân tán của dữ liệu. Căn giữa đưa tâm dữ liệu về gốc tọa độ.

### 1.2. Chia tỷ lệ theo cột (Scaling)

Các thuộc tính có thể có thang đo hoặc đơn vị khác nhau. Vì vậy, sau khi căn giữa, chia từng cột cho một giá trị đặc trưng dương \(S_j\) được chọn cho cột đó:

\[
p_{ij}=\frac{Q_{ij}}{S_j}
      =\frac{q_{ij}-\bar q_j}{S_j},
\qquad S_j>0.
\]

Ma trận chuẩn hóa \(P\in\mathbb{R}^{n\times m}\) được tạo từ các phần tử \(p_{ij}\).

<figure>
  <img src="assets/table-9-2.png" alt="Ma trận dữ liệu gốc và ma trận dữ liệu đã chuẩn hóa">
  <figcaption><strong>Bảng 9.2.</strong> Ma trận dữ liệu gốc ở bên trái và ma trận đã chuẩn hóa ở bên phải (Holmes).</figcaption>
</figure>

Việc chia tỷ lệ giúp đưa các thuộc tính về thang đo có thể so sánh được, tránh trường hợp thuộc tính có trị số lớn lấn át các thuộc tính còn lại.

---

## 2. Xấp xỉ tuyến tính (Linear Approximation)

Mục tiêu của PCA là xấp xỉ tập các điểm dữ liệu chuẩn hóa \(p_i\) bằng cách tìm những hướng chính (principal directions) mà dữ liệu phân tán nhiều nhất.

Gọi \(v_1,v_2,\ldots,v_k\) là các vector chỉ phương đơn vị và \(\alpha_1,\alpha_2,\ldots,\alpha_k\) là các hệ số vô hướng biểu diễn tọa độ của điểm xấp xỉ theo những hướng này.

Các biểu thức (9.13)–(9.15) mô tả việc xấp xỉ trên không gian con có số chiều tăng dần.

### 2.1. Xấp xỉ một chiều — đường thẳng

\[
p_i\approx \alpha_1v_1.
\tag{9.13}
\]

Mọi điểm xấp xỉ nằm trên đường thẳng đi qua gốc tọa độ và có hướng \(v_1\).

### 2.2. Xấp xỉ hai chiều — mặt phẳng

\[
p_i\approx \alpha_1v_1+\alpha_2v_2.
\tag{9.14}
\]

Điểm xấp xỉ nằm trên mặt phẳng được sinh bởi hai vector trực giao \(v_1\) và \(v_2\).

### 2.3. Xấp xỉ \(k\) chiều — siêu phẳng (hyperplane)

\[
p_i\approx \sum_{j=1}^{k}\alpha_jv_j.
\tag{9.15}
\]

Trong không gian \(m\) chiều, không gian con \(k\) chiều đi qua gốc tọa độ được gọi là một siêu phẳng.

Có thể hình dung quá trình tìm các hướng: trước tiên chiếu dữ liệu theo hướng \(v_1\); tiếp theo xét phần dữ liệu trong không gian vuông góc với \(v_1\) để tìm hướng phân tán lớn tiếp theo là \(v_2\). Quá trình tiếp tục để tìm \(v_3,v_4,\ldots\).

### 2.4. Điều kiện ràng buộc của các vector

Các vector hướng phải thỏa mãn:

- **Độ dài đơn vị (unit length):**

\[
\|v_j\|_2=1.
\]

Điều kiện này giúp hệ số chiếu phản ánh độ lớn theo hướng đang xét mà không phụ thuộc vào độ dài của chính vector hướng.

- **Trực giao đôi một (mutually orthogonal):**

\[
v_i^Tv_j=0,\qquad i\ne j.
\]

Các trục mới vuông góc nhau, do đó các hướng thành phần không chồng lấn về mặt hình học.

---

## 3. Hàm sai số (Error Function)

### 3.1. Sai số xấp xỉ một chiều

Xét điểm dữ liệu chuẩn hóa \(p_i\) và đường thẳng đi qua gốc tọa độ theo vector đơn vị \(v_1\). Một điểm bất kỳ trên đường thẳng có dạng \(\alpha_1v_1\).

Khoảng cách bình phương từ \(p_i\) đến điểm này là

\[
\|\,\alpha_1v_1-p_i\,\|_2^2.
\]

Khoảng cách vuông góc ngắn nhất đạt được khi tối ưu theo \(\alpha_1\). Do \(\|v_1\|_2=1\), hệ số chiếu tối ưu là

\[
\alpha_1=p_i^Tv_1.
\]

Vì vậy, khoảng cách bình phương từ \(p_i\) đến đường thẳng là

\[
d_i^2
=\|p_i\|_2^2-(p_i^Tv_1)^2.
\]

Tổng bình phương sai số một chiều:

\[
E_1(v_1)
=\sum_{i=1}^{n}d_i^2
=\sum_{i=1}^{n}
\left[\|p_i\|_2^2-(p_i^Tv_1)^2\right].
\]

Có thể viết lại:

\[
E_1(v_1)
=\sum_{i=1}^{n}\|p_i\|_2^2
-\sum_{i=1}^{n}(p_i^Tv_1)^2.
\]

Số hạng thứ nhất không phụ thuộc vào \(v_1\). Vì vậy, cực tiểu hóa \(E_1\) tương đương với cực đại hóa tổng bình phương độ dài các hình chiếu lên \(v_1\), tức là cực đại hóa phương sai theo hướng chiếu.

### 3.2. Sai số xấp xỉ hai chiều

Với hai vector đơn vị trực giao \(v_1,v_2\), hình chiếu của \(p_i\) lên mặt phẳng được sinh bởi chúng là

\[
(p_i^Tv_1)v_1+(p_i^Tv_2)v_2.
\]

Do hai vector trực giao và có độ dài đơn vị, khoảng cách bình phương từ điểm dữ liệu đến mặt phẳng là

\[
d_i^2
=\|p_i\|_2^2-(p_i^Tv_1)^2-(p_i^Tv_2)^2.
\]

Tổng bình phương sai số hai chiều:

\[
E_2(v_1,v_2)
=\sum_{i=1}^{n}
\left[
\|p_i\|_2^2
-(p_i^Tv_1)^2
-(p_i^Tv_2)^2
\right].
\]

Khi tăng số chiều của không gian xấp xỉ, sai số tối thiểu không tăng. Đặc biệt:

\[
E_2\le E_1.
\]

<figure>
  <img src="assets/fig-9-2-2-pca-geometry.png" alt="Minh họa hình học xấp xỉ PCA từ không gian ba chiều xuống không gian hai chiều">
  <figcaption><strong>Hình minh họa.</strong> Dữ liệu trong không gian ba chiều và hình chiếu của chúng trên không gian có số chiều thấp hơn. Hướng \(v_1\) là hướng chính thứ nhất; sau đó xét hướng vuông góc để tìm \(v_2\).</figcaption>
</figure>

Hình minh họa cho thấy việc chuyển từ xấp xỉ một chiều sang hai chiều bổ sung thêm một hướng để biểu diễn dữ liệu, nhờ đó giảm hoặc giữ nguyên sai số bình phương tối thiểu.

---

## 4. Bài toán cực tiểu hóa (Minimization)

Mục tiêu là tìm các vector \(v_j\) thỏa mãn điều kiện độ dài đơn vị và trực giao, sao cho hàm sai số đạt giá trị nhỏ nhất.

### 4.1. Nhân tử Lagrange và phương trình trị riêng

Với trường hợp một chiều, xét hàm Lagrange:

\[
F(v_1,\lambda_1)
=E_1(v_1)+\lambda_1(v_1^Tv_1-1).
\]

Lấy đạo hàm theo \(v_1\) và cho bằng vector không, điều kiện tối ưu dẫn đến

\[
(P^TP)v_1=\lambda_1v_1.
\]

Tương tự, các hướng chính thỏa mãn bài toán trị riêng của ma trận \(P^TP\):

\[
(P^TP)v_j=\lambda_jv_j.
\]

Như vậy, các vector hướng \(v_j\) là các vector riêng của \(P^TP\), còn \(\lambda_j\) là các trị riêng tương ứng.

Mặt khác,

\[
\sum_{i=1}^{n}(p_i^Tv_j)^2
=v_j^T P^TPv_j
=\lambda_j,
\]

với \(\|v_j\|_2=1\).

### 4.2. Chọn trị riêng lớn nhất

Tổng \(\sum_i\|p_i\|_2^2\) là hằng số. Do đó, để \(E_1\) nhỏ nhất, cần cực đại hóa \(\lambda_1\), tức chọn vector riêng ứng với trị riêng lớn nhất.

Với xấp xỉ hai chiều, cần chọn hai vector riêng trực giao ứng với hai trị riêng lớn nhất. Tổng quát, xấp xỉ \(k\) chiều đạt sai số nhỏ nhất khi chọn \(k\) vector riêng ứng với \(k\) trị riêng lớn nhất.

---

## 5. Liên hệ với SVD và Định lý 9.1

Trong tính toán thực tế, thay vì giải tường minh bài toán trị riêng, ta sử dụng phân rã giá trị suy biến (Singular Value Decomposition — SVD) của ma trận chuẩn hóa \(P\):

\[
P=U\Sigma V^T.
\]

Trong đó:

- \(U\) và \(V\) là các ma trận trực giao (với kích thước phù hợp).
- Các cột của \(V\) là các vector riêng trực chuẩn của \(P^TP\).
- Các giá trị suy biến \(\sigma_1,\sigma_2,\ldots\) nằm trên đường chéo của \(\Sigma\), được sắp xếp theo thứ tự giảm dần:

\[
\sigma_1\ge \sigma_2\ge\cdots\ge 0.
\]

Giá trị suy biến liên hệ với trị riêng của \(P^TP\) theo công thức:

\[
\lambda_j=\sigma_j^2.
\]

Do đó, sắp xếp các giá trị suy biến giảm dần cũng tương đương với sắp xếp các trị riêng giảm dần.

### Định lý 9.1 — Principal Component Decomposition

Định lý 9.1 tổng quát hóa kết quả cho xấp xỉ bậc \(k\). Với ma trận dữ liệu \(P\) khác ma trận không, ta chọn \(k\) cột đầu tiên của \(V\) làm các hướng xấp xỉ:

\[
v_1,v_2,\ldots,v_k.
\]

Khi đó, xấp xỉ tuyến tính trên không gian con sinh bởi \(k\) vector này đạt sai số bình phương tối thiểu trong các không gian con \(k\) chiều.

Các cột của \(V\) được gọi là **Principal Components (thành phần chính)**. Những thành phần đầu tiên tương ứng với các trị riêng, hay giá trị suy biến, lớn nhất và giữ lại phần biến thiên lớn nhất của dữ liệu.

---

## 6. Ví dụ: Word Length

Ví dụ xét tập dữ liệu từ vựng với bốn biến gốc:

1. \(L\): độ dài từ (số chữ cái).
2. \(W\): số từ bắt đầu bằng chữ cái đó trong từ điển.
3. \(1908\): tỷ lệ phần trăm xuất hiện của từ trong sách báo năm 1908.
4. \(2008\): tỷ lệ phần trăm xuất hiện của từ trong sách báo năm 2008.

<figure>
  <img src="assets/table-9-1.png" alt="Bảng dữ liệu ví dụ Word Length">
  <figcaption><strong>Bảng dữ liệu ví dụ.</strong> Các từ vựng, bốn biến gốc và các thành phần sau chuẩn hóa.</figcaption>
</figure>

### 6.1. Chuẩn hóa dữ liệu ví dụ

Để tạo bốn cột chuẩn hóa, trừ trung bình của từng cột rồi chia cho giá trị tuyệt đối lớn nhất của cột đã căn giữa:

\[
p_{ij}=\frac{q_{ij}-\bar q_j}{S_j}.
\]

Trong đó \(S_j\) được chọn là độ lệch tuyệt đối lớn nhất của cột \(j\) so với trung bình cột đó.

Đối với cột độ dài từ \(L\), ví dụ có trung bình cột bằng \(6\):

- Giá trị nhỏ nhất là \(2\) (các từ “if”, “by”), có độ lệch tuyệt đối \(|2-6|=4\).
- Giá trị lớn nhất là \(11\) (từ “pretentious”), có độ lệch tuyệt đối \(|11-6|=5\).

Vì vậy, hệ số tỷ lệ của cột này là \(S_L=5\). Các cột còn lại được xử lý tương tự.

Sau khi chuẩn hóa, thực hiện SVD trên \(P\) để thu được ma trận trực giao \(V\), chứa bốn vector thành phần chính ở bốn cột:

\[
V=
\begin{pmatrix}
 0.7712& 0.3621& 0.5236& 0.0031\\
-0.6169& 0.6279& 0.4744& 0.0082\\
-0.1086&-0.4895& 0.4914& 0.7100\\
-0.1134&-0.4848& 0.5064&-0.7041
\end{pmatrix}.
\]

### 6.2. Trường hợp 1: Xấp xỉ bậc một

Biết một biến và dự đoán ba biến còn lại. Ta giả định các điểm dữ liệu chuẩn hóa nằm trên đường thẳng sinh bởi cột đầu tiên của \(V\):

\[
p\approx \alpha_1v_1.
\]

Xét từ “anything”, có độ dài \(8\) chữ cái. Với biến độ dài từ đã biết, chuẩn hóa biến này để thu được \(p_1\), rồi dùng thành phần tương ứng trong vector riêng thứ nhất để xác định hệ số \(\alpha_1\). Theo phép tính trong ví dụ:

\[
\alpha_1=0.5187.
\]

Từ đó, ước lượng các tọa độ chuẩn hóa còn lại bằng

\[
p_j\approx \alpha_1v_{j1}.
\]

Cuối cùng, đổi các giá trị chuẩn hóa về đơn vị ban đầu bằng công thức đảo:

\[
q_{ij}=\bar q_j+S_jp_{ij}.
\]

### 6.3. Trường hợp 2: Xấp xỉ bậc hai

Biết hai biến và dự đoán hai biến còn lại. Khi đó, ta dùng mặt phẳng sinh bởi hai cột đầu tiên của \(V\):

\[
p\approx \alpha_1v_1+\alpha_2v_2.
\]

Với từ “anything”, đề bài cho biến độ dài từ và giá trị \(q_3=0.0154\%\). Chuẩn hóa các biến đã biết, sau đó lập hệ hai phương trình tuyến tính từ hàng 1 và hàng 3 của biểu thức xấp xỉ:

\[
p_1=\alpha_1v_{11}+\alpha_2v_{12},
\]

\[
p_3=\alpha_1v_{31}+\alpha_2v_{32}.
\]

Thay các hệ số của hai vector thành phần chính và các giá trị đã biết vào hệ trên:

\[
\begin{cases}
0.7712\alpha_1+0.3621\alpha_2=0.4,\\
-0.1086\alpha_1-0.4895\alpha_2=0.0212.
\end{cases}
\]

Giải hệ để tìm \(\alpha_1,\alpha_2\). Sau đó thay các hệ số này vào các hàng tương ứng để tính \(p_2,p_4\), rồi đổi ngược về đơn vị gốc:

\[
q_{ij}=\bar q_j+S_jp_{ij}.
\]

Ví dụ minh họa tính đối xứng giữa các biến: không nhất thiết phải cố định trước biến đầu vào và biến đầu ra như trong hồi quy thông thường. Có thể chọn các biến đã biết để lập hệ phương trình và suy ra các biến còn lại, miễn là hệ phương trình không suy biến. Nếu hệ suy biến thì cần chọn một tập biến đã biết khác.

---

## 7. Kết luận

Principal Component Decomposition tìm một hệ các hướng trực giao để biểu diễn dữ liệu trong không gian có số chiều thấp hơn. Quy trình trong mục 9.2.2 gồm:

1. Căn giữa và chia tỷ lệ dữ liệu theo từng cột.
2. Xây dựng bài toán xấp xỉ tuyến tính trên các không gian con.
3. Xác định sai số bình phương và tìm các hướng làm sai số nhỏ nhất.
4. Chuyển bài toán tối ưu thành bài toán trị riêng của \(P^TP\).
5. Sử dụng SVD để tìm các thành phần chính; chọn \(k\) vector đầu tiên để xấp xỉ dữ liệu bậc \(k\).

Kết quả cho thấy PCA giữ lại các hướng có mức biến thiên lớn nhất, đồng thời giảm số chiều biểu diễn dữ liệu với sai số xấp xỉ nhỏ nhất theo tiêu chuẩn bình phương tối thiểu.
