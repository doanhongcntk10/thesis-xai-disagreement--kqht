"""Tạo tệp dữ liệu GIẢ LẬP có cùng cấu trúc với CG_TL_full.xlsx (dữ liệu thật không được công bố).

Mục đích: để người đọc chạy thử toàn bộ notebook. Mọi giá trị đều sinh ngẫu nhiên, không tương ứng
với sinh viên thật nào; kết quả chạy trên tệp này KHÔNG tái hiện số liệu của luận văn.

Cách dùng:
    python scripts/tao_du_lieu_gia_lap.py                 # 400 sinh viên -> data/CG_TL_full_gia_lap.xlsx
    python scripts/tao_du_lieu_gia_lap.py --n 800 --seed 1 --out data/CG_TL_full_gia_lap.xlsx
"""
import argparse
import numpy as np
import pandas as pd

KQHT = ["CĐ", "Đ", "K", "T"]
HOAN_CANH = ["Nghèo/Cận nghèo", "Trung bình", "Khá giả"]


def xep_loai(gpa, truot, rng):
    """Xếp loại KQHT gần đúng theo GPA và số môn trượt, có nhiễu để các lớp chồng lấn như dữ liệu thật."""
    diem = gpa - 0.9 * truot + rng.normal(0, 0.35, len(gpa))
    return np.select([diem < 5.15, diem < 6.6, diem < 8.0], [0, 1, 2], default=3)


def tao(n=400, seed=2026):
    rng = np.random.default_rng(seed)
    nang_luc = rng.normal(0, 1, n)                       # năng lực ẩn của từng sinh viên
    chuyen_can_goc = rng.normal(0, 1, n)                  # thói quen chuyên cần
    hoan_canh = rng.choice(3, n, p=[0.10, 0.80, 0.10])
    lam_them = rng.choice(["Không", "Có"], n, p=[0.85, 0.15])
    ma_sv = [f"GL{i:05d}" for i in range(1, n + 1)]       # mã giả, tiền tố GL = giả lập
    tien_bo = rng.normal(0.28, 0.10, n)                   # mức cải thiện GPA trung bình mỗi học kỳ
    sheets, gpa_truoc = {}, None
    for hk in range(1, 7):
        gpa = 6.0 + 0.95 * nang_luc + tien_bo * (hk - 1) + rng.normal(0, 0.55, n)
        gpa = np.round(np.clip(gpa, 3.0, 9.5), 2)
        lam = np.exp(-0.6 - 1.4 * (gpa - 5.5))
        truot = np.clip(rng.poisson(lam), 0, 6)
        chuyen_can = np.round(np.clip(82 + 4 * chuyen_can_goc + 2.5 * nang_luc - 3 * truot + rng.normal(0, 6, n), 33, 100)).astype(int)
        rl_diem = 2.4 + 0.45 * nang_luc + 0.02 * (chuyen_can - 82) + rng.normal(0, 0.5, n)
        rl = np.clip(np.round(rl_diem), 0, 3).astype(int)
        kq = xep_loai(gpa, truot, rng)
        gpa_change = np.zeros(n) if gpa_truoc is None else np.round(gpa - gpa_truoc, 4)
        sheets[f"HK{hk}"] = pd.DataFrame({
            "STT": np.arange(1, n + 1), "Mã SV": ma_sv, "HỌC KỲ": hk, "GPA": gpa, "Số môn trượt": truot,
            "RL": [KQHT[i] for i in rl], "Chuyên cần": chuyen_can, "Hoàn cảnh gđ": [HOAN_CANH[i] for i in hoan_canh],
            "KQHT": [KQHT[i] for i in kq], "Làm thêm": lam_them, "GPA_change": gpa_change})
        gpa_truoc = gpa
    return sheets


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--out", default="data/CG_TL_full_gia_lap.xlsx")
    a = ap.parse_args()
    sh = tao(a.n, a.seed)
    with pd.ExcelWriter(a.out, engine="openpyxl") as w:
        for ten, df in sh.items():
            df.to_excel(w, sheet_name=ten, index=False)
    print(f"Đã ghi {a.out}: {a.n} sinh viên giả lập × 6 học kỳ")
    for ten, df in sh.items():
        tl = df["KQHT"].value_counts(normalize=True).reindex(KQHT).fillna(0)
        print(ten, " ".join(f"{k}={v:.1%}" for k, v in tl.items()))
