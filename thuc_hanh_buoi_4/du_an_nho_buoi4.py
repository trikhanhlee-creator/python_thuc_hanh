import random
import string

def generate_password(length, use_digits=True, use_special=True):
	chars = string.ascii_letters
	if use_digits:
		chars += string.digits
	if use_special:
		chars += string.punctuation
	if length <= 0 or not chars:
		return ''
	return ''.join(random.choice(chars) for _ in range(length))

def get_bool_input(prompt):
	while True:
		ans = input(prompt + ' (y/n): ').strip().lower()
		if ans in ['y', 'yes', 'c', 'co', 'có']:
			return True
		elif ans in ['n', 'no', 'khong', 'không']:
			return False
		else:
			print('Vui lòng nhập y (có) hoặc n (không).')

if __name__ == "__main__":
	try:
		length = int(input("Nhập độ dài mong muốn của mật khẩu: "))
	except ValueError:
		print("Độ dài không hợp lệ!")
		exit(1)
	use_digits = get_bool_input("Bạn có muốn bao gồm số không?")
	use_special = get_bool_input("Bạn có muốn bao gồm ký tự đặc biệt không?")
	password = generate_password(length, use_digits, use_special)
	print("Mật khẩu ngẫu nhiên của bạn là:", password)
