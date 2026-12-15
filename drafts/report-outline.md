# Kịch Bản Chi Tiết Báo Cáo LaTeX — Principal Component Analysis (PCA)

> **Trạng thái**: Đã đồng bộ sau Bước 2 (cấu trúc Mục I–II tinh gọn + hoàn thành thực nghiệm dữ liệu gốc Holmes).
> **Nguồn chuẩn**: Mark H. Holmes, *Introduction to Scientific Computing and Data Analysis*, Chương 9, Mục 9.2 (tr. 397–418) và bộ dữ liệu gốc `crime_data_2009.txt` từ repo `HolmesRPI/IntroSciComp2nd`.

---

## Cấu Trúc Tổng Thể (4 Phần Chuẩn Giảng Viên)

### I. Đặt vấn đề *(~1.5–2 trang)*
- **1.1. Bài toán**: Nhu cầu giảm chiều dữ liệu đa biến $P \in \mathbb{R}^{n \times m}$ và bài toán hồi quy trực giao đối xứng trên ví dụ *Word Length* (công thức `(9.3)`, so sánh OLS vs PCA qua Hình `fig1_ols_vs_pca.png`).
- **1.2. Lịch sử phát triển**: Chỉ giữ 2 mốc nền tảng chắc chắn:
  - **Karl Pearson (1901)**: Tìm đường/mặt phẳng bám sát hệ điểm theo nghĩa khoảng cách trực giao.
  - **Harold Hotelling (1933)**: Cực đại hóa phương sai tổ hợp tuyến tính và đặt tên *Principal Components*.
- **1.3. Ứng dụng thực tế** *(3 dẫn chứng thực tế cụ thể)*:
  - Nhận dạng khuôn mặt — *Eigenfaces* (Turk & Pentland, 1991).
  - Phân tích cấu trúc di truyền quần thể châu Âu (Novembre et al., 2008).
  - Phân tích tội phạm đa biến 105 thành phố Hoa Kỳ 2009 (*U.S. Census Bureau*, Holmes Mục 9.2.4).

### II. Thuật toán, phương pháp *(5 tiểu mục gọn, tách bạch, ~4 trang)*
- **2.1. Kiến thức nền tảng và cầu nối SVD $\leftrightarrow$ PCA**: Chuẩn Euclid, chuẩn Frobenius $\|P\|_F$, phép chiếu trực giao, Định lý Phổ cho $P^T P$, phát biểu SVD $P = U\Sigma V^T$ và chứng minh tường minh $P^T P = V(\Sigma^T\Sigma)V^T \implies \lambda_j = \sigma_j^2$.
- **2.2. Tiền xử lý dữ liệu: Quy tâm và Co giãn (Scaling)**: $c_{ij} = q_{ij} - \bar{q}_j$, $p_{ij} = c_{ij}/S_j$, bảng 5 công thức $S_j$ ($L_1$, RMS/$L_2$, Autoscaling, $L_\infty$, Range), nguyên tắc đồng thứ nguyên.
- **2.3. Định lý 9.1 (PCD) và Chứng minh tối ưu**: Phát biểu Định lý 9.1; chứng minh đầy đủ $k=1$ (Pythagoras + Lagrange), quy nạp $k$ chiều (chứng minh hệ số trực giao $\mu_{rs} = 0$), tương đương min $E_k \iff$ max phương sai.
- **2.4. Diễn giải hình học và Sai số xấp xỉ $R(k)$**: Tịnh tiến + xoay trục ellipsoid 3D $\to$ 2D (`fig2_svd_ellipsoid.png`); chứng minh $\|P\|_F^2 = \operatorname{tr}(P^T P) = \sum_{j=1}^m \sigma_j^2$, công thức `(9.24)` và `(9.25)`.
- **2.5. Thuật toán PCA qua SVD và Tiêu chuẩn chọn $k$**: Mã giả 5 bước; giải thích tránh $P^T P$ do $\kappa(P^T P) = \kappa(P)^2$; 3 tiêu chuẩn chọn $k$ (Guttman–Kaiser, Cattell's Scree Test, ngưỡng $R(k) < \text{tol}$).

### III. Ứng dụng, thực nghiệm *(~3.5–4 trang)*
- **3.1. Môi trường thực nghiệm**: Python 3 + `numpy`, `matplotlib`, tách module `experiments/{pca_core,run_experiments,plot_figures,plot_crime_figures}.py`.
- **3.2. Dữ liệu thực nghiệm**: `crime_data_2009.txt` gốc Holmes (105 thành phố, 8 biến; tách xen kẽ 52 Train / 52 Test; chuẩn hóa RMS $S_j = \frac{1}{\sqrt{n}}\|c_j\|_2$ chỉ tính trên Train).
- **3.3. Mô tả kết quả thực nghiệm**:
  - Thống kê mô tả, phổ $\sigma_k$, $R(k)$ (`fig3_crime_scree_rk.png`) $\to k = 2$ ($\bar{\sigma} = 4.4231$).
  - Thí nghiệm 1-D từ `Murder` (`fig4_crime_1d.png`, bảng MSPE/MAD/$R^2$).
  - Thí nghiệm 7-D `(9.22)`–`(9.23)` dự đoán `Vehicle Theft` & `Murder` (`fig5_crime_7d.png`).
  - Thí nghiệm so sánh độ nhạy Scaling (`none` vs `rms` vs `linf`, `fig6_scaling_comparison.png`).
- **3.4. Phân tích kết quả và Hạn chế của PCA**: Giải thích trục bạo lực vs tài sản, bản chất lệch ở `Murder` 7-D, tác động áp đảo của `Population` khi không Scaling, hạn chế tuyến tính (Mục 9.2.7) và hướng mở rộng.

### IV. Kết luận *(~0.5–1 trang)*
- Tổng hợp kết quả lý thuyết, thực nghiệm và hướng mở rộng.
