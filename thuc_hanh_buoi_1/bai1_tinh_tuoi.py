from datetime import date

ten = input("Moi nhap ho ten: ")
nam_sinh = int(input("Moi nhap nam sinh: "))

print(f"Xin chao {ten}, ban {date.today().year - nam_sinh} tuoi!")