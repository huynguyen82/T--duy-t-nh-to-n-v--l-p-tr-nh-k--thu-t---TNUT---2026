"""Bai 6.4 - nhap_so_trong_doan(loi_nhac, a, b): hoi lai toi khi nhap so thuc
trong [a, b]; thong bao rieng cho loi "khong phai so" va "ngoai doan".

Chay    : python Chuong6_Bai6.4.py  (chay bo kiem thu roi cho nhap thu)
"""


def nhap_so_trong_doan(loi_nhac, a, b, dau_vao=None, nhat_ky=None):
    """Gia thiet: a <= b.
       Lap lai viec hoi cho toi khi nhan duoc chuoi doi duoc sang so thuc
       nam trong [a, b]; moi lan sai in mot thong bao rieng cho loi
       'khong phai so' va loi 'ngoai doan'.
       dau_vao: None -> hoi bang input; danh sach -> lay lan luot pop(0).
       nhat_ky: None -> chi in; danh sach -> them tung thong bao loi vao.
       Tra ve: so thuc hop le (float)."""
    while True:
        if dau_vao is None:
            chuoi = input(loi_nhac)
        else:
            chuoi = dau_vao.pop(0)
            print(loi_nhac + chuoi)          # in lai de thay nhu nguoi go
        chuoi = chuoi.strip().replace(',', '.')
        try:
            x = float(chuoi)
        except ValueError:
            thong_bao = f'"{chuoi}" khong phai la so. Hay nhap lai.'
            print(thong_bao)
            if nhat_ky is not None:
                nhat_ky.append(thong_bao)
            continue
        if not a <= x <= b:
            thong_bao = f'{x:g} nam ngoai doan [{a:g}, {b:g}]. Hay nhap lai.'
            print(thong_bao)
            if nhat_ky is not None:
                nhat_ky.append(thong_bao)
            continue
        return x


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


CA_KIEM_THU = [
    # [danh sach go vao, ket qua mong doi, so lan bao loi]
    [['abc', '-5', '7'], 7.0, 2],          # ca cua de
    [['0'], 0.0, 0],                       # BIEN x = a
    [['10'], 10.0, 0],                     # BIEN x = b
    [['10.001', '9,5'], 9.5, 1],           # ngay tren b; dau phay
    [['', 'nan', 'inf', ' 3 '], 3.0, 3],   # ba dau vao "gan nhu so"
]


def chay_kiem_thu():
    dat_lai()
    for dau_vao, mong_doi, so_loi in CA_KIEM_THU:
        mo_ta = str(dau_vao)              # ghi lai truoc khi pop lam rong
        nhat_ky = []
        kq = nhap_so_trong_doan('So: ', 0, 10, dau_vao.copy(), nhat_ky)
        kiem_tra(f'{mo_ta} -> {mong_doi}', kq, mong_doi)
        kiem_tra(f'{mo_ta}: {so_loi} lan bao loi', len(nhat_ky), so_loi)
    nhat_ky = []
    nhap_so_trong_doan('So: ', 0, 10, ['abc', '-5', '7'], nhat_ky)
    kiem_tra('thong bao 1 la loi khong phai so', 'khong phai la so' in nhat_ky[0], True)
    kiem_tra('thong bao 2 la loi ngoai doan', 'ngoai doan' in nhat_ky[1], True)
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
    try:
        x = nhap_so_trong_doan('Nhap he so cong suat cos phi [0; 1]: ', 0, 1)
        print('Da nhan:', x)
    except EOFError:
        print('(Khong co ban phim - bo qua phan nhap thu)')
