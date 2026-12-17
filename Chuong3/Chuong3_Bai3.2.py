"""Bai 3.2 - Tong cac so nguyen to 2 < x < 1000 (= 76125); dem so phep chia.

Hai phien ban: thu moi uoc 2..x-1 / chi thu uoc le toi can bac hai.
Chay    : python Chuong3_Bai3.2.py
"""


def nguyen_to_v1(x):
    """Gia thiet: x nguyen >= 2.
       Tra ve: (la_nguyen_to, so_phep_chia) - thu moi uoc 2..x-1."""
    so_phep_chia = 0
    for uoc in range(2, x):
        so_phep_chia += 1
        if x % uoc == 0:
            return False, so_phep_chia
    return True, so_phep_chia


def nguyen_to_v2(x):
    """Gia thiet: x nguyen >= 2.
       Tra ve: (la_nguyen_to, so_phep_chia) - xu ly rieng uoc 2, sau do
               chi thu uoc le toi can bac hai cua x."""
    if x == 2:
        return True, 0
    so_phep_chia = 1
    if x % 2 == 0:
        return False, so_phep_chia
    uoc = 3
    while uoc * uoc <= x:
        so_phep_chia += 1
        if x % uoc == 0:
            return False, so_phep_chia
        uoc += 2
    return True, so_phep_chia


def tong_nguyen_to(kiem_tra, tu=3, den=1000):
    """Tra ve: (tong cac so nguyen to x voi tu <= x < den, tong so phep chia)."""
    tong, chia = 0, 0
    for x in range(tu, den):
        la_nt, so = kiem_tra(x)
        chia += so
        if la_nt:
            tong += x
    return tong, chia


if __name__ == '__main__':
    for ham in (nguyen_to_v1, nguyen_to_v2):
        tong, chia = tong_nguyen_to(ham)
        print(f'{ham.__name__}: tong = {tong}, so phep chia = {chia}')
