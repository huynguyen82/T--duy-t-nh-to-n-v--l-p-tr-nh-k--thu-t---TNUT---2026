"""Bai 3.1 - In chuoi gom n ky tu X (hai loi giai: while va for).

Dau vao : so nguyen n.
Dau ra  : mot dong gom n ky tu X (dong trong neu n <= 0).
Chay    : python Chuong3_Bai3.1.py
"""


def chuoi_x_while(n):
    """Gia thiet: n la so nguyen. Tra ve chuoi gom max(n, 0) ky tu 'X'."""
    ket_qua = ''
    dem = 0
    while dem < n:
        ket_qua += 'X'
        dem += 1
    return ket_qua


def chuoi_x_for(n):
    """Nhu chuoi_x_while, cai dat bang for."""
    ket_qua = ''
    for _ in range(n):        # range(0) va range(-5) deu rong
        ket_qua += 'X'
    return ket_qua


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    for n in (3, 1, 0, -5):
        print(f'n = {n:>2}: [{chuoi_x_while(n)}] [{chuoi_x_for(n)}]')
    while True:
        s = hoi('\nn (Enter de thoat): ')
        if s == '':
            break
        print(chuoi_x_for(int(s)))
