diem_sv = {'An': 8, 'Bình': 7.5, 'Cúc': 9}

print("Sinh viên có điểm từ 8 trở lên:")
for ten, diem in diem_sv.items():
	if diem >= 8:
		print(ten)
