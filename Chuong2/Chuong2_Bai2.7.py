"""Bai 2.7 - So sanh so thuc theo ba tieu chi: ==, sai so tuyet doi, isclose.

Dau ra  : bang ket qua cho 4 cap (a, b) cua de bai.
Chay    : python Chuong2_Bai2.7.py
"""


import math


def so_sanh(a, b):
    """Tra ve tuple ba ket qua (a == b, abs(a - b) < 1e-9, isclose(a, b))."""
    return a == b, abs(a - b) < 1e-9, math.isclose(a, b)


CA = [('0.1+0.2', 0.1 + 0.2, '0.3', 0.3, (False, True, True)),
      ('1e9', 1e9, '1e9+1', 1e9 + 1, (False, False, True)),
      ('1e-10', 1e-10, '0.0', 0.0, (False, True, False)),
      ('2.0', 2.0, '2.0', 2.0, (True, True, True))]


def in_bang():
    """Hieu ung phu: in bang so sanh; tra ve so ca dung du kien."""
    print(f"{'Ca':>2} | {'a':>8} | {'b':>6} | {'==':>5} | {'tuyet doi':>9} |"
          f" {'isclose':>7}")
    dat = 0
    for so, (ta, a, tb, b, mong_doi) in enumerate(CA, start=1):
        kq = so_sanh(a, b)
        dat += kq == mong_doi
        print(f'{so:>2} | {ta:>8} | {tb:>6} | {kq[0]!s:>5} | {kq[1]!s:>9} |'
              f' {kq[2]!s:>7}')
    return dat


if __name__ == '__main__':
    in_bang()
