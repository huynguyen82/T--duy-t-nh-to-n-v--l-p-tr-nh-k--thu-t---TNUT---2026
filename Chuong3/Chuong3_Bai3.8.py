"""Bai 3.8 - Day Collatz voi gioi han an toan 10 000 buoc.

Dau vao : so nguyen duong n - nhap tu ban phim.
Dau ra  : day gia tri va so buoc; hoac thong bao vuot gioi han.
Chay    : python Chuong3_Bai3.8.py
"""


GIOI_HAN = 10000

n = int(input('n = '))
day = [n]
so_buoc = 0
while n != 1 and so_buoc < GIOI_HAN:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    day.append(n)
    so_buoc += 1
if n == 1:
    print(day, '->', so_buoc, 'buoc')
else:
    print('BAO LOI: qua gioi han an toan', GIOI_HAN, 'buoc ma day chua ve 1')
