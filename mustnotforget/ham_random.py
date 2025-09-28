# 1. random.randint(a, b): Trả về số nguyên ngẫu nhiên từ a đến b (cả a và b).
# 2. random.random(): Trả về số thực ngẫu nhiên trong khoảng [0.0, 1.0).
# 3. random.uniform(a, b): Trả về số thực ngẫu nhiên trong khoảng [a, b].
# 4. random.shuffle(list): Xáo trộn thứ tự các phần tử trong list.
# 5. random.sample(population, k): Lấy k phần tử ngẫu nhiên, không lặp lại, từ population.
# 6. random.choice(sequence): Chọn ngẫu nhiên một phần tử từ sequence (danh sách, chuỗi, v.v.).
import random

print("1. ", random.randint(1, 10))      # Số nguyên từ 1 đến 10
print("2. ", random.random())            # Số thực từ 0.0 đến <1.0
print("3. ", random.uniform(1, 5))       # Số thực từ 1 đến 5
lst = [1, 2, 3, 4]
random.shuffle(lst)
print("4. ", lst)                        # Danh sách đã bị xáo trộn
print("5. ", random.sample(lst, 2))      # Lấy 2 phần tử ngẫu nhiên từ lst
print("6. ", random.choice(lst))         # Chọn ngẫu nhiên một phần tử từ lst