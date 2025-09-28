tu_dien = {
    "apple": "qua tao",
    "banana": "qua chuoi",
    "cat": "con meo",
    "dog": "con cho",
    "school": "truong hoc"
}

# Nguoi dung nhap tu tieng Anh
word = input("Nhap tu tieng Anh: ").lower()

# Tra cuu trong tu dien
if word in tu_dien:
    print("Nghia tieng Viet:", tu_dien[word])
else:
    print("Xin loi, tu nay chua co trong tu dien.")

    lua_chon = input("Ban co muon them tu moi khong? (co/khong): ").lower()
    if lua_chon == "co":
        nghia = input("Nhap nghia tieng Viet cua tu: ")
        tu_dien[word] = nghia
        print("Da them thanh cong!")
        
    else:
        print("Khong them tu moi.")