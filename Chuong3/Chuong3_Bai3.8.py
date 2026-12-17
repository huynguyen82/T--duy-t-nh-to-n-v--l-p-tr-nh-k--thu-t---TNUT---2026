"""Bai 3.8 - Day Collatz voi gioi han an toan 10 000 buoc.

Dau vao : so nguyen duong n.
Dau ra  : day gia tri va so buoc; hoac thong bao vuot gioi han.
Chay    : python Chuong3_Bai3.8.py
"""


GIOI_HAN = 10_000


def collatz(n, gioi_han=GIOI_HAN):
    """Gia thiet: n nguyen duong.
       Tra ve: (day, da_dung) - day cac gia tri tu n; da_dung True neu
               day ve 1, False neu da thuc hien gioi_han buoc ma chua ve 1.
       Hieu ung phu: khong co."""
    day = [n]
    so_buoc = 0
    while n != 1 and so_buoc < gioi_han:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        day.append(n)
        so_buoc += 1
    return day, n == 1


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    while True:
        s = hoi('n (Enter de thoat): ')
        if s == '':
            break
        day, ok = collatz(int(s))
        if ok:
            print(day, f'-> {len(day) - 1} buoc')
        else:
            print('Qua gioi han an toan', GIOI_HAN, 'buoc ma chua ve 1')
