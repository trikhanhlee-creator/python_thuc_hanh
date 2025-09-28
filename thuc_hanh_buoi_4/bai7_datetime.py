import datetime

def hien_tai():
    now = datetime.datetime.now()
    thu = ["Thu Hai", "Thu Ba", "Thu Tu", "Thu Nam", "Thu Sau", "Thu Bay", "Chu Nhat"]
    thu_hien_tai = thu[now.weekday()]
    print(f"{thu_hien_tai}, {now.day:02d}/{now.month:02d}/{now.year}, {now.hour:02d}:{now.minute:02d}:{now.second:02d}")

print("Hien tai la:")
hien_tai()