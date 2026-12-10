"""Dự báo KQHT học kỳ sau và cảnh báo Chưa đạt — dùng độc lập với notebook.
Cần: numpy, pandas, scikit-learn (cùng phiên bản lúc huấn luyện), joblib.
    import du_bao_kqht as d
    goi = d.nap("mo_hinh_du_bao_KQHT.joblib")
    kq = d.du_bao(goi, df)   # df có cột GPA, Số môn trượt, RL (0–3), Chuyên cần, Hoàn cảnh gđ (0–2), GPA_change, TB_truot, Co_HK_truoc
Module KHÔNG kiểm tra dữ liệu: df phải đã được mã hóa và hợp lệ (kiểm tra bằng du_bao_hoc_vien / du_bao_tu_file trong notebook).
"""
import numpy as np, pandas as pd, joblib

def nap(duong_dan="mo_hinh_du_bao_KQHT.joblib"):
    return joblib.load(duong_dan)

def _suy_dien(he, gia_tri, lo=4000):
    mu = [np.interp(np.asarray(x, float), u, mf) for (u, mf), x in zip(he["vao"], gia_tri)]
    U, ra = he["U"], []
    for i in range(0, len(mu[0]), lo):
        m = [a[i:i + lo] for a in mu]; gop = np.zeros((len(m[0]), len(U)))
        for khoa, kl in he["luat"]:
            w = np.ones(len(m[0]))
            for k, a in zip(khoa, m):
                w = w * (a if k == 1 else 1 - a)
            gop = np.maximum(gop, np.minimum(w[:, None], he["mf_ra"][kl][None, :]))
        ra.append((gop * U).sum(1) / np.maximum(gop.sum(1), 1e-12))
    return np.concatenate(ra) if ra else np.array([])

def tinh_fuzzy_risk(goi, df):
    H = goi["he_mo"]; co = df["Co_HK_truoc"].values.astype(bool); n = len(df)
    hl = np.clip(_suy_dien(H["Học lực"], [df["GPA"], df["Số môn trượt"]]), 0, 1)
    hv = np.clip(_suy_dien(H["Hành vi"], [df["Chuyên cần"], df["RL"]]), 0, 1)
    tt = np.full(n, 0.5); risk = np.zeros(n)
    if co.any():
        tt[co] = np.clip(_suy_dien(H["Tiến trình"], [df["GPA_change"].values[co], df["TB_truot"].values[co]]), 0, 1)
        risk[co] = _suy_dien(H["Tổng hợp"], [hl[co], tt[co], hv[co]])
    if (~co).any():
        risk[~co] = _suy_dien(H["Học kỳ 1"], [hl[~co], hv[~co]])
    return np.round(np.clip(risk, 0, 100), 4)

def xac_suat(goi, df):
    df = df.copy(); df["Fuzzy_Risk_Score"] = tinh_fuzzy_risk(goi, df)
    return np.mean([m.predict_proba(np.clip(sc.transform(df[goi["cot"]]), 0, 1)) for m, sc in goi["mo_hinh"]], axis=0), df["Fuzzy_Risk_Score"].values

def du_bao(goi, df):
    P, frs = xac_suat(goi, df)
    Q = P * (goi["prior_moi"] / np.maximum(goi["prior_train"], 1e-12)); Q = Q / Q.sum(1, keepdims=True)
    khac = P.copy(); khac[:, 0] = -1
    nhan = np.where(P[:, 0] >= goi["tau"], 0, khac.argmax(1))
    return pd.DataFrame({"KQHT dự báo": [goi["thu_tu_kqht"][i] for i in nhan], "Cảnh báo CĐ": P[:, 0] >= goi["tau"],
                         "P(CĐ) mô hình (so với τ)": P[:, 0], "Ước lượng tỷ lệ CĐ thực tế": Q[:, 0], "Fuzzy Risk Score": frs}, index=df.index)
