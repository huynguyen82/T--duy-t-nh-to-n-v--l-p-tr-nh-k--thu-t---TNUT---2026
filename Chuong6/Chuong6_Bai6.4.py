"""Bai 6.4 - nhap_so_trong_doan(loi_nhac, a, b): hoi lai toi khi nhap so thuc
trong [a, b]; thong bao rieng cho loi "khong phai so" va "ngoai doan".

Chay    : python Chuong6_Bai6.4.py  (chay bo kiem thu roi cho nhap thu)
"""


def nhap_so_trong_doan(loi_nhac, a, b, nhap=input, bao=print):
    """Gia thiet: a <= b.
       Lap lai: goi nhap(loi_nhac) cho toi khi nhan duoc chuoi doi duoc sang
       so thuc nam trong [a, b]; moi lan sai goi bao(thong_bao) voi thong bao
       rieng cho loi 'khong phai so' va loi 'ngoai doan'.
       Tra ve: so thuc hop le (float)."""
    while True:
        chuoi = nhap(loi_nhac).strip().replace(',', '.')
        try:
            x = float(chuoi)
        except ValueError:
            bao(f'"{chuoi}" khong phai la so. Hay nhap lai.')
            continue
        if not a <= x <= b:
            bao(f'{x:g} nam ngoai doan [{a:g}, {b:g}]. Hay nhap lai.')
            continue
        return x


def mo_phong(cac_dau_vao):
    """Tra ve (ham_nhap_gia, danh_sach_thong_bao) de kiem thu."""
    con_lai = iter(cac_dau_vao)
    thong_bao = []
    return (lambda loi_nhac: next(con_lai)), thong_bao.append, thong_bao


import math

_dem = {'dat': 0, 'hong': 0}
IN_CHI_TIET = True


def dat_lai():
    """Dua bo dem ve 0 truoc mot luot kiem thu moi."""
    _dem['dat'] = _dem['hong'] = 0


def _ghi(dat, thong_bao):
    _dem['dat' if dat else 'hong'] += 1
    if IN_CHI_TIET:
        print(thong_bao)


def kiem_tra(mo_ta, thuc_te, mong_doi, sai_so=None):
    """Hieu ung phu: in ket qua mot ca kiem thu va cap nhat bo dem."""
    if sai_so is None:
        dat = (thuc_te == mong_doi)
    else:
        try:
            dat = math.isclose(thuc_te, mong_doi, abs_tol=sai_so)
        except TypeError:
            dat = False
    _ghi(dat, f'  DAT  | {mo_ta}' if dat else
         f'  HONG | {mo_ta}: nhan {thuc_te!r}, cho doi {mong_doi!r}')


def kiem_tra_gay_loi(mo_ta, ham, loai_loi, *doi_so):
    """Kiem tra rang ham(*doi_so) gay ra dung loai ngoai le loai_loi."""
    try:
        ham(*doi_so)
    except loai_loi:
        _ghi(True, f'  DAT  | {mo_ta}')
        return
    except Exception as e:
        _ghi(False, f'  HONG | {mo_ta}: gay ra {type(e).__name__} thay vi '
                    f'{loai_loi.__name__}')
        return
    _ghi(False, f'  HONG | {mo_ta}: khong gay ra ngoai le nao')


def tong_ket():
    """In tong so ca dat / hong; tra ve so ca hong."""
    print(f"Tong ket: {_dem['dat']} dat, {_dem['hong']} hong.")
    return _dem['hong']


def chay_kiem_thu():
    dat_lai()
    for dau_vao, mong_doi, so_loi in (
            (['abc', '-5', '7'], 7.0, 2),       # ca cua de
            (['0'], 0.0, 0),                    # BIEN x = a
            (['10'], 10.0, 0),                  # BIEN x = b
            (['10.001', '9,5'], 9.5, 1),        # ngay tren b; dau phay
            (['', 'nan', 'inf', ' 3 '], 3.0, 3)):
        nhap, ghi, tb = mo_phong(dau_vao)
        kq = nhap_so_trong_doan('So: ', 0, 10, nhap, ghi)
        kiem_tra(f'{dau_vao} -> {mong_doi}', kq, mong_doi)
        kiem_tra(f'{dau_vao}: {so_loi} lan bao loi', len(tb), so_loi)
    nhap, ghi, tb = mo_phong(['abc', '-5', '7'])
    nhap_so_trong_doan('So: ', 0, 10, nhap, ghi)
    kiem_tra('thong bao 1 la loi khong phai so', 'khong phai la so' in tb[0], True)
    kiem_tra('thong bao 2 la loi ngoai doan', 'ngoai doan' in tb[1], True)
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
    try:
        x = nhap_so_trong_doan('Nhap he so cong suat cos phi [0; 1]: ', 0, 1)
        print('Da nhan:', x)
    except (EOFError, StopIteration):
        print('(Khong co ban phim - bo qua phan nhap thu)')
