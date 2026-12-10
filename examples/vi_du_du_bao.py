"""Ví dụ dùng mô hình triển khai (model/) để dự báo KQHT học kỳ sau từ một tệp CSV.

Chạy từ thư mục gốc của repo:
    python examples/vi_du_du_bao.py                       # dùng examples/sinh_vien_mau.csv
    python examples/vi_du_du_bao.py duong_dan/tep.csv

Tệp CSV dùng giá trị gốc (RL: CĐ/Đ/K/T; Hoàn cảnh gđ: Nghèo/Cận nghèo, Trung bình, Khá giả; Học kỳ 1: Có/Không).
Sinh viên học kỳ 1 để trống GPA_change, Tổng số môn trượt các kỳ trước, Số học kỳ trước.
Kiểm tra dữ liệu ở đây chỉ ở mức tối thiểu; bản đầy đủ là hàm du_bao_hoc_vien / du_bao_tu_file trong notebook (mục 17).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "model"))
import du_bao_kqht as d  # noqa: E402

THU_TU_RL = ["CĐ", "Đ", "K", "T"]
THU_TU_HOAN_CANH = ["Nghèo/Cận nghèo", "Trung bình", "Khá giả"]


def ma_hoa(df):
    """Chuyển dữ liệu gốc sang dạng đã mã hóa mà module du_bao_kqht cần."""
    hk1 = df["Học kỳ 1"].astype(str).str.strip().str.lower().isin(["có", "co", "true", "1"])
    out = pd.DataFrame(index=df.index)
    out["GPA"] = df["GPA"].astype(float)
    out["Số môn trượt"] = df["Số môn trượt"].astype(float)
    out["RL"] = df["RL"].map({k: i for i, k in enumerate(THU_TU_RL)})
    out["Chuyên cần"] = df["Chuyên cần"].astype(float)
    out["Hoàn cảnh gđ"] = df["Hoàn cảnh gđ"].map({k: i for i, k in enumerate(THU_TU_HOAN_CANH)})
    out["GPA_change"] = np.where(hk1, 0.0, pd.to_numeric(df["GPA_change"], errors="coerce"))
    tb = pd.to_numeric(df["Tổng số môn trượt các kỳ trước"], errors="coerce") / pd.to_numeric(df["Số học kỳ trước"], errors="coerce")
    out["TB_truot"] = np.where(hk1, 0.0, tb)
    out["Co_HK_truoc"] = np.where(hk1, 0, 1)
    if out.isna().any().any():
        loi = out.columns[out.isna().any()].tolist()
        raise ValueError(f"Thiếu hoặc sai giá trị ở các cột: {loi}")
    if not (out["GPA"].between(0, 10).all() and out["Chuyên cần"].between(0, 100).all()):
        raise ValueError("GPA phải trong [0, 10] và Chuyên cần trong [0, 100]")
    return out


if __name__ == "__main__":
    tep = Path(sys.argv[1]) if len(sys.argv) > 1 else GOC / "examples" / "sinh_vien_mau.csv"
    goc = pd.read_csv(tep)
    goi = d.nap(str(GOC / "model" / "mo_hinh_du_bao_KQHT.joblib"))
    kq = d.du_bao(goi, ma_hoa(goc))
    bang = pd.concat([goc[["Mã"]], kq.round(3)], axis=1)
    print(f"Ngưỡng cảnh báo τ = {goi['tau']:.2f}")
    print(bang.to_string(index=False))
