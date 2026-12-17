"""Bai 5.14 - Chuong trinh muc 5.10.2 (lam sach so lieu nhiet do) chay tren tep
du_lieu/do_nhiet.csv (20 dong, du moi loai loi cua bang quy tac 5.11).

Dau ra  : bao cao thong ke + nhat ky dong bi loai; trung binh 5 dong dau.
Chay    : python Chuong5_Bai5.14.py
"""


import os.path

PHAM_VI_HOP_LE = (-40.0, 200.0)      # do C
PHAN_CACH = ';'


def quy_doi_ve_do_c(gia_tri, don_vi):
    """Gia thiet: gia_tri la so thuc; don_vi la chuoi.
       Tra ve: gia tri quy doi ra do C, hoac None neu don vi khong
               nhan dang duoc."""
    dv = don_vi.strip().upper()
    if dv == 'C':
        return gia_tri
    if dv == 'F':
        return (gia_tri - 32) * 5 / 9
    if dv == 'K':
        return gia_tri - 273.15
    return None


def phan_tich_dong(dong, pham_vi=PHAM_VI_HOP_LE, phan_cach=PHAN_CACH):
    """Gia thiet: dong la mot chuoi da bo khoang trang hai dau.
       Tra ve: tuple (thoi_diem, nhiet_do_C) neu dong hop le,
               hoac tuple (None, ly_do) neu dong khong hop le."""
    truong = dong.split(phan_cach)
    if len(truong) < 3:
        return (None, 'thieu truong')
    thoi_diem = truong[0].strip()
    gia_tri_txt = truong[1].strip().replace(',', '.')
    don_vi = truong[2]
    if gia_tri_txt == '':
        return (None, 'o trong')
    try:
        gia_tri = float(gia_tri_txt)
    except ValueError:
        return (None, 'khong phai so')
    gia_tri = quy_doi_ve_do_c(gia_tri, don_vi)
    if gia_tri is None:
        return (None, 'don vi la')
    if not (pham_vi[0] <= gia_tri <= pham_vi[1]):
        return (None, 'ngoai pham vi vat ly')
    return (thoi_diem, gia_tri)


def doc_tep(ten_tep, pham_vi=PHAM_VI_HOP_LE, phan_cach=PHAN_CACH):
    """Gia thiet: ten_tep tro toi mot tep CSV co dong tieu de (dong 1).
       Tra ve: tuple (du_lieu, nhat_ky_loi) voi du_lieu la danh sach
               (thoi_diem, nhiet_do_C), nhat_ky_loi la danh sach
               (so_dong, noi_dung, ly_do).
       Gay ra FileNotFoundError neu tep khong ton tai."""
    if not os.path.exists(ten_tep):
        raise FileNotFoundError(f'Khong tim thay tep: {ten_tep}')
    du_lieu, nhat_ky, da_gap = [], [], set()
    with open(ten_tep, 'r', encoding='utf-8') as f:
        for so_dong, dong in enumerate(f, start=1):
            dong = dong.strip()
            if not dong or dong.startswith('#') or so_dong == 1:
                continue
            thoi_diem, gia_tri = phan_tich_dong(dong, pham_vi, phan_cach)
            if thoi_diem is None:
                nhat_ky.append((so_dong, dong, gia_tri))
                continue
            if thoi_diem in da_gap:
                nhat_ky.append((so_dong, dong, 'trung thoi diem'))
                continue
            da_gap.add(thoi_diem)
            du_lieu.append((thoi_diem, gia_tri))
    return du_lieu, nhat_ky


def in_bao_cao(du_lieu, nhat_ky, nguong):
    """Hieu ung phu: in bao cao thong ke va nhat ky loi ra man hinh."""
    gia_tri = [v for _, v in du_lieu]
    print(f'Dong hop le : {len(du_lieu)}')
    print(f'Dong bi loai: {len(nhat_ky)}')
    if gia_tri:
        vuot = sum(1 for v in gia_tri if v > nguong)
        print(f'Nho nhat    : {min(gia_tri):.2f} do C')
        print(f'Lon nhat    : {max(gia_tri):.2f} do C')
        print(f'Trung binh  : {sum(gia_tri)/len(gia_tri):.2f} do C')
        print(f'Vuot nguong : {vuot} lan')
    else:
        print('Khong co du lieu hop le')
    if nhat_ky:
        print('\nNhat ky dong bi loai:')
        for so_dong, noi_dung, ly_do in nhat_ky:
            print(f'  dong {so_dong:>4}: {ly_do:<22} | {noi_dung}')


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    du_lieu, nhat_ky = doc_tep(os.path.join('du_lieu', 'do_nhiet.csv'))
    in_bao_cao(du_lieu, nhat_ky, nguong=85.0)
    nam_dau = [v for _, v in du_lieu[:5]]
    print(f'\nTrung binh 5 dong hop le dau: {sum(nam_dau) / len(nam_dau):.2f} do C')
