# Dữ liệu

## Dữ liệu thật (không công bố)

Chương trình đọc tệp **`CG_TL_full.xlsx`** đặt trong thư mục chạy notebook. Tệp gồm dữ liệu sáu học kỳ của 1.716 sinh viên khóa 8/2022, Trường Cao đẳng Cơ giới và Thủy lợi (10.296 bản ghi, đã ẩn danh, không có giá trị thiếu). Tệp chỉ gồm sinh viên học liên tục đủ sáu học kỳ.

Dữ liệu do nhà trường cung cấp và chứa thông tin cá nhân của sinh viên (mã sinh viên, hoàn cảnh gia đình…), nên **không được đưa lên kho mã**. Việc chia sẻ dữ liệu cần có sự đồng ý của nhà trường; liên hệ tác giả nếu có nhu cầu.

Tệp `CD_CG_TL_fuzzy.xlsx` do notebook tự ghi ra (dữ liệu đã mã hóa, có thêm TB_truot, Co_HK_truoc, Fuzzy_Risk_Score); tệp này cũng chứa dữ liệu thật và không được đưa lên kho mã.

## Cấu trúc tệp `CG_TL_full.xlsx`

Sáu sheet **HK1, HK2, HK3, HK4, HK5, HK6** (mỗi sheet một học kỳ, cùng tập sinh viên). Các sheet khác (nếu có) không được dùng. Mỗi sheet có các cột:

| Cột | Kiểu | Miền giá trị | Ghi chú |
|---|---|---|---|
| STT | số nguyên | 1, 2, … | không dùng |
| Mã SV | chuỗi | duy nhất trong mỗi sheet | khóa ghép các học kỳ; dùng cho bootstrap và cross-validation theo sinh viên |
| HỌC KỲ | số nguyên | 1–6 | không dùng |
| GPA | số thực | 0–10 | điểm trung bình học kỳ |
| Số môn trượt | số nguyên | ≥ 0 | số môn "Chưa đạt" trong học kỳ |
| RL | chuỗi | `CĐ`, `Đ`, `K`, `T` | kết quả rèn luyện; mã hóa 0–3 |
| Chuyên cần | số nguyên | 0–100 | điểm chuyên cần |
| Hoàn cảnh gđ | chuỗi | `Nghèo/Cận nghèo`, `Trung bình`, `Khá giả` | mã hóa 0–2 |
| KQHT | chuỗi | `CĐ`, `Đ`, `K`, `T` | kết quả học tập; nhãn của học kỳ t + 1 |
| Làm thêm | chuỗi | `Có`, `Không` | có trong tệp nhưng **không** dùng trong mô hình |
| GPA_change | số thực | −10…10 | GPA học kỳ t trừ GPA học kỳ t − 1; bằng 0 ở HK1 |

Chương trình tự tính thêm: `TB_truot` (số môn trượt trung bình mỗi học kỳ trước), `Co_HK_truoc` (0 ở HK1, 1 ở các học kỳ sau) và `Fuzzy_Risk_Score`.

## Dữ liệu giả lập: `CG_TL_full_gia_lap.xlsx`

400 sinh viên **giả** (mã `GL00001`…), cùng cấu trúc trên, sinh bằng:

```bash
python scripts/tao_du_lieu_gia_lap.py --n 400 --seed 2026
```

Giá trị được sinh ngẫu nhiên từ một mô hình đơn giản (năng lực ẩn, xu hướng tiến bộ, nhiễu), không dựa trên dòng dữ liệu thật nào. Tỷ lệ "Chưa đạt" giảm dần từ khoảng 33% (HK1) xuống 9% (HK6), cao hơn dữ liệu thật để mọi bước của chương trình đều có đủ mẫu. Tệp chỉ dùng để chạy thử; kết quả **không** tái hiện số liệu của luận văn.
