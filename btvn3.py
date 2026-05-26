order_list = ["GE001", "GE002", "GE003"]
while True:
    print('''===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình''')
    choice=int(input("Nhập vào lựa chọn của bạn"))
    match choice:
        case 1:
            print('Danh sách đơn hàng hiện tại')
            for i in order_list:
                print(i)
            if(len(order_list)==0):
                print('Danh sách trống')
        case 2:
            new_id=input('Nhập mã đơn hàng mới').strip().upper()
            order_list.append(new_id)
        case 3:
            
            delete_id = input('Nhập mã đơn hàng cần xoá').strip().upper()
            if delete_id in order_list:
                order_list.remove(delete_id)
                print(f" Đã xóa đơn hàng {delete_id}")
            else:
                print('Không tìm thấy mã đơn hàng cần xoá')
        case 4:
            print('Thoát chương trình')
            break
        case _:
            print("Lựa chọn không hợp lệ")
                