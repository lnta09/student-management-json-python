import json
import os
from models import SinhVien, MonHoc

DATA_FILE = "students.json"

def monhoc_from_dict(data):
    return MonHoc(
        data["ma"],
        data["ten"],
        data["giua_ky"],
        data["cuoi_ky"],
        data["tin_chi"]
    )

def sinhvien_from_dict(data):
    sv = SinhVien(data["ma"], data["ho_ten"])
    for mon_data in data["danh_sach_mon"]:
        sv.danh_sach_mon.append(monhoc_from_dict(mon_data))
    return sv

def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    if os.path.getsize(DATA_FILE) == 0:
        return []
    with open(DATA_FILE, "r", encoding="utf8") as f:
        data = json.load(f)
        return [sinhvien_from_dict(sv) for sv in data]

def save_students(students):
    try:
        with open(DATA_FILE, "w", encoding="utf8") as f:
            json.dump([sv.to_dict() for sv in students], f, ensure_ascii=False, indent=4)
    except Exception as ex:
        print("Lỗi: ", ex)