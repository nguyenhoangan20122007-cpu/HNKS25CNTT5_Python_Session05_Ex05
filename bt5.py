
# - input: 
#     choice (int)
#     num_of_branch (int)
#     num_of_class (int)
#     num_of_stu (int)
# - output: menu, thông báo 

    
# - Vòng lặp for ngoài duyệt qua từng chi nhánh, vòng lặp for trong duyệt qua từng lớp của chi nhánh đó.
    

menu = ""
menu += "===== MENU =====\n"
menu += "1. Nhập dữ liệu và xem báo cáo thống kê\n"
menu += "2. Xem hướng dẫn sử dụng\n"
menu += "3. Thoát chương trình"
while True:
    print(menu)
    choice = int(input("Nhập lựa chọn của bạn: "))
    
    match choice:
        case 1:
            sum_stu = 0
            class_under_10_stu = ""
            max_stu = 0
            is_max = ""
            num_of_branch = int(input("Nhập số lượng chi nhánh: "))
            
            for branch in range(1, num_of_branch + 1):
                num_of_class = int(input(f"Nhập số lớp học của chi nhánh {branch}: "))
                
                for i in range(1, num_of_class + 1):
                    while True:
                        num_of_stu = int(input(f"Nhập số học viên đi học của lớp {i}: "))
                        if num_of_stu < 0:
                            print("Số học sinh không hợp lệ")
                        else:
                            break
                    sum_stu +=  num_of_stu
                    if num_of_stu < 10:
                        class_under_10_stu += f"lớp {i}, "
                    if num_of_stu > max_stu:
                        is_max = i
                        max_stu = num_of_stu
                
                print(f"Tổng số học viên chi nhánh {branch}: {sum_stu} học viên")
                print(f"Lớp học có số học sinh cao nhất: lớp {is_max}")
                if class_under_10_stu == "":
                    print("Không có lớp nào có tỷ lệ điểm danh thấp")
                else:
                    print(f"Các lớp có số lượng học sinh theo học < 10 là: {class_under_10_stu}")
                sum_stu = 0
                class_under_10_stu = ""
                max_stu = 0
                is_max = ""
                
        case 2:
            print("Tất cả dữ liệu bạ cần nhập đều phải là số nguyên!!!")
            print("Chương trình tính tổng số học viên của từng chi nhánh")
            print("Tìm ra chi nhánh có tổng số học viên cao nhất")
            print("Danh sách các lớp có sĩ số dưới 10 học viên")
            print("Thông báo nếu không có lớp nào dưới 10 học viên")
        case 3:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không tồn tại")