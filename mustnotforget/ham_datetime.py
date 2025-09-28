# 1. datetime.datetime.now(): Lấy ngày giờ hiện tại.
# 2. datetime.datetime.today(): Lấy ngày giờ hiện tại (giống now()).
# 3. datetime.datetime.strptime(str, format): Chuyển chuỗi thành đối tượng datetime theo định dạng.
# 4. datetime.datetime.strftime(format): Đổi datetime thành chuỗi theo định dạng.
# 5. datetime.datetime(year, month, day, hour=0, minute=0, second=0): Tạo đối tượng datetime mới.
# 6. datetime.date.today(): Lấy ngày hiện tại (không có giờ).
# 7. datetime.date(year, month, day): Tạo đối tượng ngày.
# 8. datetime.timedelta(days=0, hours=0, ...): Đối tượng khoảng thời gian (dùng để cộng/trừ ngày giờ).
# 9. datetime.datetime.fromtimestamp(ts): Tạo datetime từ timestamp (số giây từ 1/1/1970).
# 10. datetime.datetime.timestamp(): Lấy timestamp của đối tượng datetime.

import datetime

# 1. Lấy ngày giờ hiện tại
now = datetime.datetime.now()
print("1. Bây giờ là:", now)

# 2. Lấy ngày giờ hiện tại bằng today()
today_dt = datetime.datetime.today()
print("2. datetime.datetime.today():", today_dt)

# 3. Chuyển chuỗi thành datetime
chuoi = "21/09/2025 15:30:00"
dt2 = datetime.datetime.strptime(chuoi, "%d/%m/%Y %H:%M:%S")
print("3. Chuyển chuỗi thành datetime:", dt2)

# 4. Chuyển datetime thành chuỗi theo định dạng
str_time = now.strftime("%d/%m/%Y %H:%M:%S")
print("4. Định dạng chuỗi:", str_time)

# 5. Tạo đối tượng datetime mới
dt = datetime.datetime(2025, 9, 21, 15, 30, 0)
print("5. Tạo datetime mới:", dt)

# 6. Lấy ngày hiện tại (không có giờ)
today = datetime.date.today()
print("6. Hôm nay là:", today)

# 7. Tạo đối tượng ngày
date_obj = datetime.date(2025, 9, 21)
print("7. Tạo đối tượng ngày:", date_obj)

# 8. Tính toán với timedelta
delta = datetime.timedelta(days=3, hours=5)
ngay_sau = now + delta
print("8. 3 ngày 5 giờ sau:", ngay_sau)

# 9. Lấy timestamp từ datetime
ts = now.timestamp()
print("9. Timestamp hiện tại:", ts)

# 10. Tạo datetime từ timestamp
dt_from_ts = datetime.datetime.fromtimestamp(ts)
print("10. Datetime từ timestamp:", dt_from_ts)