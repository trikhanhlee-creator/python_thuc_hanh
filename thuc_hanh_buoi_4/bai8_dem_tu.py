def dem_tu(chuoi):
	return len(chuoi.split())

cau = input("Nhap cau: ")
print(f"So luong tu trong cau: {dem_tu(cau)}")