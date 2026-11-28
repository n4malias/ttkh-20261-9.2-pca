# **9.2.3. Scaling Factors** 

* ## **Bản chất & mục đích**

- Nguyên lý của PCA: PCA tìm các hướng (thành phần chính) có *phương sai lớn nhất*.  
- Vấn đề khi không có scale: nếu các biến trong tập dữ liệu có đơn vị đo lường khác nhau rất lớn, biến có giá trị lớn hơn sẽ tự động áp đảo phương sai và chi phối hoàn toàn kết quả của PCA dù nó chưa chắc đã chứa nhiều thông tin quan trọng hơn.  
  ***VD:***  
+ Đo chiều cao bằng Mét (m):

  Chiều cao dao động từ 1.5m đến 1.8m 

   Phương sai 0.01m2.

  Cân nặng đo bằng Kilôgam (kg), từ 50kg đến 80kg 

   Phương sai 100kg2.

  *Kết quả PCA*: Vì 100 lớn hơn 0.01 tới 10.000 lần, PCA sẽ kết luận rằng Cân nặng chứa 99.99% thông tin và trục chính thứ nhất (PC1) sẽ trùng gần như hoàn toàn với trục Cân nặng.

+ Đo chiều cao bằng Milimét (mm):

  Chiều cao lúc này dao động từ 1500mm đến 1800mm 

   Phương sai 10.000mm2. 

  *Kết quả PCA*: Lúc này 10.000 lớn hơn 100 tới 100 lần, PCA đảo ngược kết luận, cho rằng Chiều cao mới là yếu tố quan trọng nhất và PC1 sẽ quay sang trùng với trục Chiều cao. 

- Dữ liệu thực tế không thay đổi, nhưng kết quả phân tích PCA thay đổi vì chuyển đơn vị từ m sang mm. Khi kết hợp các biến có thang đo lớn với biến có thang đo nhỏ, thì theo phân tích PCA các biến thang đo lớn sẽ áp đảo hoàn toàn các biến có thang đo nhỏ dù nó chưa chắc đã chứa nhiều thông tin quan trọng hơn.  
- Scaling giải quyết bài toán chọn giá trị đặc trưng Sj để đưa mọi biến số có đơn vị đo và độ lớn khác nhau về cùng một thang đo không thứ nguyên. Sau khi scale, mọi biến đều có phương sai bằng 1\. Lúc này, PCA không còn bị đánh lừa bởi các con số khổng lồ do đơn vị đo gây ra nữa, mà sẽ tìm ra hướng biến thiên thực sự dựa trên mức độ tương quan giữa các biến. 

* ## **Cách chọn** Sj

1. Dùng chuẩn vector  
- Chuẩn L1 (Trung bình trị tuyệt đối):

![][\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
S_j = \frac{1}{n} \| c_{j} \|_1 = \frac{1}{n} \sum_{i=1}^{n} |c_{ij}|
\]

\end{document}]

+ Cách tính: Lấy trị tuyệt đối của tất cả các phần tử trong cột đã quy tâm cj, cộng lại rồi chia cho số hàng n.  
+ Ý nghĩa: Đo độ lệch tuyệt đối trung bình của dữ liệu so với mức trung bình. Ít bị ảnh hưởng mạnh bởi các giá trị ngoại lai (outliers) so với chuẩn L2.  
- Chuẩn L2 (Căn trung bình bình phương \- RMS):  
  ![][\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
S_j = \frac{1}{\sqrt{n}} \| c_{j} \|_{2} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} c_{ij}^2}
\]

\end{document}]  
+ Cách tính: Bình phương từng phần tử trong cj, cộng tổng lại, chia cho n rồi lấy căn bậc hai.  
+ Ý nghĩa: Đây chính là độ lệch chuẩn tổng thể.  
- Chuẩn L (Giá trị lớn nhất):

![][\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
S_j = \| c_j \|_\infty = \max_{1 \leq i \leq n} |c_{ij}|
\]

\end{document}]

+ Cách tính: Tìm phần tử có trị tuyệt đối lớn nhất trong cột đã quy tâm cj.  
+ Ý nghĩa: Ép toàn bộ các giá trị sau chuẩn hóa nằm gọn trong đoạn \[-1,1\].  
2. Autoscaling & Range Scaling  
- Autoscaling (chuẩn hóa Z-score):

![][\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}
\begin{document}

\[
S_j = \frac{1}{\sqrt{n-1}} \|c_j\|_2 = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} c_{ij}^2}
\]

\end{document}]

+ Cách tính: Giống hệt chuẩn L2 nhưng chia cho n-1 thay vì n trước khi khai căn.  
+ Ý nghĩa: Đây chính là độ lệch chuẩn mẫu (sample standard deviation) trong thống kê, giúp phương sai của mọi cột sau chuẩn hóa đều bằng 1\.  
- Range Scaling (tỉ lệ theo khoảng biến thiên):

![][\documentclass{article}
\usepackage{amsmath}
\usepackage{amssymb}

\begin{document}

\[
S_j = \max_{i} q_{ij} - \min_{i} q_{ij}
\]

\end{document}]

+ Cách tính: Lấy giá trị lớn nhất trừ đi giá trị nhỏ nhất ngay trên cột dữ liệu gốc chưa quy tâm (qij).  
+ Ý nghĩa: Chia theo toàn bộ biên độ dao động của biến số, thường dùng trong hóa học phân tích hoặc dữ liệu cảm biến có ngưỡng giới hạn trên/dưới rõ ràng.

