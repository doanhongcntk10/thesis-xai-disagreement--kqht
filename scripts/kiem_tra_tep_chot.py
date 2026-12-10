"""Kiểm tra tệp chốt cấu hình chưa bị sửa sau khi ghi (cùng cách tính sha256 như notebook, mục 12–13).

    python scripts/kiem_tra_tep_chot.py                       # mặc định results/cau_hinh_chot.json
    python scripts/kiem_tra_tep_chot.py duong_dan/cau_hinh_chot.json
"""
import hashlib
import json
import sys
from pathlib import Path

tep = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "results" / "cau_hinh_chot.json"
chot = json.loads(tep.read_text(encoding="utf-8"))
noi_dung = json.dumps({k: v for k, v in chot.items() if k not in ("thoi_diem", "sha256")}, ensure_ascii=False, sort_keys=True)
ma = hashlib.sha256(noi_dung.encode("utf-8")).hexdigest()
print(f"Tệp: {tep}")
print(f"Cấu hình đã chốt: {chot['cau_hinh']['Model']} | {chot['cau_hinh']['Bien the']} | {chot['cau_hinh']['Bo dac trung']}")
print(f"τ (xác suất TB 5 seed): {chot['tau_trung_binh']} | mã băm kết quả CV: {chot['ma_bam_cv'][:16]}…")
print(f"sha256 ghi trong tệp : {chot['sha256']}")
print(f"sha256 tính lại      : {ma}")
print("=> Tệp chốt NGUYÊN VẸN" if ma == chot["sha256"] else "=> Tệp chốt ĐÃ BỊ THAY ĐỔI")
sys.exit(0 if ma == chot["sha256"] else 1)
