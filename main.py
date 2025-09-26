from storage import load_students, save_students
import services


def main():
    students = load_students()

    while True:
        print("\n===== MENU =====")
        print("1. Thêm sinh viên")
        print("2. Thêm môn học cho sinh viên")
        print("3. Xem danh sách sinh viên")
        print("4. Xóa sinh viên")
        print("0. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            ma = input("Mã SV: ")
            ho_ten = input("Họ tên: ")
            services.add_student(students, ma, ho_ten)
            save_students(students)
            print("✔ Đã thêm sinh viên.")

        elif choice == "2":
            ma = input("Mã SV: ")
            sv = services.find_student(students, ma)
            if not sv:
                print("❌ Không tìm thấy sinh viên.")
                continue
            print(f"Tên sinh viên: {sv.ho_ten}")
            ma_mon = input("Mã môn: ")
            ten = input("Tên môn: ")
            giua_ky = float(input("Điểm giữa kỳ: "))
            cuoi_ky = float(input("Điểm cuối kỳ: "))
            tin_chi = int(input("Số tín chỉ: "))
            services.add_subject(sv, ma_mon, ten, giua_ky, cuoi_ky, tin_chi)
            save_students(students)
            print("✔ Đã thêm môn học.")

        elif choice == "3":
            for sv in students:
                print(f"\nMã số sinh viên: {sv.ma} \nHọ tên: {sv.ho_ten} "
                      f"\nGPA: {sv.tinh_gpa():.2f} \nDanh sách môn: ")
                for mon in sv.danh_sach_mon:
                    print(f"\tMã môn học: {mon.ma}"
                          f"\n\t\tTên môn học: {mon.ten}"
                          f"\n\t\tGiữa kỳ: {mon.giua_ky}"
                          f"\n\t\tCuối kỳ: {mon.cuoi_ky}"
                          f"\n\t\tSố tín chỉ: {mon.tin_chi}"
                          f"\n\t\tGPA: {mon.gpa_mon:.2f}")

        elif choice == "4":
            ma = input("Mã SV cần xóa: ")
            students = services.delete_student(students, ma)
            save_students(students)
            print("✔ Đã xóa sinh viên.")

        elif choice == "0":
            break

        else:
            print("❌ Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()