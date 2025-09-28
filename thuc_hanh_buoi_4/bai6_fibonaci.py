def fibonacii(so_n):
    a, b = 0, 1
    for i in range(so_n):
        a, b = b, a + b
        print(a, end= ' ')

so_n = int(input("So n la: "))
fibonacii(so_n)
