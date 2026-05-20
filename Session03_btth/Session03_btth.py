while True:
    quantity = int(input("Nhập số lượng nhân viên: "))
    for item in range(1,quantity + 1,1):
        print(f"Nhân viên: {item}")
        name = input("Tên nhân viên: ")
        work_day = int(input("Nhập số ngày đi làm: "))
        if work_day < 20 :
            status = " Cần cải thiện chuyên cần "
        else:
            status = "Nhân viên chuyên cần tốt "
        print("Thông tin nhân viên: ")
        print(f"Tên {name}")
        print(f"Số ngày đi làm: {work_day}")
        print(f"{status}")
    n = input("Tiếp tục chương trình? (y/n): ").lower()
    if n != "y":
        print("Kết thúc chương trình")
        break