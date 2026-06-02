parking_slot = []

while True:
    print("\n")
    print("=" * 50)
    print(" QUẢN LÝ BÃI XE - SMART PARKING ")
    print("=" * 50)
    print("1. Thêm mới xe vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (id)")
    print("4. Xóa xe khỏi bãi (khi xe ra)")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ").strip()
    
    if choice == '1':
        car_type = input("Nhập loại xe: ").strip()
        if car_type == "":
            print("Loại xe không được để trống!")
        else:
            owner = input("Nhập tên chủ xe: ").strip()
            if owner == "":
                print("Tên chủ xe không được để trống!")
            else:
                information = {
                    "id": len(parking_slot) + 1,
                    "type": car_type,
                    "owner": owner
                }
                parking_slot.append(information)
                print("Đã thêm xe vào bãi thành công!")

    elif choice == '2':
        if len(parking_slot) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            print(f"{'ID':<5} | {'Loại xe':<15} | {'Chủ xe':<15}")
            print("-" * 45)
            for car in parking_slot:
                print(f"{car['id']:<5} | {car['type']:<15} | {car['owner']:<15}")

    elif choice == '3':
        input_id = input("Nhập id bạn muốn tìm kiếm: ").strip()
        if not input_id.isdigit():
            print("Id phải là một số nguyên!")
        else:
            input_id = int(input_id)
            found = False
            for car in parking_slot:
                if car["id"] == input_id:
                    print(f"ID: {car['id']} | Loại: {car['type']} | Chủ xe: {car['owner']}")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy xe có ID [{input_id}]!")

    elif choice == '4':
        input_id = input("Nhập ID cần xóa khỏi bãi: ").strip()
        if not input_id.isdigit():
            print("Id phải là một số nguyên ")
        else:
            input_id = int(input_id)
            found = False
            for car in parking_slot:
                if car["id"] == input_id:
                    parking_slot.remove(input_id)
                    print(f"Đã xóa xe {id} thành công ")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy xe có {id} để xóa")

    elif choice == '5':
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")
