# 9.2.4. Application: Crime Data

> **Phạm vi**: Sách *Mark H. Holmes — Introduction to Scientific Computing and Data Analysis*, Mục 9.2.4 (trang 410–414) và Hình 9.7 (trang 417).  
> **Dữ liệu**: Thống kê năm 2009 của U.S. Census Bureau cho **105 thành phố lớn nhất Hoa Kỳ** với **8 biến**: *Population, Murder, Rape, Robbery, Assault, Burglary, Larceny, Vehicle Theft*.

---

## 1. Thiết Lập Thí Nghiệm (Train / Test Split & Chuẩn Hóa)

![Table 9.4: Dữ liệu tội phạm 105 thành phố lớn nhất nước Mỹ năm 2009 (Sách Holmes, tr. 411)](table-9-4.png)

- Chia **105 thành phố** trong **Table 9.4** thành 2 tập xen kẽ theo hàng:
  - **Training set (53 thành phố — hàng lẻ)**: Tính giá trị trung bình $\bar{q}_j$, hệ số co giãn $S_j$, và khai triển **SVD (Singular Value Decomposition)** để tìm các thành phần chính $V$.
  - **Testing set (52 thành phố — hàng chẵn)**: Chuẩn hóa bằng **chính các chỉ số $\bar{q}_j, S_j$ của tập Training** (tránh rò rỉ dữ liệu — *data leakage*), sau đó kiểm tra mô hình dự đoán chính xác đến đâu.
- Phương pháp co giãn sử dụng: **2-norm scaling** $\left(S_j = \frac{1}{\sqrt{n}}\|c_j\|_2\right)$.

```mermaid
flowchart LR
    D["105 Thành phố x 8 Biến<br/>(Table 9.4)"] --> TR["Tập Train (53 hàng lẻ)"]
    D --> TE["Tập Test (52 hàng chẵn)"]
    TR --> NORM["Tính q̄_j, S_j (2-norm)<br/>Chuẩn hóa thành P_train"]
    NORM --> SVD["SVD: P_train = U Σ Vᵀ<br/>Lấy σ₁..σ₈ và V"]
    TE --> NORM_TE["Chuẩn hóa P_test<br/>bằng q̄_j, S_j của Train"]
    SVD --> PRED["Bài toán 1-D (k=1) & 7-D (k=7)"]
    NORM_TE --> PRED
```

---

## 2. Phân Tích Phổ Giá Trị Kỳ Dị & Chọn Số Thành Phần $k$

Kết quả khai triển SVD trên tập Training (sách Holmes, tr. 410) cho phổ 8 giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_8$ (với $\sigma_1 = 18.80$, $\sigma_2 = 5.42$, $\sigma_3 = 4.28, \dots$ và trung bình $\bar{\sigma} \approx 4.42$).

Xét **3 tiêu chuẩn** chọn số thành phần chính $k$:
1. **Tiêu chuẩn Guttman–Kaiser** (chọn $\sigma_j > \bar{\sigma}$): Chỉ có $\sigma_1, \sigma_2 > 4.42 \implies$ **chọn $k = 2$**.
2. **Kiểm định Scree (Scree Test)** (tìm điểm khuỷu tay — *elbow*): Đường cong giảm dốc từ $k=1$ xuống $k=2$ rồi thoải dần $\implies$ **chọn $k = 2$**.
3. **Ngưỡng sai số tương đối $R(k) < \text{tol}$**:
   - Với $\text{tol} = 0.2 \implies$ **chọn $k = 1$** ($R(1) \approx 0.15$).
   - Với $\text{tol} = 0.1 \implies$ **chọn $k = 2$** ($R(2) \approx 0.08$).

![Figure 9.7: Phổ giá trị kỳ dị và sai số tương đối R(k) trên Crime Data (Sách Holmes, tr. 417)](04-ttkh/projects/repo/9-2-4/assets/fig-9-7.png)

---

## 3. Bài Toán 1 ($k = 1$): Dùng Murder Dự Đoán 7 Biến Còn Lại

