# Lỗi chính: biến total_students được đặt ngoài vòng lặp chi nhánh nên tổng học viên 
# không được reset về 0 khi sang chi nhánh mới.


branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

result = ""

if branch_count <= 0 or class_count <= 0:
    print("Số lượng chi nhánh hoặc lớp học không hợp lệ")
else:
    for branch in range(1, branch_count + 1):
        print(f"\nChi nhánh {branch}")
        total_students = 0
        for classroom in range(1, class_count + 1):
            student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
            if (student_count <= 0):
                print("So luong hoc vien khong hop le")
                continue
            total_students += student_count
        result += f"Chi nhánh {branch}: {total_students} học viên\n"
    
print("\n-------Ket qua--------\n")
print(result)
    
    