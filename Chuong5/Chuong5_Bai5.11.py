"""Bai 5.11 - Chuong trinh thu (vai tro thu_hinh_hoc.py) cho module hinh_hoc.py.

Can     : hinh_hoc.py cung thu muc.
Chay    : python Chuong5_Bai5.11.py   (kiem thu cac ham)
          python hinh_hoc.py          (chay khoi __main__ cua module)
"""


import math
import hinh_hoc


_ket_qua = {'dat': 0, 'hong': 0}


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """Hieu ung phu: in DAT/HONG cho mot ca kiem thu va cap nhat bo dem."""
    if thuc_te == mong_doi:
        _ket_qua['dat'] += 1
        print(f'  DAT  | {mo_ta}')
    else:
        _ket_qua['hong'] += 1
        print(f'  HONG | {mo_ta}: nhan {thuc_te!r}, cho doi {mong_doi!r}')


def tong_ket():
    """In tong so ca dat / hong va tra ve so ca hong."""
    print(f"Tong ket: {_ket_qua['dat']} dat, {_ket_qua['hong']} hong.")
    return _ket_qua['hong']


def kiem_thu_hinh_hoc():
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    for ten, ham, r1 in (('dien_tich_tron', hinh_hoc.dien_tich_tron, math.pi),
                         ('chu_vi_tron', hinh_hoc.chu_vi_tron, 2 * math.pi),
                         ('the_tich_cau', hinh_hoc.the_tich_cau, 4 / 3 * math.pi)):
        kiem_tra(f'{ten}(0) = 0', ham(0), 0.0)
        kiem_tra(f'{ten}(1)', math.isclose(ham(1), r1), True)
        try:
            ham(-1)
            kiem_tra(f'{ten}(-1) gay ValueError', 'khong loi', 'ValueError')
        except ValueError:
            kiem_tra(f'{ten}(-1) gay ValueError', 'ValueError', 'ValueError')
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
