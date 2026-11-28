# **9.2.6: Sai số (Error) – Giữ lại bao nhiêu "trục" là vừa?**

Hãy tưởng tượng bạn có một đống đồ chơi/thông tin rất nhiều chiều, và bạn chỉ muốn chọn ra k cột đầu tiên từ ma trận V để tóm tắt cho gọn. Lúc này sẽ có phần thông tin bị bỏ sót, gọi là **sai số**.  
Mỗi pi là 1 điểm dữ liệu (hàng/ vector số)  
VD: p1 \= \[ 2, \-1, 3 \] \- số đo người thứ nhất 

* **Công thức sai số khi dùng k cột đầu tiên từ V:**

\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
E_k = \sum_{i=1}^{n} p_i \cdot p_i - \left( \sigma_1^2 + \sigma_2^2 + \cdots + \sigma_k^2 \right)
\]

\end{document}

(Hiểu nôm na: Tổng độ lớn dữ liệu ban đầu trừ đi phần dữ liệu mà k thành phần đầu tiên đã giữ lại được.)  
Vế trái: Tổng độ lớn/phương sai ban đầu của toàn bộ dữ liệu   
Vế phải: Tổng lượng thông tin mà k thành phần đầu tiên giữ lại    
Sigma: Điểm kì dị, pi là 1 vecto   
VD: Tổng là 100, chọn k cột giữ 85 \-\> Sai số còn lại 100-85=15   
 

* **Khi dùng hết tất cả các cột của V (không bỏ sót gì):** Sai số bằng 0, nên ta có:

\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
\sum_{i=1}^{n} p_{i} \cdot p_{i} = \sum_{j=1}^{m} \sigma_{j}^{2}.
\]

\end{document} 
Nếu dùng hết 100% thông tin thì sai số \=0 , tổng thông tin \= tổng bình phương các giá trị kì 

* **Chuẩn Frobenius (cách đo "độ lớn" tổng thể của bảng số liệu P):**

**![][\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
\| \mathbf{P} \|_F \equiv \sqrt{\sum_{i,j} p_{ij}^2} = \sqrt{\sum_{i=1}^n p_i \cdot p_i}.
\]

\end{document}]**

1. Lấy từng con số pij hàng i, cột j trong bảng P rồi bình phương   
2. Cộng hết các số đó vào   
3. Lấy căn bậc 

\=\> Giống định lí Pythagoras nhưng cho 1 bảng số nhiều hàng, cột   
(Trong thống kê, phần pipi là phương sai của bộ dữ liệu đã chuẩn hóa; trong toán, căn bậc hai của nó là chuẩn Frobenius.)

* **Công thức sai số tương đối (tỷ lệ phần trăm/phần thông tin còn sót lại khi chọn 1k\<m):**

\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}
\begin{document}

\[
R(k) = \frac{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \cdots + \sigma_m^2}{\sigma_1^2 + \sigma_2^2 + \cdots + \sigma_m^2}
\]

\end{document}

Tử số là phần bị bỏ (từ cột k+1 đến cột cuối cùng m)   
Mẫu số là tổng thông tin/ phương sai của toàn bộ dữ liệu

Khi dữ liệu lớn (nhiều chiều m), nhìn Ek đôi khi khó so sánh giữa các bộ dữ liệu khác nhau, còn R(k) cho biết **tỷ lệ phần thông tin còn bỏ sót** so với toàn bộ dữ liệu để ta quyết định dừng ở k nào cho gọn mà vẫn đủ chính xác. 

#### **Cách chọn số cột k (chọn bao nhiêu thành phần chính):**

> 1. **Tiêu chí Guttman-Kaiser:** Tính trung bình các giá trị kỳ dị 1mj, rồi giữ lại các cột có  lớn hơn giá trị trung bình này.

> **Ý nghĩa dễ hiểu:** Cột nào có "sức nặng"  vượt qua mức trung bình chung thì đáng giữ; cột nào yếu hơn trung bình thì bỏ.   
> 

> 2. **Biểu đồ scree của Cattell:** Nhìn đồ thị giá trị , tìm chỗ dốc xuống mạnh rồi bắt đầu "thoải/bằng phẳng" dần để chọn điểm cắt.

> **Ý nghĩa dễ hiểu:** Những thành phần đầu tạo ra bước nhảy lớn nhất cho thông tin; từ chỗ đường bắt đầu "thoải" ra, các thành phần sau đóng góp ít hơn hẳn nên có thể cân nhắc dừng lại 

> 3. **Ngưỡng sai số tương đối:** Chọn k sao cho R(k)\<tol, với tol thường nằm trong khoảng từ 0.25 đến 0.05.

> **Ý nghĩa dễ hiểu:** Bạn tự quy định mức "hao hụt" tối đa có thể chịu được (ví dụ không muốn bỏ sót quá 25% hay quá 5%\$thông tin), rồi tăng dần k cho đến khi R(k) rơi xuống dưới ngưỡng đó 

### 

### **![][assets/fig-9-7.png]**

### **VD: Giá trị trung bình 4.42** 

Cách 1:   
Sigma: Cột 1 gần 19  
             Cột 2 trên 5 \> 4.42   
             Từ cột 3 trở đi đều thấp hơn mức này \-\> Chọn cột 1,2   
Cách 2:  
Trên biểu đồ sigma, k=1 \-\> k=2 giảm rất dốc, từ k=2 dốc giảm nhẹ hơn   
\-\> Chọn 2 cột đầu tiên   
Cách 3:   
Trên biểu đồ Error, k=1 sai số \~ 0.15, k \=2 \~ 0.08 rồi giảm về gần 0 ở k lớn mà tol từ 0.25- 0.05    
\-\> Chọn 2 cột đầu tiên 

