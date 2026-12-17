"""Bai 5.5 - dem_ky_tu(s) -> dict; in bang tan so giam dan, bang nhau theo chu cai.

Chay    : python Chuong5_Bai5.5.py
"""


def dem_ky_tu(s):
    """Gia thiet: s la chuoi.
       Tra ve: dict {ky_tu: so_lan}; chuoi rong -> {}.
       Hieu ung phu: khong co."""
    dem = {}
    for ky_tu in s:
        dem[ky_tu] = dem.get(ky_tu, 0) + 1
    return dem


def bang_tan_so(dem):
    """Tra ve danh sach dong bang, sap theo so lan giam dan, bang nhau thi
       theo ky tu tang dan."""
    thu_tu = sorted(dem.items(), key=lambda cap: (-cap[1], cap[0]))
    return [f'{repr(k):>5} | {n:>3}' for k, n in thu_tu]


if __name__ == '__main__':
    for s in ('abca', '', 'aaa'):
        print(repr(s), '->', dem_ky_tu(s))
    print('\n'.join(bang_tan_so(dem_ky_tu('dong co dien ba pha'))))
