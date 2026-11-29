# 9.2.5. Geometric Interpretation — Diễn Giải Hình Học Của PCA

> **Phạm vi**: Sách *Mark H. Holmes — Introduction to Scientific Computing and Data Analysis*, Mục 9.2.5 (bắt đầu từ tr. 414, Hình 9.6).  
> **Người phụ trách**: `<Điền tên thành viên>`

---

## 1. Bối Cảnh & Mục Tiêu

Các mục 9.2.2–9.2.4 đã cho ta công thức (SVD của ma trận chuẩn hóa) và một ứng dụng thực tế (dữ liệu tội phạm). Mục 9.2.5 trả lời câu hỏi mà công thức chưa trả lời: **phép biến đổi đó trông như thế nào trong không gian?**

Mục tiêu của phần này gồm ba việc:

1. **Hình dung** dữ liệu $m$ chiều như một đám mây điểm, và PCA như phép quay hệ trục sao cho các trục mới trùng với các hướng dài nhất của đám mây.
2. **Đo được cái mất đi** khi bỏ bớt trục: đó chính là bình phương khoảng cách vuông góc từ mỗi điểm tới không gian con được giữ lại.
3. **Biết khi nào không nên tin vào hình**: dữ liệu ít điểm, các giá trị kỳ dị xấp xỉ nhau, hay đám mây không có dạng ellipsoid.

Ba hình dưới đây là bộ khung trực quan của toàn mục: trường hợp 2 biến, trường hợp 3 biến bị chiếu xuống 2 chiều, và trường hợp 3 biến với đầy đủ ba trục chính.

![Figure 9.2: Các vector riêng $v_1, v_2$ thu được từ SVD, cùng dữ liệu chuẩn hóa của Bảng 9.1 và đường fit tuyến tính (đỏ) cực tiểu hóa (9.8) (Sách Holmes)](assets/fig-9-2.png)

---

## 2. Quy Trình Đọc Hình Học

```mermaid
flowchart LR
    A["Dữ liệu gốc Q (n × m)"] --> B["Quy tâm và co giãn<br/>p_ij = (q_ij - q̄_j) / S_j"]
    B --> C["SVD: P = U Σ Vᵀ"]
    C --> D["Hệ trục mới: cột của V<br/>(v₁, ..., v_m trực giao)"]
    D --> E["Tọa độ mới α = P V<br/>α_ij = p_iᵀ v_j"]
    E --> F["Đọc ellipsoid:<br/>nửa trục σ_j / √n"]
    F --> G["Chọn k trục dài nhất<br/>(xem mục 9.2.6)"]
```

Điểm mấu chốt: bước "SVD" không tạo ra thông tin mới, nó chỉ **đổi hệ tọa độ**. Toàn bộ nội dung của mục 9.2.5 nằm ở việc đọc đúng hệ tọa độ mới đó.

---

## 3. Cơ Sở Toán Học

### 3.1. Xấp xỉ bậc $k$ và tọa độ trong hệ trục mới

Với dữ liệu đã chuẩn hóa $P \in \mathbb{R}^{n \times m}$ và các cột trực chuẩn $v_1, \dots, v_k$ của $V$, mỗi điểm dữ liệu được xấp xỉ bằng

$$
p_i \approx \alpha_{i1} v_1 + \alpha_{i2} v_2 + \cdots + \alpha_{ik} v_k
\tag{9.15}
$$

Trong đó hệ số chính là **hình chiếu vuông góc** của $p_i$ lên trục $v_j$:

$$
\alpha_{ij} = p_i^T v_j .
$$

Với $k = 1$ và $k = 2$ ta có hai trường hợp riêng đã gặp ở mục 9.2.2:

$$
p_i \approx \alpha_{i1} v_1 \tag{9.13}
$$

$$
p_i \approx \alpha_{i1} v_1 + \alpha_{i2} v_2 \tag{9.14}
$$

Viết cho toàn bộ ma trận, phép đổi hệ trục là

$$
P = U \Sigma V^T ,
\qquad
\alpha = P V = U \Sigma ,
$$

tức là điểm thứ $i$ trong hệ trục mới có tọa độ $\alpha_i = (\alpha_{i1}, \dots, \alpha_{im})$. Vì $V$ là ma trận trực giao ($V^T V = I$), phép biến đổi này là một **phép quay (kèm phản xạ)**, bảo toàn độ dài và góc:

$$
\|p_i\|_2 = \|\alpha_i\|_2 .
$$

Hệ quả: **quay trục không làm mất thông tin**. Thông tin chỉ mất khi ta *bỏ* các tọa độ $\alpha_{i,k+1}, \dots, \alpha_{im}$.

