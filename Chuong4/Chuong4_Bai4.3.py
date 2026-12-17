"""Bai 4.3 - Ham nhan voi 1 hoac 2 tham so: gia tri mac dinh va *args.

Chay    : python Chuong4_Bai4.3.py
"""


def nhan_mac_dinh(a, b=1):
    """Gia thiet: a, b la so. Tra ve a * b (b mac dinh 1 -> tra ve a)."""
    return a * b


def nhan_args(*cac_so):
    """Gia thiet: co 1 hoac 2 doi so, deu la so.
       Tra ve: tich cac doi so. Gay ra TypeError neu so doi so khac 1, 2."""
    if not 1 <= len(cac_so) <= 2:
        raise TypeError('nhan can 1 hoac 2 doi so')
    tich = 1
    for x in cac_so:
        tich *= x
    return tich


if __name__ == '__main__':
    for vao in [(3,), (3, 4), (3, 1), (0, 5)]:
        print(f'nhan{vao} =', nhan_mac_dinh(*vao), nhan_args(*vao))
