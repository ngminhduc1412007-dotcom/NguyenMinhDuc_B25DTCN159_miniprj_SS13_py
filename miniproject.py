parking_lot = []
next_id = 1

while True:
    print('''
==============================================
        QUẢN LÝ BÃI XE - SMART PARKING
==============================================
    1. Check-in (Đăng ký xe vào)
    2. Báo cáo tồn kho (Hiển thị danh sách)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xử lý xe ra & Tính phí)
    5. Thoát chương trình
==============================================
''')
    choice = input("Mời bạn chọn chức năng (1-5): ")
    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap lai!")
        continue
    choice = int(choice)
    match choice:
        case 1:
            print("\n===== CHECK-IN XE =====")
            while True:
                plate = input("- Nhập biển số: ").strip()
                if plate == "":
                    print("[Lỗi]: Biển số không được để trống!")
                    continue
                is_exist = False
                for vehicle in parking_lot:
                    if vehicle["plate"].lower() == plate.lower():
                        is_exist = True
                        break
                if is_exist:
                    print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                else:
                    break

            while True:
                vehicle_type = input("- Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
                if vehicle_type not in ["1", "2"]:
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                else:
                    vehicle_type = int(vehicle_type)
                    break

            while True:
                entry_time = input("Nhập giờ vào (0-24): ").strip()
                if not entry_time.isdigit():
                    print("[Lỗi]: Giờ vào phải là số!")
                    continue
                entry_time = int(entry_time)
                if 0 <= entry_time <= 24:
                    break
                print("[Lỗi]: Giờ vào phải từ 0 đến 24!")

            parking_lot.append({
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            })
            print(f"[Thành công]: Xe [{plate}] đã được đăng ký vào bãi.")
            next_id += 1

        case 2:
            print("\n===== DANH SÁCH XE ĐANG ĐỖ =====")
            if len(parking_lot) == 0:
                print("[Thông báo]: Bãi xe hiện đang trống!")
            else:
                print("-" * 60)
                print(f"{'ID':<5}{'BIỂN SỐ':<15}{'LOẠI XE':<15}{'GIỜ VÀO':<10}")
                print("-" * 60)
                for vehicle in parking_lot:
                    if vehicle["type"] == 1:
                        vehicle_name = "Xe máy"
                    else:
                        vehicle_name = "Ô tô"

                    print(f"{vehicle['id']:<5}"
                        f"{vehicle['plate']:<15}"
                        f"{vehicle_name:<15}"
                        f"{vehicle['entry_time']:<10}")
        case 3:
            print("\n===== TÌM KIẾM XE =====")
            plate = input("Nhập biển số cần tìm: ").strip()
            found = False
            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    print("\n[Thông tin xe]")
                    print(vehicle)
                    found = True
                    break

            if not found:
                print(f"[Lỗi]: Không tìm thấy biển số [{plate}] trong hệ thống!")

        case 4:
            print("\n===== CHECK-OUT XE =====")
            plate = input("Nhập biển số xe: ").strip()
            found_vehicle = None
            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    found_vehicle = vehicle
                    break

            if found_vehicle is None:
                print(f"[Lỗi]: Không tìm thấy biển số [{plate}] trong hệ thống!")
                continue

            while True:
                exit_time = input("Nhập giờ ra: ").strip()
                if not exit_time.isdigit():
                    print("[Lỗi]: Giờ ra phải là số!")
                    continue

                exit_time = int(exit_time)
                if exit_time < found_vehicle["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                else:
                    break

            parking_hours = exit_time - found_vehicle["entry_time"]
            if found_vehicle["type"] == 1:
                rate = 5000
                vehicle_name = "Xe máy"
            else:
                rate = 15000
                vehicle_name = "Ô tô"

            total_fee = parking_hours * rate
            
            print("\n========== HÓA ĐƠN ==========")
            print(f"- Biển số: {found_vehicle['plate']}")
            print(f"- Loại xe: {vehicle_name}")
            print(f"- Giờ vào: {found_vehicle['entry_time']}")
            print(f"- Giờ ra: {exit_time}")
            print(f"- Số giờ gửi: {parking_hours}")
            print(f"=> Tổng phí: {total_fee:,} VNĐ")
            print("=============================")
            parking_lot.remove(found_vehicle)
            print(f"[Thành công]: Xe [{plate}] đã hoàn tất check-out.")

        case 5:
            print("Thoát chương trình...!")
            break

        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")