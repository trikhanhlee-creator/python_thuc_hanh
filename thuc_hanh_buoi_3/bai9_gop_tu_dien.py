dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 20, 'd': 4}

# Gộp hai từ điển, giá trị dict2 ưu tiên nếu trùng key
dict_merged = dict1.copy()
dict_merged.update(dict2)
print(dict_merged)
