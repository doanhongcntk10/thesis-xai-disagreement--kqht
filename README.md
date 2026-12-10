# Đề xuất giải pháp tăng cường dữ liệu trong việc đánh giá tình trạng học tập của sinh viên

Mã nguồn và kết quả của luận văn thạc sĩ Công nghệ thông tin (mã ngành 8480201), Trường Đại học Lạc Hồng.

- **Tác giả:** Đoàn Thị Hồng
- **Người hướng dẫn khoa học:** (1) PGS.TS. Trần Văn Lăng, (2) TS. Võ Văn Vi
- **Bài toán:** từ dữ liệu học kỳ t, dự báo kết quả học tập (KQHT) phần văn hóa của học kỳ t + 1 theo bốn mức Chưa đạt (CĐ), Đạt (Đ), Khá (K), Tốt (T), ưu tiên phát hiện sớm sinh viên có nguy cơ "Chưa đạt".

> *English summary.* Code and results of a master's thesis on two-level data augmentation for predicting next-semester academic performance of vocational-college students: (i) feature-level augmentation with a Fuzzy Risk Score from a 24-rule hierarchical Mamdani system; (ii) sample-level augmentation (SMOTE, Borderline-SMOTE, ADASYN) followed by a validity-repair step. Configuration and alert threshold are locked (SHA-256) before the test semester is evaluated; results are compared with simple balancing methods and a GPA-threshold rule, and explained with SHAP, LIME and Permutation Importance. The student data are not public.

---

## Nội dung chính

| Thành phần | Mô tả |
|---|---|
| Tăng cường mức đặc trưng | `Fuzzy_Risk_Score` (0–100) từ hệ suy diễn mờ Mamdani phân cấp hai tầng, 24 luật (Học lực, Tiến trình, Hành vi → Tổng hợp; nhánh riêng cho học kỳ 1) |
| Tăng cường mức mẫu | SMOTE, Borderline-SMOTE, ADASYN (và SMOTE-NC để đối chứng) + bước **làm hợp lệ** mẫu tổng hợp và **tính lại** Fuzzy Risk Score |
| Đánh giá | Cross-validation theo thời gian (3 fold × 5 seed), 72 cấu hình (3 bộ đặc trưng × 4 phương án × 6 mô hình), 3 baseline; chốt cấu hình và ngưỡng τ vào `cau_hinh_chot.json` (SHA-256) trước khi chạy tập kiểm tra |
| Giải thích | KernelSHAP, LIME, Permutation Importance; Kendall's W, Spearman, các chỉ số trùng đặc trưng và cùng dấu |
| Công cụ dự báo | Mô hình triển khai (5 MLP, trung bình xác suất) + module `du_bao_kqht.py` dùng độc lập |

## Cấu trúc thư mục

```
.
├── README.md
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── CAI_DAT_WINDOWS.bat            # cài môi trường (Python 3.13 + thư viện) — bấm đúp, làm 1 lần
├── CHAY_WINDOWS.bat               # chạy toàn bộ notebook (2 giai đoạn) — bấm đúp
├── cai_dat_mac_linux.sh, chay_mac_linux.sh
├── .gitignore
├── notebook/
│   └── Program.ipynb        # chương trình đầy đủ, giữ nguyên output của lần chạy chính thức
├── results/                         # kết quả CHÍNH THỨC dùng trong luận văn
│   ├── KetQua.xlsx                  # 71 sheet (B00–B45, Raw CV, Raw Test, Phien ban)
│   ├── cau_hinh_chot.json           # tệp chốt cấu hình + τ + mã băm
│   └── figures/                     # H1–H9 (trích từ output notebook)
├── model/
│   ├── mo_hinh_du_bao_KQHT.joblib   # mô hình triển khai (huấn luyện trên P1–P5)
│   └── du_bao_kqht.py               # module dự báo dùng độc lập
├── data/
│   ├── README.md                    # mô tả cấu trúc dữ liệu (dữ liệu thật không công bố)
│   └── CG_TL_full_gia_lap.xlsx      # dữ liệu GIẢ LẬP cùng cấu trúc, để chạy thử
├── scripts/
│   ├── chay_notebook.py             # chạy toàn bộ notebook không cần mở Jupyter/VS Code
│   ├── tao_du_lieu_gia_lap.py       # sinh lại dữ liệu giả lập
│   └── kiem_tra_tep_chot.py         # kiểm tra sha256 của tệp chốt
├── examples/
│   ├── sinh_vien_mau.csv
│   └── vi_du_du_bao.py              # ví dụ dự báo bằng mô hình triển khai
└── docs/
    ├── BANG_KET_QUA.md              # đối chiếu sheet KetQua.xlsx ↔ bảng/hình trong luận văn
    └── HUONG_DAN_CHAY_MAY_TINH.md   # chạy trên Colab / Windows, xử lý lỗi thường gặp
```