### 3.2. Sai số của phép chiếu là khoảng cách vuông góc

Khoảng cách bình phương từ $p_i$ tới không gian con $k$ chiều là phần còn lại sau khi trừ các hình chiếu:

$$
d_i^2 = \|p_i\|_2^2 - \sum_{j=1}^{k} \left(p_i^T v_j\right)^2 .
$$

Cộng trên toàn bộ $n$ điểm và dùng $\sum_i (p_i^T v_j)^2 = \sigma_j^2$:

$$
E_k = \sum_{i=1}^{n} \|p_i\|_2^2 - \sum_{j=1}^{k} \sigma_j^2 .
$$

Đây là nội dung hình học của mục 9.2.6: sai số xấp xỉ đúng bằng **tổng bình phương các khoảng cách vuông góc** tới không gian con, và nó không bao giờ tăng khi thêm trục ($E_{k+1} \le E_k$).

### 3.3. Đám mây dữ liệu là một ellipsoid

Trong hệ trục mới, phương sai của tọa độ thứ $j$ là

$$
\operatorname{Var}(\alpha_{\cdot j}) = \frac{\sigma_j^2}{n},
$$

nên đám mây dữ liệu trong hệ trục $v_1, \dots, v_m$ là một **ellipsoid có các nửa trục** $\sigma_j / \sqrt{n}$, xếp theo thứ tự giảm dần. PCA vì thế có thể phát biểu gọn: *quay hệ trục cho trùng với các bán trục của ellipsoid dữ liệu*. Trục dài nhất $v_1$ là hướng biến thiên mạnh nhất; trục ngắn nhất là hướng gần như không đổi.

### 3.4. Suy giảm hạng do quy tâm

Phép quy tâm tạo ra ràng buộc tuyến tính $\sum_{i=1}^{n} p_i = 0$, tức là $n$ điểm dữ liệu bị ép vào một siêu phẳng $(n-1)$ chiều đi qua gốc. Do đó

$$
\operatorname{rank}(P) \le \min(n-1,\, m).
$$

Hệ quả: nếu $n \le m$ thì chắc chắn $\operatorname{rank}(P) < m$ và **ít nhất $m - n + 1$ giá trị kỳ dị cuối cùng bằng 0**. Cụ thể: 2 điểm bất kỳ trong $\mathbb{R}^2$ sau quy tâm luôn thẳng hàng ($\sigma_2 = 0$), 3 điểm bất kỳ trong $\mathbb{R}^3$ luôn đồng phẳng ($\sigma_3 = 0$). Khi đó sai số chiếu bằng 0 một cách **giả tạo**, không phản ánh cấu trúc thật của dữ liệu.

---

## 4. Đọc Ba Hình Của Mục

### 4.1. Trường hợp hai biến (Figure 9.2)

Hai trục $v_1$ và $v_2$ vuông góc nhau, $v_1$ chạy dọc theo hướng dài của đám điểm. Đường đỏ là xấp xỉ bậc một thu được khi cực tiểu hóa (9.8): nó là hình chiếu của dữ liệu lên trục $v_1$.

- Hình chiếu lên $v_1$ cho ta xấp xỉ tốt nhất một chiều.
- Phần dư chính là khoảng cách vuông góc tới đường đỏ, và được "đo" bằng trục $v_2$.

### 4.2. Trường hợp ba biến chiếu xuống hai chiều (Figure 9.3)

![Figure 9.3: (Trên) dữ liệu 3 biến và đường xấp xỉ tuyến tính màu đỏ; (dưới) dữ liệu được chiếu lên mặt phẳng vuông góc với đường đỏ (Sách Holmes, tr. 404)](assets/fig-9-3.png)

Hình trên cho thấy đám mây 3D bị "dẹt" theo một hướng. Hình dưới là kết quả của việc chiếu dữ liệu lên mặt phẳng vuông góc với đường đỏ: phần còn lại sau khi bỏ hướng $v_1$ vẫn có cấu trúc rõ ràng, cho thấy cần thêm trục thứ hai để mô tả dữ liệu.

Điểm cần đọc đúng: **chiếu xuống 2D không phải là "chụp ảnh" dữ liệu 3D, mà là bỏ đúng một tọa độ trong hệ trục mới.** Vì trục bị bỏ là trục ngắn, lượng thông tin mất đi nhỏ.

### 4.3. Ba trục chính trong không gian ba chiều (Figure 9.6)

