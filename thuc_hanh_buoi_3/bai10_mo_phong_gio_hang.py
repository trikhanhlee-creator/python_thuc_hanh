def hien_thi_gio_hang(gio_hang):
	if not gio_hang:
		print("Giỏ hàng trống.")
	else:
		print("Giỏ hàng hiện tại:")
		for sp, sl in gio_hang.items():
			print(f"- {sp}: {sl}")

def them_san_pham(gio_hang):
	ten = input("Nhập tên sản phẩm: ").strip()
	try:
		sl = int(input("Nhập số lượng: "))
	except ValueError:
		print("Số lượng không hợp lệ!")
		return
	if ten in gio_hang:
		gio_hang[ten] += sl
	else:
		gio_hang[ten] = sl
	print(f"Đã thêm {sl} {ten} vào giỏ hàng.")

def main():
	gio_hang = {}
	while True:
		print("\n1. Thêm sản phẩm\n2. Xem giỏ hàng\n3. Thoát")
		chon = input("Chọn chức năng: ").strip()
		if chon == '1':
			them_san_pham(gio_hang)
		elif chon == '2':
			hien_thi_gio_hang(gio_hang)
		elif chon == '3':
			print("Kết thúc chương trình.")
			break
		else:
			print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
	main()