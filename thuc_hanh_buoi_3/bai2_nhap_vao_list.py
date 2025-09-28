so = input("Nhap cac so cach nhau boi dau cach: ")

# Tach chuoi thanh danh sach va chuyen sang so nguyen
danh_sach_so = []
for phan_tu in so.split(): #split() dung tach chuoi thanh danh sach cac chuoi con, cach nhau boi "1 hoac nhiu" dau cach
                    #Vi du: "5 12 3".split() -> ["5", "12", "3"]
    danh_sach_so.append(int(phan_tu))

# In danh sach
print(f"Danh sach: {danh_sach_so}")

# Tim so lon nhat va nho nhat
so_lon_nhat = max(danh_sach_so)
so_nho_nhat = min(danh_sach_so)

print(f"So lon nhat la: {so_lon_nhat}")
print(f"So nho nhat la: {so_nho_nhat}")