![Figure 9.6: Cùng bộ dữ liệu như Hình 9.3, nhưng có thêm ba vector trực giao xác định bằng PCA (Sách Holmes, tr. 414)](assets/fig-9-6.png)

Ba vector màu tím là $v_1, v_2, v_3$; độ dài của chúng tỉ lệ với $\sigma_1, \sigma_2, \sigma_3$. Hình này là bản "đầy đủ" của Figure 9.3: thay vì chỉ một đường, ta thấy cả ba bán trục của ellipsoid dữ liệu.

Cách đọc: trục dài nhất $v_1$ chỉ hướng biến thiên mạnh nhất; nếu $\sigma_3$ rất nhỏ so với $\sigma_1$, đám mây gần như phẳng và có thể bỏ trục $v_3$ mà gần như không mất gì.

---

## 5. Ba Biến Chứng Khi Đọc Hình Học

### 5.1. Phép co giãn (scaling) quyết định hình dạng ellipsoid

Ellipsoid ở mục 3.3 chỉ có ý nghĩa khi các cột đã được đưa về cùng thang đo. Nếu không co giãn, biến có đơn vị lớn sẽ kéo dài ellipsoid theo trục của nó và chi phối $v_1$ — hình học khi đó phản ánh **đơn vị đo**, không phản ánh cấu trúc dữ liệu.

Chi tiết các lựa chọn $S_j$ đã trình bày ở mục 9.2.3. Về mặt đọc hình, cần lưu ý hai tác dụng ngược nhau:

- **$L_\infty$ và Range scaling** bị chi phối bởi điểm xa nhất; một ngoại lai đơn lẻ (như từ *"if"* trong ví dụ Word Length) sẽ nén toàn bộ phần còn lại của đám mây vào giữa.
- **Autoscaling (z-score)** cân bằng phương sai nhưng có thể **khuếch đại nhiễu đo** ở những cột vốn có phương sai nhỏ.

### 5.2. Suy biến: khi $\sigma_k \approx \sigma_{k+1}$

Nếu hai giá trị kỳ dị xấp xỉ nhau, ellipsoid có hai bán trục gần bằng nhau và **hướng của từng trục không xác định được**: mọi phép quay trong mặt phẳng $\operatorname{span}(v_k, v_{k+1})$ đều cho cùng một sai số $E_k$, nên $v_k$ và $v_{k+1}$ có thể bị tráo cho nhau chỉ vì nhiễu.

Cách đọc đúng: khi đó **không diễn giải riêng từng trục**, mà gộp cả không gian con do chúng sinh ra và chỉ nói về "mặt phẳng chính thứ $k$". Trường hợp cực đoan $\sigma_1 = \cdots = \sigma_m$ là ellipsoid cầu: PCA không còn hướng nào để ưu tiên.

### 5.3. Kích thước mẫu $n$ và "quy tắc 10 lần"

#### Điều kiện đại số tối thiểu

Như mục 3.4, cần $m < n$ để tránh suy giảm hạng do quy tâm. Điều kiện này chỉ đảm bảo bài toán **có nghiệm**, không đảm bảo nghiệm **đáng tin**.

#### Trực giác hình học

Để xác định chắc chắn hướng của ellipsoid, số điểm phải nhiều hơn hẳn số chiều. Với $m = 2$, Holmes đặt câu hỏi: trên mặt phẳng cần bao nhiêu điểm để tin vào hướng trục chính? Ba điểm là quá ít. Nếu tạm coi 20 điểm là đủ cho $m = 2$, phép ngoại suy tuyến tính cho $m$ biến dẫn tới quy tắc ngón tay cái

$$
n \ge 10m ,
$$

gọi là **"quy tắc 10 lần"** (*rule of 10*).

#### Kiểm chứng bằng mô phỏng Monte Carlo

Mô phỏng trên dữ liệu chuẩn nhiều biến, đo góc lệch $\angle(\hat{v}_1, v_1)$ giữa trục chính ước lượng và trục thật, với đám mây 2D có tỉ lệ hai bán trục $2{:}1$ ($\lambda_1 = 4$, $\lambda_2 = 1$):

| Số điểm $n$ | Tỉ lệ $n/m$ | Sai số góc trung bình | Tỉ lệ mẫu lệch $> 15°$ |
| :-: | :-: | :--- | :--- |
| 3 | 1.5 | $25.60°$ | 57.4% |
| 10 | 5 | $12.27°$ | — |
| 20 | 10 | $7.34°$ (bách phân vị 95: $19.08°$) | 10.5% |
| 40 | 20 | $5.05°$ | — |

![Kiểm chứng Monte Carlo: sai số góc hướng trục chính giảm theo tỉ lệ n/m (m = 2)](assets/fig-9-2-5-mc-angle.png)

