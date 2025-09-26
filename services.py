from models import SinhVien, MonHoc

def add_student(students, ma, ho_ten):
    sv = SinhVien(ma, ho_ten)
    try:
        students.append(sv)
    except Exception as ex:
        print("Lỗi:", ex)
    return sv

def add_subject(student, ma, ten, giua_ky, cuoi_ky, tin_chi):
    mon = MonHoc(ma, ten, giua_ky, cuoi_ky, tin_chi)
    student.danh_sach_mon.append(mon)

def find_student(students, ma):
    for sv in students:
        if sv.ma == ma:
            return sv
    return None

def delete_student(students, ma):
    return [sv for sv in students if sv.ma != ma]