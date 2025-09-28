so_a = int(input("So a la: "))
so_b = int(input("So b la: "))

print(f"Truoc khi hoan doi: \na = {so_a} \nb = {so_b}")

#cach 1: dung bien tmp
#tmp = so_a
#so_a = so_b
#so_b = tmp

#cach 2: KHONG dung bien tmp
so_a, so_b = so_b, so_a

print(f"Sau khi hoan doi: \na = {so_a} \nb = {so_b}")