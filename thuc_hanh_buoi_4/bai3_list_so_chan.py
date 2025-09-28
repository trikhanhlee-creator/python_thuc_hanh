
# Hàm nhận vào một danh sách và trả về danh sách mới chỉ chứa các số chẵn
def lay_so_chan(danh_sach):
    ket_qua = []
    for so in danh_sach:
        if so % 2 == 0:
            ket_qua.append(so)
    return ket_qua

so = input("Nhap vao danh sach cac so, cach nhau boi dau cach: ")
danh_sach = list(map(int, so.split()))

print(f"Danh sach so chan la: {lay_so_chan(danh_sach)}")