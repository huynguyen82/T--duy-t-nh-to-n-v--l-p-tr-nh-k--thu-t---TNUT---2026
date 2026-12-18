"""Bai 5.11 - Chuong trinh thu (vai tro thu_hinh_hoc.py) cho module hinh_hoc.py.

Can     : hinh_hoc.py cung thu muc.
Chay    : python Chuong5_Bai5.11.py   (kiem thu cac ham)
          python hinh_hoc.py          (chay khoi __main__ cua module)
"""


import math
import hinh_hoc


dem_ca = [0, 0]                 # [so ca DAT, so ca HONG]


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """In DAT/HONG cho mot ca kiem thu (khuon mau muc 4.6.3)."""
    if thuc_te == mong_doi:
        dem_ca[0] = dem_ca[0] + 1
        print(f'DAT  : {mo_ta}')
    else:
        dem_ca[1] = dem_ca[1] + 1
        print(f'HONG : {mo_ta} -> nhan {thuc_te}, cho doi {mong_doi}')


def tong_ket():
    """In tong so ca dat / hong; tra ve so ca hong."""
    print(f'Tong ket: {dem_ca[0]} dat, {dem_ca[1]} hong.')
    return dem_ca[1]


def kiem_thu_hinh_hoc():
    dem_ca[0] = dem_ca[1] = 0
    kiem_tra('dien_tich_tron(0) = 0', hinh_hoc.dien_tich_tron(0), 0.0)
    kiem_tra('dien_tich_tron(1) = pi',
             math.isclose(hinh_hoc.dien_tich_tron(1), math.pi), True)
    kiem_tra('chu_vi_tron(0) = 0', hinh_hoc.chu_vi_tron(0), 0.0)
    kiem_tra('chu_vi_tron(1) = 2 pi',
             math.isclose(hinh_hoc.chu_vi_tron(1), 2 * math.pi), True)
    kiem_tra('the_tich_cau(0) = 0', hinh_hoc.the_tich_cau(0), 0.0)
    kiem_tra('the_tich_cau(1) = 4/3 pi',
             math.isclose(hinh_hoc.the_tich_cau(1), 4 / 3 * math.pi), True)
    try:
        hinh_hoc.dien_tich_tron(-1)
        kiem_tra('dien_tich_tron(-1) gay ValueError', 'khong loi', 'ValueError')
    except ValueError:
        kiem_tra('dien_tich_tron(-1) gay ValueError', 'ValueError', 'ValueError')
    try:
        hinh_hoc.chu_vi_tron(-1)
        kiem_tra('chu_vi_tron(-1) gay ValueError', 'khong loi', 'ValueError')
    except ValueError:
        kiem_tra('chu_vi_tron(-1) gay ValueError', 'ValueError', 'ValueError')
    try:
        hinh_hoc.the_tich_cau(-1)
        kiem_tra('the_tich_cau(-1) gay ValueError', 'khong loi', 'ValueError')
    except ValueError:
        kiem_tra('the_tich_cau(-1) gay ValueError', 'ValueError', 'ValueError')
    kiem_tra('the_tich_tru(0, 5) = 0', hinh_hoc.the_tich_tru(0, 5), 0.0)
    kiem_tra('the_tich_tru(1, 2) = 2 pi',
             math.isclose(hinh_hoc.the_tich_tru(1, 2), 2 * math.pi), True)
    try:
        hinh_hoc.the_tich_tru(1, -2)
        kiem_tra('the_tich_tru(1, -2) gay ValueError', 'khong loi', 'ValueError')
    except ValueError:
        kiem_tra('the_tich_tru(1, -2) gay ValueError', 'ValueError', 'ValueError')
    return tong_ket()


if __name__ == '__main__':
    kiem_thu_hinh_hoc()