Ngay tại mốc $n = 10m$, vẫn còn khoảng $10.5\%$ số mẫu lệch quá $15°$ — nghĩa là quy tắc 10 lần là **mốc tham chiếu**, không phải bảo đảm.

Khi mở rộng sang $m = 5, 10, 20$ chiều (với $\lambda_1 = 4$, $\lambda_2 = 2$, các trị riêng còn lại bằng 1):

| Tỉ lệ $n/m$ | Sai số góc trung bình |
| :--- | :--- |
| 10:1 | $12.64°$ – $14.75°$ |
| 20:1 | $8.92°$ – $9.83°$ |

![Sai số hướng trục chính theo số chiều m, so sánh n = 10m và n = 20m](assets/fig-9-2-5-mc-dims.png)

Hai nhận xét:

- Với cùng một tỉ lệ $n/m$, **số chiều càng lớn thì hướng trục chính càng bất định**. Quy tắc $10m$ vì vậy không bảo đảm cùng một độ chính xác ở các số chiều khác nhau.
- Hai thí nghiệm trên dùng hai thiết lập trị riêng khác nhau (ví dụ 2D dùng $\lambda_2 = 1$, phần $m \ge 5$ dùng $\lambda_2 = 2$), nên **không nên đặt cạnh nhau như một dãy số liên tục**. Nếu dùng cùng thiết lập $\lambda = (4, 2, 1, \dots)$ cho $m = 2$, sai số tại $n = 10m$ là khoảng $16.3°$ thay vì $7.34°$.

#### Holmes áp dụng trực giác này nhất quán

- Mục 9.2.2: bảng dữ liệu từ có $n = 20$, $m = 4$ (tỉ lệ 5:1) — sách lưu ý dữ liệu quá ít để kỳ vọng dự báo chính xác (tr. 409).
- Mục 9.2.4: dữ liệu tội phạm $m = 8$ với 105 thành phố (tỉ lệ 13.1:1; tập huấn luyện 53 thành phố tương ứng $\approx 6.6{:}1$) — sách dùng tập kiểm thử độc lập để kiểm chứng sai số dự báo.

---

## 6. Hai Phản Biện: Quy Tắc $10m$ Không Phải Ngưỡng Vạn Năng

Holmes khép mục 9.2.5 bằng hai công trình cho thấy quy tắc $10m$ vừa có thể **quá lỏng**, vừa có thể **quá chặt**.

### 6.1. Costello và Osborne (2005): dữ liệu xã hội nhiều nhiễu

Khảo sát các nghiên cứu tâm lý học giai đoạn 2002–2003 dùng PCA hoặc phân tích nhân tố khám phá (EFA):

- $63.2\%$ số nghiên cứu dùng tỉ lệ mẫu trên biến $\le 10{:}1$, trong đó $40.5\%$ ở mức $\le 5{:}1$ và $14.7\%$ ở mức $\le 2{:}1$.
- Khi rút 20 mẫu lặp lại ở các tỉ lệ $2{:}1$, $5{:}1$, $10{:}1$, $20{:}1$ từ một tập 13 biến: ngay cả ở $20{:}1$ (gấp đôi quy tắc 10), chỉ khoảng $70\%$ số mẫu tái lập đúng hoàn toàn cấu trúc nhân tố của tổng thể. Ở nhóm $2{:}1$, trung bình gần 2 trên 13 biến bị phân loại sai nhân tố, xuất hiện nghiệm bệnh lý hoặc không hội tụ.

Hai lưu ý quan trọng khi trích dẫn:

- Đây là EFA trên dữ liệu bảng hỏi, nơi độ tải nhân tố thường chỉ $0.30$–$0.50$.
- Như MacCallum và cộng sự (1999) lập luận, nếu dữ liệu "mạnh" (tính cộng đồng đều $\ge 0.8$, ít nhiễu) thì mẫu nhỏ hơn vẫn ổn định. **Không tồn tại một tỉ lệ $n/m$ cố định đúng cho mọi bài toán.**

### 6.2. Mei và cộng sự (2008): dữ liệu hình học siêu cao chiều

Nghiên cứu Mô hình Hình dáng Thống kê (*Statistical Shape Models*) trong ảnh y khoa và thị giác máy tính, nơi mỗi mẫu là một lưới điểm 2D/3D với $m$ lên tới hàng trăm hoặc hàng nghìn, còn $n$ chỉ vài chục đến vài trăm — điều kiện $n \ge 10m$ hoàn toàn bất khả thi.