## Dữ liệu

Dữ liệu gốc gồm 1.716 sinh viên khóa 8/2022 của Trường Cao đẳng Cơ giới và Thủy lợi qua sáu học kỳ (10.296 bản ghi). Dữ liệu **thuộc nhà trường và có thông tin cá nhân của sinh viên** (mã sinh viên, hoàn cảnh gia đình…), nên **không được đưa lên kho mã này**. Cấu trúc tệp được mô tả trong [`data/README.md`](data/README.md).

Để chạy thử, kho mã cung cấp `data/CG_TL_full_gia_lap.xlsx`: 400 sinh viên **giả lập** cùng cấu trúc, sinh bằng `scripts/tao_du_lieu_gia_lap.py`. Chạy trên tệp này **không** cho ra số liệu của luận văn.

## Cài đặt

Python 3.12 hoặc 3.13 (lần chạy chính thức dùng Python 3.13.18 trên Google Colab). **Không dùng Python 3.14.**

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install notebook               # nếu muốn mở notebook trên máy (không cần khi dùng Google Colab)
```

Phiên bản thư viện được cố định vì phiên bản khác có thể làm thay đổi kết quả cross-validation và mã băm trong tệp chốt.

## Chạy chương trình

**Cách nhanh nhất:** xem [`docs/HUONG_DAN_CHAY_MAY_TINH.md`](docs/HUONG_DAN_CHAY_MAY_TINH.md): chạy trên Google Colab, hoặc trên Windows chỉ cần bấm đúp `CAI_DAT_WINDOWS.bat` (một lần) rồi `CHAY_WINDOWS.bat`. Tệp cài đặt tự dùng Python 3.13; **không dùng Python 3.14** vì pandas 2.2.3 không có bản cho phiên bản này.

Notebook đọc và ghi mọi tệp trong **thư mục đang chạy**: đọc `CG_TL_full.xlsx`; ghi `CD_CG_TL_fuzzy.xlsx`, `cau_hinh_chot.json`, `KetQua.xlsx`, `figures/`, `mo_hinh_du_bao_KQHT.joblib`, `du_bao_kqht.py`. Vì vậy **luôn chạy trong một thư mục riêng** (ví dụ `chay_thu/`, đã được `.gitignore` bỏ qua) để không ghi đè kết quả chính thức trong `results/`.

Notebook chạy theo **hai giai đoạn** để tập kiểm tra không ảnh hưởng đến bất kỳ lựa chọn nào:

| Giai đoạn | Cờ ở ô cấu hình (mục 1) | Việc thực hiện |
|---|---|---|
| 1. Chốt cấu hình | `CHAY_TEST = False`, `GHI_CHOT = True` | Cross-validation, các phân tích đối chứng, chọn cấu hình và τ trên tập kiểm định; ghi `cau_hinh_chot.json` rồi dừng ở mục 12 |
| 2. Đánh giá | `CHAY_TEST = True`, `GHI_CHOT = False` | Kiểm tra sha256 của tệp chốt và mã băm kết quả CV; đánh giá tập kiểm tra (HK5 → HK6), giải thích mô hình, huấn luyện mô hình triển khai, xuất `KetQua.xlsx` |

Notebook trong kho mã đang để cờ của giai đoạn 2 (như lần chạy chính thức).

### Chạy thử với dữ liệu giả lập

```bash
mkdir chay_thu
cp notebook/Program_05TL3_9.ipynb chay_thu/
cp data/CG_TL_full_gia_lap.xlsx chay_thu/CG_TL_full.xlsx
cd chay_thu
jupyter notebook Program_05TL3_9.ipynb
```

1. Bỏ qua ô cài đặt `!pip install` nếu đã cài `requirements.txt` (ô này dành cho Google Colab).
2. Ở ô cấu hình đặt `CHAY_TEST = False`, `GHI_CHOT = True`, chạy toàn bộ (Run All). Notebook dừng ở mục 12 với thông báo "Giai đoạn 1 xong".
3. Đặt `CHAY_TEST = True`, `GHI_CHOT = False`, chạy lại riêng ô cấu hình, rồi chạy từ ô mục 12 trở xuống.

Với 400 sinh viên giả lập trên một máy CPU thông thường, giai đoạn 1 mất khoảng 12 phút và giai đoạn 2 khoảng 22 phút (giai đoạn 2 chạy lại cả cross-validation để đối chiếu mã băm) (phần giải thích mô hình ở mục 15–15c chiếm nhiều thời gian nhất). Với dữ liệu thật (1.716 sinh viên), thời gian lâu hơn.

Trên Google Colab: tải notebook lên, tải `CG_TL_full_gia_lap.xlsx` vào thư mục làm việc và đổi tên thành `CG_TL_full.xlsx`, chạy ô cài đặt, khởi động lại phiên (Runtime → Restart session), rồi làm như bước 2–3.

### Thay đổi so với lần chạy chính thức

Notebook trong kho mã giữ nguyên output của lần chạy tạo ra `results/` (28/11/2026). Mã nguồn chỉ khác bản đã chạy **một dòng** ở mục 15c (hàm `pi_dieu_kien`): bỏ qua cột điều kiện không có trong bộ đặc trưng. Bản cũ dừng với lỗi khi cấu hình được chọn không chứa `Fuzzy_Risk_Score`, điều có thể xảy ra với dữ liệu khác (như dữ liệu giả lập). Với cấu hình đã chốt của luận văn (MLP | SMOTE | Original+Fuzzy) mọi cột điều kiện đều có mặt, nên kết quả không đổi.

### Chạy lại với dữ liệu thật

Khi có dữ liệu gốc (với sự đồng ý của nhà trường), đặt tệp `CG_TL_full.xlsx` vào thư mục chạy.

- Để **kiểm chứng kết quả chính thức** mà không chốt lại: chép `results/cau_hinh_chot.json` vào thư mục chạy và chạy với cờ giai đoạn 2. Mục 12–13 chỉ cho chạy tiếp khi tệp chốt còn nguyên vẹn và kết quả cross-validation trùng với lúc chốt (`ma_bam_cv`).
- Kiểm tra nhanh tệp chốt: `python scripts/kiem_tra_tep_chot.py`.

## Dùng mô hình triển khai

```bash
python examples/vi_du_du_bao.py                     # dùng examples/sinh_vien_mau.csv
```

Kết quả với sinh viên `VD_1` (GPA 5,2; 2 môn trượt; rèn luyện Đ; chuyên cần 70; hoàn cảnh trung bình; 2 môn trượt trong 2 học kỳ trước; GPA giảm 0,6) là P(CĐ) = 0,746 ≥ τ = 0,57 (được cảnh báo), xác suất đã hiệu chỉnh 8,1%, Fuzzy Risk Score 64,2, trùng với ví dụ ở mục 4.10 của luận văn.

Dùng trực tiếp trong Python (dữ liệu phải đã mã hóa: RL 0–3, Hoàn cảnh gđ 0–2):

```python
import sys; sys.path.insert(0, "model")
import du_bao_kqht as d
goi = d.nap("model/mo_hinh_du_bao_KQHT.joblib")
kq = d.du_bao(goi, df)   # df gồm GPA, Số môn trượt, RL, Chuyên cần, Hoàn cảnh gđ, GPA_change, TB_truot, Co_HK_truoc
```

Lưu ý:
- Mô hình triển khai học trên cả năm cặp học kỳ P1–P5 nên **chưa được đánh giá** trên dữ liệu chưa thấy; mọi số liệu đánh giá trong luận văn là của mô hình học trên P1–P3. Khi áp dụng cho khóa mới cần chọn lại ngưỡng và đánh giá lại.
- Tệp `.joblib` dùng pickle; chỉ mở tệp từ nguồn tin cậy. Cần đúng phiên bản scikit-learn 1.9.1.
- Kết quả chỉ dùng để **sàng lọc, tham khảo**, không phải căn cứ duy nhất để đánh giá sinh viên.

## Kết quả chính (dữ liệu thật)

| Nội dung | Kết quả |
|---|---|
| Cấu hình được chọn (CV 3 fold × 5 seed) | MLP \| SMOTE \| Original+Fuzzy, Score 0,5434 (hạng 2 và 3 kém 0,0008 và 0,0037) |
| Ngưỡng cảnh báo τ (chọn trên HK4 → HK5) | 0,57 |
| Tập kiểm tra HK5 → HK6 (17 CĐ / 1.716) | Phát hiện 9/17, 62 cảnh báo sai; Recall 0,529, Precision 0,127, F2 0,324; ROC-AUC 0,896, PR-AUC 0,168 |
| So với luật ngưỡng GPA | Score 0,568 so với 0,562, chênh +0,006 [−0,022; +0,040]; cùng 79 cảnh báo thì cùng phát hiện 9/17 |
| Làm hợp lệ mẫu tổng hợp | Tỷ lệ vi phạm về 0 ở mọi kỹ thuật; hiệu ứng lên Score ≤ 0,001 |
| Tăng mẫu so với không tăng mẫu | Score theo argmax tăng 0,106–0,116 chủ yếu do dời ngưỡng; PR-AUC, ROC-AUC không tăng |
| Hiệu chỉnh xác suất | ECE 0,092 → 0,003–0,007; Brier 0,042 → 0,009 |
| Giải thích (tập E, 60 sinh viên) | Kendall's W 0,956; GPA và Fuzzy Risk Score đứng hai vị trí đầu theo cả SHAP, LIME, Permutation |

Chi tiết: `results/KetQua.xlsx` (riêng so sánh ở cùng 79 cảnh báo nằm trong output của notebook, mục 13); đối chiếu với bảng/hình trong luận văn: [`docs/BANG_KET_QUA.md`](docs/BANG_KET_QUA.md).

## Liên quan đến bài báo

Phần đánh giá độ bất đồng giữa các phương pháp giải thích (SHAP, LIME, Permutation Importance) đã được công bố trong:

> Đoàn Thị Hồng, Trần Văn Lăng. *Đánh giá độ bất đồng giữa các phương pháp xAI trong dự báo kết quả học tập của sinh viên.* Tạp chí Khoa học HUFLIT (đã được chấp nhận đăng).

Bài báo báo cáo ba cấu hình dẫn đầu ở **seed 42** (sheet B18, B19; Bảng PL2.2 của luận văn). Luận văn mở rộng sang năm seed và thêm các kiểm tra độ vững (sheet B20–B34), nên một số con số khác bài báo; ví dụ tỷ trọng GPA của MLP \| SMOTE \| Original là 0,646–0,743 ở seed 42 và 0,567–0,703 khi lấy trung bình năm seed.

## Trích dẫn

Xem [`CITATION.cff`](CITATION.cff). Khi dùng mã nguồn, vui lòng trích dẫn luận văn và bài báo trên.

## Giấy phép

Mã nguồn phát hành theo giấy phép MIT ([`LICENSE`](LICENSE)). Giấy phép không áp dụng cho dữ liệu gốc của nhà trường (không có trong kho mã).
