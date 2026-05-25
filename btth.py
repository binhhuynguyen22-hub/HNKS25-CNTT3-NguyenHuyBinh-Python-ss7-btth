option = 0
raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026
while option != 4:
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    option = int(input("Nhập lựa chọn của bạn (1-4):"))

    match option:
        case 1:
            print(raw_input)
        case 2:
            full_name = raw_input.split(";")[0].strip().title()
            birth_year = raw_input.split(";")[1].strip()
            print("[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]: ")
            print(f"Họ và tên: {full_name}")
            print(f"Tuổi hiện tại {int(current_year) - int(birth_year)}")
        case 3:
            full_name = raw_input.split(";")[0].strip().title()
            birth_year = raw_input.split(";")[1].strip()
            name_part = full_name.split()
            sur_name = name_part[0]
            middle_name = name_part[1]
            main_name = name_part[2]

            email = (f"{sur_name[0]}"f"{middle_name[0]}"f"{main_name}""@company.com").lower()
            member_id =f"{main_name.upper()}{birth_year[-2:]}"

            print("=========================================")
            print("           THẺ THÀNH VIÊN MỚI            ")
            print("=========================================")
            print(f"Họ và tên: {full_name}")
            print(f"Mã ID: {member_id}")
            print(f"Email: {email}")
        case 4:
            print("Chương trình đã dừng")
        case _:
            print("lựa chọn không hợp lệ, vui lòng nhập lại")