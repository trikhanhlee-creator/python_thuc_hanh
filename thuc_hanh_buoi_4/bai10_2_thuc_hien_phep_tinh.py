import bai10_1_chua_phep_tinh

a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))

print(f"{a} + {b} = {bai10_1_chua_phep_tinh.cong(a, b)}")
print(f"{a} - {b} = {bai10_1_chua_phep_tinh.tru(a, b)}")
print(f"{a} * {b} = {bai10_1_chua_phep_tinh.nhan(a, b)}")
print(f"{a} / {b} = {bai10_1_chua_phep_tinh.chia(a, b)}")