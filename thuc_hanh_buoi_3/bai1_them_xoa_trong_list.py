to_do_list = []

while True:
    print("\nChuc nang: ")
    print("1. Them cong viec moi.")
    print("2. Xem danh sach cong viec.")
    print("3. Xoa cong viec.")
    print("4. Thoat danh sach.")

    option = input("Nhap tu 1 den 4 de chon chuc nang: ")

    if option.lower() == "4":
        print("Da thoat!")
        break

    # Them cong viec
    if option == "1":

        while True:
            task = input("Nhap cong viec (hoac go 'thoat' de dung): ")

            if task.lower() == "thoat":
                print("Da ket thuc!")
                break

            to_do_list.append(task)
            print(f"Da them {task} vao danh sach:")

    # Xem danh sach
    elif option == "2":

        if not to_do_list:
            print("Chua co cong viec!")

        else:
            print("\nDanh sach cong viec:")

            for thu_tu, task in enumerate(to_do_list, start=1):
                print(f"{thu_tu}. {task}")

    # Xoa cong viec da hoan thanh
    elif option == "3":
        if not to_do_list:
            print("Khong co cong viec de xoa!")

        else:
            for thu_tu, task in enumerate(to_do_list, start=1):
                print(f"{thu_tu}. {task}")

            try:
                so_thu_tu = int(input("Nhap so thu tu cong viec da hoan thanh: "))
                if 1 <= so_thu_tu <= len(to_do_list):
                    xoa_task = to_do_list.pop(so_thu_tu - 1)
                    print(f"\nDa xoa: {xoa_task}")

                else:
                    print("So thu tu khong hop le.")

            except ValueError:
                print("Vui long nhap so hop le.")