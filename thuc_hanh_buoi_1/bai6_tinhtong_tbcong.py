so_thu_nhat = float(input("So thu nhat la: "))
so_thu_hai = float(input("So thu hai la: "))
so_thu_ba = float(input("So thu ba la: "))

#cach 1:
#tong = so_thu_nhat + so_thu_hai + so_thu_ba
#trung_binh = tong / 3

#cach 2
#tong = sum((so_thu_nhat, so_thu_hai, so_thu_ba))
#trung_binh = tong / 3

#cach 3
numbers = [so_thu_nhat, so_thu_hai, so_thu_ba]

tong = sum(numbers)
trung_binh = tong / 3

print(f"Tong cua ba so {so_thu_nhat}, {so_thu_hai}, {so_thu_ba} la: ", tong)
print(f"Trung binh cong cua ba so {so_thu_nhat}, {so_thu_hai}, {so_thu_ba} la: ", trung_binh)