# Đối chiếu sheet trong `results/KetQua.xlsx` với luận văn

Tệp `KetQua.xlsx` do notebook ghi ở mục 16 (71 sheet). Bảng dưới cho biết sheet nào là nguồn của bảng/hình nào trong luận văn.
Số bảng, số hình theo bản luận văn nộp bảo vệ.

| Sheet | Nội dung | Luận văn |
|---|---|---|
| B00 Tom tat tu dong | Tóm tắt kết quả của lần chạy | — |
| B0a, B0b, B0c | Kiểm thử hệ mờ: góc luật, thang đo, đơn điệu | Mục 4.2 |
| B1 Phan bo nhan | Phân bố KQHT học kỳ t+1 theo cặp P1–P5 | Mục 3.2.3 |
| B2 Kiem tra mau tong hop | Tỷ lệ giá trị không hợp lệ trước/sau làm hợp lệ | Bảng 4.3 |
| B3 SMD mau CD tong hop | SMD giữa mẫu CĐ tổng hợp và mẫu CĐ thật | Bảng 4.5 |
| B3b Ty le muc mau CD | Tỷ lệ từng mức ở mẫu CĐ tổng hợp và thật | Bổ sung cho Bảng 4.5 (không đưa vào luận văn) |
| B4 Xep hang CV | Xếp hạng 72 cấu hình + 3 baseline theo Score | Bảng 4.6, Bảng PL2.1 |
| B5, B6, B7 | Chênh lệch so với Không cân bằng (17 ô), tóm tắt, hạng phương án | Bảng 4.7 |
| B7b Hop le mau theo cach xu ly | Tỷ lệ không hợp lệ theo bốn cách xử lý, có SMOTE-NC | Bảng 4.4 |
| B7c, B7c2 | Ablation 2 × 2 làm hợp lệ / tính lại Fuzzy | Bảng 4.8 |
| B7d Cac phuong phap can bang | Không cân bằng, trọng số lớp, RandomOverSampler, SMOTE… (14 ô chung) | Bảng 4.9, Hình 4.2a |
| B7e So sanh o nguong chon truoc | F2 lớp CĐ ở τ chọn trên fold trước | Bảng 4.9, Hình 4.2b |
| B8a, B8b | Ba bộ đặc trưng và bộ đối chứng Original + TB_truot (24 cặp) | Bảng 4.10 |
| B8c Loi Fuzzy theo mo hinh | Mức lợi của Fuzzy Risk Score theo mô hình | Bảng 4.11 |
| B8d Ablation nhom luat | Bỏ từng hệ con Học lực / Tiến trình / Hành vi | Bảng 4.12 |
| B8e Diem don le tren CV | PR-AUC, ROC-AUC khi dùng FRS, −GPA làm điểm xếp hạng | Mục 4.6 |
| B9, B9b | Độ nhạy trọng số Score (bộ trọng số khác, nhiễu ±10/20/50%) | Bảng 4.13 |
| B9c Cau hinh thang theo do do | Cấu hình thắng theo từng độ đo đơn lẻ | Mục 4.7 |
| B9d, B9e | Cross-validation theo mã sinh viên (kiểm tra độ vững) | Mục 4.5.1 |
| B9f Xep hang o nguong tau | Xếp hạng lại ở τ chọn trên fold trước | Mục 4.7 |
| B10 CD tren validation | Argmax và quy tắc ngưỡng trên tập kiểm định P4 | Mục 4.8.1 |
| B11 Test 4 phuong an | Bốn phương án tăng cường trên tập kiểm tra P5 | Bảng 4.14 |
| B12, B13 | Khoảng tin cậy bootstrap theo mã sinh viên | Bảng 4.15 |
| B14 Test moi ho va baseline | Mô hình tốt nhất mỗi họ và baseline | Bảng 4.17 |
| B14b, B14d, B35 | Xếp hạng nguy cơ so với −GPA; chênh lệch ghép cặp với luật GPA | Mục 4.8.3 |
| B14c Test top3 song song | Ba cấu hình dẫn đầu trên tập kiểm tra | Mục 4.8.3 |
| B15 Test danh doi nguong | Đánh đổi theo ngưỡng | Bảng 4.16, Hình 4.3 |
| B16, B16b | Độ hiệu chỉnh xác suất, dữ liệu biểu đồ độ tin cậy | Bảng 4.18, Hình 4.6 |
| B17 Bootstrap dong vs hoc vien | So sánh bootstrap theo dòng và theo sinh viên | Lý do dùng bootstrap theo mã sinh viên (mục 3.2.3) |
| B17b SV khong co trong Train | Sinh viên không xuất hiện trong tập huấn luyện | Bảng 4.19 |
| B18, B19 | XAI ba cấu hình dẫn đầu, seed 42 | Bảng PL2.2 (bài báo [2]) |
| B20 XAI cau hinh chot | Tỷ trọng và hạng trung bình, cấu hình đã chốt, 5 seed | Bảng 4.20, Hình 4.7 |
| B21, B28 | Chỉ số cục bộ A₁, A₃, C và khoảng tin cậy | Bảng 4.22 |
| B22 Ba cau hinh 5 seed | Đồng thuận SHAP–LIME–Permutation, ba cấu hình × 5 seed | Bảng 4.21 |
| B23, B25, B33 | Độ ổn định giữa seed; giữ cố định mô hình | Mục 4.9 |
| B24, B32 | Hạng trung bình, tỷ trọng (V1 = cấu hình đã chốt, V2, V3) | Bảng 4.20, mục 4.9 |
| B26, B31, B34 | Độ nhạy LIME và Permutation; tập tham chiếu chung P5 | Mục 4.9 |
| B27 Muc ngau nhien | Mốc so sánh khi xếp hạng ngẫu nhiên | Mục 4.9 |
| B29 Hieu nang CD bootstrap | Khoảng tin cậy Recall, ROC-AUC lớp CĐ | Mục 4.8.2 |
| B36, B37 | Các cách xử lý mất cân bằng trên tập kiểm tra (hậu kiểm) | Mục 4.5.3 |
| B38 Tap sinh vien nguon | Số mã sinh viên trong từng sheet của tệp nguồn | Mục 3.2.1 |
| B39 Trien khai vs danh gia | Mô hình triển khai so với mô hình đã đánh giá | Mục 4.10 |
| B40 Hieu chinh SGD Perceptron | Hiệu chỉnh SGD/Perceptron với tăng mẫu trong từng fold | Mục 3.7, 5.2 |
| B41 Doi chung Co_HK_truoc | Đối chứng bộ đặc trưng có Co_HK_truoc | Mục 4.6 |
| B42 MLP dung som mau that | MLP dừng sớm theo mẫu thật | Mục 3.7, 5.2 |
| B45 So lieu bo sung | Tỷ lệ số môn trượt = 0; độ nhạy Permutation theo K = 30, 50 | Mục 3.2.2, 4.9 |
| B44 ADASYN du phong | Nhật ký nhánh dự phòng của ADASYN | Mục 3.4.1 |
| Raw CV, Raw Test | Kết quả thô từng fold × seed và từng seed trên tập kiểm tra | — |
| Phien ban | Phiên bản Python và thư viện của lần chạy | Bảng 4.1 |

Tệp chỉ chứa số liệu tổng hợp; không có dòng nào ứng với một sinh viên.
