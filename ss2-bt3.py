print("===== HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN =====")

# Nhập dữ liệu
patient_name = input("Nhập họ tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))

# KIỂM TRA DỮ LIỆU LỖI

# Kiểm tra tên rỗng hoặc chỉ chứa khoảng trắng
if patient_name.strip() == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

# Kiểm tra tuổi không hợp lệ
elif patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

# PHÂN LUỒNG BỆNH NHÂN
else:

    # Trẻ em dưới 6 tuổi
    if patient_age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

    # Người cao tuổi từ 80 tuổi trở lên
    elif patient_age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

    # Các trường hợp còn lại
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

    # IN PHIẾU KHÁM
    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
    print("Họ tên bệnh nhân:", patient_name)
    print("Tuổi:", patient_age)
    print("Kết quả phân luồng:")
    print(result)