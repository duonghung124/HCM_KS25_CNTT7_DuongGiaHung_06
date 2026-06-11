
Bookings = [
        {"id":"BK001","name_room":"Phòng thảo luận A","department":"Phòng Marketing","time_start":"9","time_end":"12","total_time":"3","classify":"Tiêu chuẩn"}
    ]
def display_list():
    if not Bookings:
        print("Chưa có lượt đặt")
        return
    print("-"*60)
    print(f"{'Mã phòng:':>10}"
          f"{'Tên phòng họp':>10}"
          f"{'Phòng ban đặt':>10}"
          f"{'giờ bắt đầu':>10}"
          f"{'giờ kết thúc':>10}"
          f"{'tổng giờ':>10}"
          f"{'phân loại khung giờ':>10}"
           )
    for room in Bookings:
        print(f"{room['id']:>10}"
              f"{room['name_room']:>10}"
              f"{room['department']:>10}"
              f"{room['time_start']:>10}"
              f"{room['time_end']:>10}"
              f"{room['total_time']:>10}"
              f"{room['classifi']:>10}"
              )

def add_room():
    id_room = input("nhập id phòng mới(BK...): ")
    new_room = input("Nhập tên phòng mới: ")
    department_new = input("Nhập phòng mới: ")
    time_start_new = input("Nhập thời gian bắt đầu mới: ")
    time_end_new = input("nhập thời gian kết thúc mới: ")
    total_time_new = input("Nhập thời gian tổng: ")
    classify_new = input("nhập phân loại khung giờ: ")

    new_booking = [
        id_room = id,
        new_room = name_room,
        department_new = department,
        time_start_new = time_start,
        time_end_new = time_end,
        total_time_new = total_time,
        classify_neư = classify
    ]
    Bookings.append(new_booking)
    print("bạn đã nhập thành công")

def delete_room():
    if not Bookings:
        print("danh sách phòng trống")
        return
    id_delete = input("nhập vào id phòng muốn hủy: ")
    if id_delete.lower() == id:
        Bookings.remove(id)
    else:
        print("không tìm thấy mã phòng")

def find_room():
    if not Bookings:
        print("danh sách phòng trống")
        return
    id_find = input("nhập mã phòng cần tìm: ")
    if id_find.lower() == id:
        display_list()
    else:
        print("không tìm thấy mã phòng")
    while True:
            print("="*60)
            print("1. Hiển thị danh sách lịch đặt")
            print("2. Đăng kí lịch đặt phòng mới")
            print("3. cập nhật thông tin lịch hẹn")
            print("4. Hủy lịch đặt phòng")
            print("5. Tìm kiếm lịch đặt phòng")
            print("6. Thống kê mật độ sử dụng")
            print("7. phân loại khung giờ tự động")
            print("8. Thoát chương trình")
            print("="*60)
            choice = input("Nhập vào lựa chọn(1-8): ")
            match choice:
                case "1":
                    display_list()
                case "2":
                    add_room()
                case "3":
                    pass
                case "4":
                    delete_room()
                case "5":
                    find_room()
                case "6":
                    pass
                case "7":
                    pass
                case "8":
                    print("thoát chương trình!")
                    break