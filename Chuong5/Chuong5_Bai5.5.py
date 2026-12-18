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
    cap = []
    for ky_tu, so_lan in dem.items():
        cap.append([-so_lan, ky_tu])      # so am: sap tang = so lan giam
    cap.sort()
    dong = []
    for am_so_lan, ky_tu in cap:
        dong.append(f"'{ky_tu}'".rjust(5) + f' | {-am_so_lan:>3}')
    return dong


if __name__ == '__main__':
    for s in ['abca', '', 'aaa']:
        print(f"'{s}' ->", dem_ky_tu(s))
    for dong in bang_tan_so(dem_ky_tu('dong co dien ba pha')):
        print(dong)
