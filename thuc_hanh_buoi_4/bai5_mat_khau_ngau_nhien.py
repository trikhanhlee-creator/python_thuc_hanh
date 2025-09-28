import random
import string

def password(length):
	if length <= 0:
		return ''
	chars = string.ascii_letters + string.digits
			#string.ascii_letters: Chữ cái thường và hoa
			#string.digits: Chữ số
			#string.punctuation: Ký tự đặc biệt
	return ''.join(random.choice(chars) for _ in range(length))

print(f"Mat khau ngau nhien la: {password(8)}")