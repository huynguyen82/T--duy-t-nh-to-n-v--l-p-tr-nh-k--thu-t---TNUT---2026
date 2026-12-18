"""Bai 4.3 - Ham nhan voi 1 hoac 2 tham so: gia tri mac dinh va *args.

Chay    : python Chuong4_Bai4.3.py
"""


def nhan_mac_dinh(a, b=1):
    """Gia thiet: a, b la so. Tra ve a * b (b mac dinh 1 -> tra ve a)."""
    return a * b


def nhan_args(*cac_so):
    """Gia thiet: co 1 hoac 2 doi so, deu la so.
       Tra ve: tich cac doi so. Gay ra TypeError neu so doi so khac 1, 2."""
    if len(cac_so) < 1 or len(cac_so) > 2:
        raise TypeError('nhan can 1 hoac 2 doi so')
    tich = 1
    for x in cac_so:
        tich *= x
    return tich


print('nhan(3)    =', nhan_mac_dinh(3), nhan_args(3))
print('nhan(3, 4) =', nhan_mac_dinh(3, 4), nhan_args(3, 4))
print('nhan(3, 1) =', nhan_mac_dinh(3, 1), nhan_args(3, 1))
print('nhan(0, 5) =', nhan_mac_dinh(0, 5), nhan_args(0, 5))
