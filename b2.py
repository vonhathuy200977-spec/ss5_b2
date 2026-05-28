branch_count = int(input("Nhập số lượng chỉ nhánh: "))
class_count = int(input("Nhập số lớp học của một chi nhánh: "))
total_students = 0
for branch in range(1, branch_count + 1):
    print("\nChi nhánh (branch}")
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        print(f"Chi nhánh {branch} đúng là {total_students} học viên")
        print(f"-> Hệ thống hiển thị đúng {total_students} học viên")