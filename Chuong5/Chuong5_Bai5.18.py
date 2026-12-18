"""Bai 5.18 - Gop cac tep do_nhiet_<ma>.csv trong mot thu muc, in bang tong hop.

Dau vao : du_lieu/nhieu_tep/
Chay    : python Chuong5_Bai5.18.py   (Enter de dung thu muc mac dinh)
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


TIEN_TO = 'do_nhiet_'
HAU_TO = '.csv'


def tim_tep(thu_muc):
    """Tra ve danh sach (ma, duong_dan) cua cac tep khop mau, sap theo ma."""
    ket_qua = []
    for ten in os.listdir(thu_muc):
        if ten.startswith(TIEN_TO) and ten.endswith(HAU_TO):
            ma = ten[len(TIEN_TO):-len(HAU_TO)]
            ket_qua.append((ma, os.path.join(thu_muc, ten)))
    return sorted(ket_qua)


def tong_hop(thu_muc, nguong=85.0):
    """Tra ve danh sach dict, moi thiet bi mot dict: ma, hop_le, bi_loai,
       trung_binh, lon_nhat (None neu khong co dong hop le), vuot_nguong."""
    bang = []
    for ma, duong in tim_tep(thu_muc):
        du_lieu, nhat_ky = doc_tep(duong)
        gt = [gia_tri for thoi_diem, gia_tri in du_lieu]
        dong = {'ma': ma, 'hop_le': len(gt), 'bi_loai': len(nhat_ky),
                'trung_binh': None, 'lon_nhat': None,
                'vuot_nguong': len([x for x in gt if x > nguong])}
        if len(gt) > 0:
            dong['trung_binh'] = sum(gt) / len(gt)
            dong['lon_nhat'] = max(gt)
        bang.append(dong)
    return bang


def in_bang(bang):
    """Hieu ung phu: in bang tong hop."""
    if len(bang) == 0:
        print('Khong co tep nao khop mau do_nhiet_<ma>.csv')
        return
    print(f"{'Ma':<6}{'Hop le':>7}{'Bi loai':>8}{'TB (C)':>9}{'Max (C)':>9}{'Vuot':>6}")
    for d in bang:
        tb = '-' if d['trung_binh'] is None else f"{d['trung_binh']:.2f}"
        mx = '-' if d['lon_nhat'] is None else f"{d['lon_nhat']:.2f}"
        print(f"{d['ma']:<6}{d['hop_le']:>7}{d['bi_loai']:>8}{tb:>9}{mx:>9}"
              f"{d['vuot_nguong']:>6}")


if __name__ == '__main__':
    thu_muc = input('Thu muc so lieu (Enter = du_lieu/nhieu_tep): ').strip()
    if thu_muc == '':
        thu_muc = os.path.join('du_lieu', 'nhieu_tep')
    in_bang(tong_hop(thu_muc))
