"""Bai 5.17 - Ghi ket qua lam sach ra bao_cao.csv, nhat_ky_loi.csv, tom_tat.json;
khong ghi de tep da co (os.path.exists + che do 'x').

Dau vao : du_lieu/do_nhiet.csv
Dau ra  : du_lieu/ket_qua_5_17/ (chay lan hai se bao loi, khong ghi de)
Chay    : python Chuong5_Bai5.17.py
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


import json

NGUONG = 85.0
TEN_TEP_RA = ('bao_cao.csv', 'nhat_ky_loi.csv', 'tom_tat.json')


def tom_tat(du_lieu, nhat_ky, nguong, tep_nguon):
    """Tra ve dict cac chi so thong ke (gia tri None neu khong co du lieu)."""
    gt = [v for _, v in du_lieu]
    return {
        'tep_nguon': tep_nguon, 'don_vi': 'C', 'nguong': nguong,
        'so_dong_hop_le': len(du_lieu), 'so_dong_bi_loai': len(nhat_ky),
        'nho_nhat': round(min(gt), 2) if gt else None,
        'lon_nhat': round(max(gt), 2) if gt else None,
        'trung_binh': round(sum(gt) / len(gt), 2) if gt else None,
        'so_lan_vuot_nguong': sum(1 for v in gt if v > nguong),
    }


def ghi_ba_tep(thu_muc, du_lieu, nhat_ky, nguong, tep_nguon):
    """Hieu ung phu: tao 3 tep TEN_TEP_RA trong thu_muc.
       Gay ra FileExistsError (va KHONG ghi tep nao) neu bat ky tep nao
       trong ba tep da ton tai."""
    os.makedirs(thu_muc, exist_ok=True)
    duong = [os.path.join(thu_muc, ten) for ten in TEN_TEP_RA]
    da_co = [d for d in duong if os.path.exists(d)]
    if da_co:
        raise FileExistsError('Tep da ton tai, khong ghi de: ' + ', '.join(da_co))
    with open(duong[0], 'x', encoding='utf-8', newline='') as f:
        f.write('thoi_diem;nhiet_do;trang_thai\n')
        for thoi_diem, gia_tri in du_lieu:
            trang_thai = 'VUOT' if gia_tri > nguong else 'OK'
            f.write(f'{thoi_diem};{gia_tri:.2f};{trang_thai}\n')
    with open(duong[1], 'x', encoding='utf-8', newline='') as f:
        f.write('so_dong;ly_do;noi_dung\n')
        for so_dong, noi_dung, ly_do in nhat_ky:
            f.write(f'{so_dong};{ly_do};"{noi_dung}"\n')
    with open(duong[2], 'x', encoding='utf-8') as f:
        json.dump(tom_tat(du_lieu, nhat_ky, nguong, tep_nguon), f,
                  ensure_ascii=False, indent=2)
    return duong


def chay(tep_nguon, thu_muc):
    """Doc, lam sach, ghi ba tep; bao loi than thien neu tep da ton tai."""
    du_lieu, nhat_ky = doc_tep(tep_nguon)
    try:
        for d in ghi_ba_tep(thu_muc, du_lieu, nhat_ky, NGUONG, tep_nguon):
            print('Da ghi', d)
    except FileExistsError as e:
        print('LOI:', e)
        print('-> Xoa hoac doi ten cac tep cu, hoac chon thu muc khac.')


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    chay(os.path.join('du_lieu', 'do_nhiet.csv'),
         os.path.join('du_lieu', 'ket_qua_5_17'))