Với $k = 1$, mô hình xấp xỉ dữ liệu trên một đường thẳng $p = \alpha v_1$, trong đó vector thành phần chính thứ nhất $v_1$ (tr. 410) là:

$$
v_1 = \begin{pmatrix}
-0.2116 \\
-0.2961 \\
-0.3616 \\
-0.4760 \\
-0.3101 \\
-0.3915 \\
-0.3878 \\
-0.3323
\end{pmatrix}
$$

- Khi biết tỉ lệ **Murder** (biến thứ 2: $p_2$), từ $p_2 = \alpha v_{21}$ suy ra $\alpha = \dfrac{p_2}{v_{21}}$, từ đó tính được 7 biến còn lại:

$$
p_i = \frac{v_{i1}}{v_{21}}\, p_2 \qquad (i = 1, 3, \dots, 8)
$$

![Figure 9.4: Dùng Murder dự đoán Assault, Population, Robbery và Vehicle Theft trên tập Test (Sách Holmes, tr. 412)](fig-9-4.png)

**Nhận xét kết quả**:
- Từ tỷ lệ *Murder*, mô hình dự đoán **khá chính xác *Assault*** và **tương đối tốt cho *Population*** (các điểm tập Test bám sát đường thẳng Train).
- Dự đoán **kém hơn cho *Vehicle Theft* hay *Robbery*** do độ phân tán (*scatter*) của dữ liệu Test lớn hơn.

---

## 4. Bài Toán 2 ($k = 7$): Biết 7 Biến Dự Đoán Biến Còn Lại

Với $k = 7$, mô hình sử dụng 7 thành phần chính đầu tiên để biểu diễn vector $p \in \mathbb{R}^8$:

$$
\begin{pmatrix}
p_1 \\
p_2 \\
\vdots \\
p_8
\end{pmatrix}
=
\begin{pmatrix}
v_{11} & v_{12} & \cdots & v_{17} \\
v_{21} & v_{22} & \cdots & v_{27} \\
\vdots & \vdots & \ddots & \vdots \\
v_{81} & v_{82} & \cdots & v_{87}
\end{pmatrix}
\begin{pmatrix}
\alpha_1 \\
\alpha_2 \\
\vdots \\
\alpha_7
\end{pmatrix}
\tag{9.22}
$$

Giả sử đã biết 7 biến $(p_2, p_3, \dots, p_8)$ và cần dự đoán biến còn lại $p_1$:

- **Bước 1**: Giải hệ phương trình $7 \times 7$ từ 7 hàng cuối của `(9.22)` để xác định $\alpha_1, \alpha_2, \dots, \alpha_7$:

$$
\begin{pmatrix}
p_2 \\
p_3 \\
\vdots \\
p_8
\end{pmatrix}
=
\begin{pmatrix}
v_{21} & v_{22} & \cdots & v_{27} \\
v_{31} & v_{32} & \cdots & v_{37} \\
\vdots & \vdots & \ddots & \vdots \\
v_{81} & v_{82} & \cdots & v_{87}
\end{pmatrix}
\begin{pmatrix}
\alpha_1 \\
\alpha_2 \\
\vdots \\
\alpha_7
\end{pmatrix}
$$

- **Bước 2**: Thay $\alpha_1, \dots, \alpha_7$ vào hàng đầu tiên của `(9.22)` để tính $p_1$:

$$
p_1 = a_2 p_2 + a_3 p_3 + \cdots + a_8 p_8 \tag{9.23}
$$

![Figure 9.5: So sánh giá trị Test và giá trị dự đoán cho Vehicle Theft và Murder với k = 7 (Sách Holmes, tr. 413)](fig-9-5.png)

**Kết quả**:
- **Vehicle Theft**: Các điểm dữ liệu Test **bám sát đường thẳng $y = x$** $\implies$ **có thể dự đoán chính xác** từ 7 biến còn lại.
- **Murder**: Các điểm dữ liệu Test **phân tán hỗn loạn, lệch xa đường $y = x$** $\implies$ **không thể dự đoán chính xác** từ 7 biến còn lại.
