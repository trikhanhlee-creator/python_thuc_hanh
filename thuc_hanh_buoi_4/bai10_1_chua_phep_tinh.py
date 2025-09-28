def cong(a, b):
    """Hàm cộng hai số."""
    return a + b

def tru(a, b):
    """Hàm trừ hai số."""
    return a - b

def nhan(a, b):
    """Hàm nhân hai số."""
    return a * b

def chia(a, b):
    """Hàm chia hai số. Nếu b = 0 sẽ raise lỗi."""
    if b == 0:
        raise ValueError("Không thể chia cho 0")
    return a / b