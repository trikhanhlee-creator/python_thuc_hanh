def tinh_bmi(can_nang, chieu_cao):
	"""Tính chỉ số BMI và phân loại theo chuẩn WHO."""
	if chieu_cao <= 0:
		raise ValueError("Chiều cao phải lớn hơn 0")
	bmi = can_nang / (chieu_cao ** 2)
	if bmi < 18.5:
		phan_loai = "Gầy"
	elif bmi < 25:
		phan_loai = "Bình thường"
	elif bmi < 30:
		phan_loai = "Thừa cân"
	else:
		phan_loai = "Béo phì"
	return bmi, phan_loai

chieu_cao = float(input("Nhập chiều cao (m): "))
can_nang = float(input("Nhập cân nặng (kg): "))

bmi, phan_loai = tinh_bmi(can_nang, chieu_cao)
print(f"Chỉ số BMI: {bmi:.2f}, Phân loại: {phan_loai}")