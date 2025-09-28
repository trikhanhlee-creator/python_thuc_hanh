def loai_bo_trung_lap(phan_tu):
	"""Loại bỏ phần tử trùng lặp khỏi danh sách và giữ nguyên thứ tự."""
	ket_qua = []
	da_gap = set()
	for x in phan_tu:
		if x not in da_gap:
			ket_qua.append(x)
			da_gap.add(x)
	return ket_qua

# Ví dụ sử dụng
ds = [1, 2, 3, 2, 4, 1, 5, 3, 6]
print(loai_bo_trung_lap(ds))
