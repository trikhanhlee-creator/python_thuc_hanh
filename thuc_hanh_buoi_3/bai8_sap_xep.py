ds_nguoi = [
	("An", 20),
	("Bình", 18),
	("Cúc", 22),
	("Dũng", 19)
]

ds_sap_xep = sorted(ds_nguoi, key=lambda x: x[1])
print(ds_sap_xep)
