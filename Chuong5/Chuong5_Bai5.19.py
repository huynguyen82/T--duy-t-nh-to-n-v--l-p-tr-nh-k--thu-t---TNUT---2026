"""Bai 5.19 - Doc tham so xu ly (nguong, pham vi, phan cach, don vi chuan) tu tep
JSON; thieu tham so -> mac dinh + canh bao.

Dau vao : du_lieu/do_nhiet.csv, du_lieu/cau_hinh.json
Chay    : python Chuong5_Bai5.19.py   (Enter de dung tep cau hinh mac dinh)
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

MAC_DINH = {'nguong': 85.0, 'pham_vi_hop_le': [-40.0, 200.0],
            'phan_cach': ';', 'don_vi_chuan': 'C'}


def doc_cau_hinh(ten_tep):
    """Tra ve (cau_hinh, canh_bao): cau_hinh du 4 khoa cua MAC_DINH;
       canh_bao la danh sach chuoi. Khong in, khong gay loi khi tep thieu."""
    cau_hinh = MAC_DINH.copy()           # ban sao: khong sua MAC_DINH
    canh_bao = []
    if not os.path.exists(ten_tep):
        canh_bao.append(f'Khong tim thay {ten_tep}: dung toan bo gia tri mac dinh')
        return cau_hinh, canh_bao
    with open(ten_tep, encoding='utf-8') as f:
        doc_duoc = json.load(f)
    for khoa, gia_tri_md in MAC_DINH.items():
        if khoa in doc_duoc:
            cau_hinh[khoa] = doc_duoc[khoa]
        else:
            canh_bao.append(f'Thieu "{khoa}": dung mac dinh {gia_tri_md}')
    if str(cau_hinh['don_vi_chuan']).upper() not in ['C', 'F', 'K']:
        canh_bao.append(f'don_vi_chuan "{cau_hinh["don_vi_chuan"]}" khong hop le:'
                        f' dung "{MAC_DINH["don_vi_chuan"]}"')
        cau_hinh['don_vi_chuan'] = MAC_DINH['don_vi_chuan']
    return cau_hinh, canh_bao


def tu_do_c(gia_tri, don_vi):
    """Quy doi do C sang don_vi ('C', 'F', 'K')."""
    dv = don_vi.upper()
    if dv == 'F':
        return gia_tri * 9 / 5 + 32
    if dv == 'K':
        return gia_tri + 273.15
    return gia_tri


def xu_ly(tep_so_lieu, tep_cau_hinh):
    """Tra ve (ket_qua, canh_bao); ket_qua la dict thong ke trong don vi chuan."""
    ch, canh_bao = doc_cau_hinh(tep_cau_hinh)
    du_lieu, nhat_ky = doc_tep(tep_so_lieu, tuple(ch['pham_vi_hop_le']),
                               ch['phan_cach'])
    gt = [gia_tri for thoi_diem, gia_tri in du_lieu]
    dv = ch['don_vi_chuan'].upper()
    ket_qua = {'nguong_C': ch['nguong'], 'don_vi': dv,
               'hop_le': len(gt), 'bi_loai': len(nhat_ky),
               'vuot_nguong': len([x for x in gt if x > ch['nguong']])}
    if len(gt) > 0:
        ket_qua['nho_nhat'] = round(tu_do_c(min(gt), dv), 2)
        ket_qua['lon_nhat'] = round(tu_do_c(max(gt), dv), 2)
        ket_qua['trung_binh'] = round(tu_do_c(sum(gt) / len(gt), dv), 2)
    return ket_qua, canh_bao


def in_ket_qua(tep_so_lieu, tep_cau_hinh):
    ket_qua, canh_bao = xu_ly(tep_so_lieu, tep_cau_hinh)
    for cb in canh_bao:
        print('CANH BAO:', cb)
    print(ket_qua)


if __name__ == '__main__':
    tep_ch = input('Tep cau hinh (Enter = du_lieu/cau_hinh.json): ').strip()
    if tep_ch == '':
        tep_ch = os.path.join('du_lieu', 'cau_hinh.json')
    in_ket_qua(os.path.join('du_lieu', 'do_nhiet.csv'), tep_ch)
