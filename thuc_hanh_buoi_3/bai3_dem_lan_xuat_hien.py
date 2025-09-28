danh_sach = input("Nhap cac phan tu cach nhau boi dau cach: ").split()

lan_xuat_hien = {}  #dictionary dem so lan xuat hien

for phan_tu in danh_sach:
    if phan_tu in lan_xuat_hien:
        lan_xuat_hien[phan_tu] += 1 #neu da co thi tang dem len 1
    else:
        lan_xuat_hien[phan_tu] = 1

print("So lan xuat hien cua moi phan tu:")
for phan_tu, so_lan in lan_xuat_hien.items():
    print(f"{phan_tu}: {so_lan} lan.")
