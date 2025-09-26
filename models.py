class MonHoc:
    def __init__(self, ma, ten, giua_ky, cuoi_ky, tin_chi):
        self.ma = ma
        self.ten = ten
        self.giua_ky = giua_ky
        self.cuoi_ky = cuoi_ky
        self.tin_chi = tin_chi
        self.gpa_mon = (0.4 * giua_ky + 0.6 * cuoi_ky)

    def to_dict(self):
        return {
            "ma": self.ma,
            "ten": self.ten,
            "giua_ky": self.giua_ky,
            "cuoi_ky": self.cuoi_ky,
            "tin_chi": self.tin_chi,
            "gpa_mon": self.gpa_mon
        }


class SinhVien:
    def __init__(self, ma, ho_ten):
        self.ma = ma
        self.ho_ten = ho_ten
        self.danh_sach_mon = []

    def tinh_gpa(self):
        tong_diem = 0
        tong_tin_chi = 0
        for mon in self.danh_sach_mon:
            tong_diem += mon.gpa_mon * mon.tin_chi
            tong_tin_chi += mon.tin_chi
        return tong_diem / tong_tin_chi if tong_tin_chi > 0 else 0

    def to_dict(self):
        return {
            "ma": self.ma,
            "ho_ten": self.ho_ten,
            "danh_sach_mon": [mon.to_dict() for mon in self.danh_sach_mon],
            "gpa_tong": self.tinh_gpa()
        }