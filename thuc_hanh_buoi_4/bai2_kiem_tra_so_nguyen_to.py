# kiem_tra_so_nguyen_to
so = int(input("Nhap so nguyen: "))
def kiem_tra_so_nguyen_to(so):
    if so < 2:
        return False
    for i in range(2, int(so ** 0.5) + 1):
        if so % i == 0:
            return False
    return True

if kiem_tra_so_nguyen_to(so):
    print(f"{so} la so nguyen to")
else:
    print(f"{so} khong phai la so nguyen to")