Thay vì áp một tỉ lệ cố định, nhóm tác giả kiểm tra **độ đủ mẫu** bằng bootstrap: tăng dần kích thước mẫu phụ $n^*$, chạy PCA trên các tập lặp, đối chiếu hướng các mode rồi theo dõi xem số mode cấu trúc ổn định $k$ có hội tụ trước khi $n^*$ chạm $n$ hay không.

| Dữ liệu | Số biến | Mode ổn định | Số mẫu cần |
| :--- | :--- | :--- | :--- |
| Khuôn mặt 2D (22 điểm mốc) | 44 | 24 | ~50 |
| Khuôn mặt 3D (500 điểm mốc) | ~1500 | 70 | ~150 |
| Tâm thất trái 3D (527 điểm mốc) | ~1581 | ~55 | >319 (chưa hội tụ đủ) |

Hai dòng đầu cho thấy $n$ **ít hơn $10m$ rất nhiều** mà vẫn đủ; dòng cuối cho thấy với dữ liệu biến thiên phức tạp, $n = 319$ vẫn chưa đủ dù đã ổn định được khoảng 55 mode chính.

---

## 7. Khung Kiểm Tra Hình Học Khi Thực Hành

Tổng hợp mục 9.2.5 trong mạch Chương 9, có thể dùng quy trình bốn bước sau để tránh dùng PCA như một hộp đen đại số:

1. **Soát phân bố dữ liệu và chọn phép co giãn có ý thức hình học.** Kiểm tra ngoại lai trước khi chọn $L_\infty$ hay Range scaling (dễ bị một điểm nén dẹp cả đám mây); cân nhắc đánh đổi giữa cân bằng thang đo và nguy cơ khuếch đại nhiễu đo của Autoscaling.
2. **Đọc phổ giá trị kỳ dị để phát hiện suy biến.** Kết hợp dãy $\sigma_1, \dots, \sigma_m$ với scree plot hoặc sai số tương đối $R(k)$ (mục 9.2.6). Nếu $\sigma_k \approx \sigma_{k+1}$, không diễn giải riêng $v_k, v_{k+1}$ mà gộp cả không gian con.
3. **Đánh giá độ đủ mẫu vượt ra ngoài quy tắc 10 lần.** Bắt buộc $n > m$; lấy $n \approx 10m$ làm mốc tham chiếu cho dữ liệu bảng cỡ vừa; nhưng luôn xác nhận bằng kiểm thử chéo huấn luyện–kiểm thử (như mục 9.2.4) hoặc kiểm tra độ ổn định góc của các mode qua bootstrap (như Mei và cộng sự).
4. **Kiểm tra giả định tuyến tính.** PCA chỉ xấp xỉ tốt khi dữ liệu phân bố quanh một siêu phẳng hoặc ellipsoid. Nếu dữ liệu nằm trên đa tạp phi tuyến mạnh (quỹ đạo vật lý, trạng thái phản ứng hóa học), cần chuyển sang PCA cục bộ hoặc các kỹ thuật giảm chiều phi tuyến như Isomap hay Diffusion Maps.

---

## 8. Kết Luận

1. PCA là một **phép quay hệ trục** để các trục mới trùng với các bán trục của ellipsoid dữ liệu; quay không mất thông tin, chỉ bỏ trục mới mất.
2. Sai số xấp xỉ có ý nghĩa hình học rõ ràng: tổng bình phương **khoảng cách vuông góc** tới không gian con được giữ lại.
3. Hình học chỉ đáng tin khi dữ liệu được co giãn hợp lý, phổ giá trị kỳ dị không suy biến, và số điểm đủ lớn. Quy tắc $n \ge 10m$ là mốc tham chiếu hữu ích, nhưng hai phản biện ở mục 6 cho thấy nó không thay thế được việc kiểm chứng trên chính bộ dữ liệu đang dùng.

---

## Tài Liệu Tham Khảo

1. M. H. Holmes, *Introduction to Scientific Computing and Data Analysis*, 2nd ed., Springer, Chương 9, Mục 9.2.5.
2. A. B. Costello & J. W. Osborne, "Best practices in exploratory factor analysis: Four recommendations for getting the most from your analysis", *Practical Assessment, Research, and Evaluation*, 10(7), 2005.
3. L. Mei, M. Figl, A. Darzi, D. Rueckert, P. Edwards, "Sample sufficiency and PCA dimension reduction for 3D shape", *ECCV Workshops*, 2008.
4. R. C. MacCallum, K. F. Widaman, S. Zhang, S. Hong, "Sample size in factor analysis", *Psychological Methods*, 4(1), 1999.
