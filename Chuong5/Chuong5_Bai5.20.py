"""Bai 5.20 (TH4) - Doc, lam sach, thong ke, ghi CSV/JSON va ve do thi so lieu
dong co DC-01 (nhiet do, dong dien, do rung).

Dau vao : du_lieu/dong_co_DC01.csv
Dau ra  : du_lieu/ket_qua_5_20/so_lieu_sach.csv, nhat_ky_loi.csv,
          thong_ke.json, do_thi_DC01.png
Can     : matplotlib (pip install matplotlib)
Chay    : python Chuong5_Bai5.20.py
"""


import csv
import json
import os

I_DM = 50.0
TRUONG_SO = ('nhiet_do', 'dong_dien', 'do_rung')
DON_VI = {'nhiet_do': 'do C', 'dong_dien': 'A', 'do_rung': 'mm/s'}
PHAM_VI = {'nhiet_do': (-40.0, 200.0), 'dong_dien': (0.0, 500.0),
           'do_rung': (0.0, 50.0)}
NGUONG = {'nhiet_do': 95.0, 'dong_dien': 1.2 * I_DM, 'do_rung': 7.1}


def phan_loai(t, i, v, i_dm=I_DM):
    """Trang thai dong co theo quy tac muc 3.1.4 (so sanh ngat)."""
    if t > 120 or i > 1.5 * i_dm:
        return 'SU CO'
    if t > 95 or i > 1.2 * i_dm or v > 7.1:
        return 'CANH BAO'
    if t > 80 or v > 4.5:
        return 'THEO DOI'
    return 'BINH THUONG'


def phan_tich_dong(dong):
    """Tra ve (ban_ghi, None) neu hop le, voi ban_ghi la dict
       {'thoi_diem', 'nhiet_do', 'dong_dien', 'do_rung'};
       hoac (None, ly_do) neu dong bi loai."""
    truong = [t.strip() for t in dong.split(';')]
    if len(truong) < 1 + len(TRUONG_SO):
        return None, 'thieu truong'
    ban_ghi = {'thoi_diem': truong[0]}
    for ten, txt in zip(TRUONG_SO, truong[1:]):
        txt = txt.replace(',', '.')
        if txt == '':
            return None, f'o trong: {ten}'
        try:
            gia_tri = float(txt)
        except ValueError:
            return None, f'khong phai so: {ten}'
        thap, cao = PHAM_VI[ten]
        if not thap <= gia_tri <= cao:
            return None, f'ngoai pham vi: {ten}'
        ban_ghi[ten] = gia_tri
    return ban_ghi, None


def doc_so_lieu(ten_tep):
    """Tra ve (du_lieu, nhat_ky): du_lieu la danh sach ban ghi hop le (dict),
       nhat_ky la danh sach (so_dong, noi_dung, ly_do).
       Gay ra FileNotFoundError neu tep khong ton tai."""
    du_lieu, nhat_ky, da_gap, qua_tieu_de = [], [], set(), False
    with open(ten_tep, encoding='utf-8') as f:
        for so_dong, dong in enumerate(f, start=1):
            dong = dong.strip()
            if not dong or dong.startswith('#'):
                continue
            if not qua_tieu_de:
                qua_tieu_de = True
                continue
            ban_ghi, ly_do = phan_tich_dong(dong)
            if ban_ghi is None:
                nhat_ky.append((so_dong, dong, ly_do))
            elif ban_ghi['thoi_diem'] in da_gap:
                nhat_ky.append((so_dong, dong, 'trung thoi diem'))
            else:
                da_gap.add(ban_ghi['thoi_diem'])
                du_lieu.append(ban_ghi)
    return du_lieu, nhat_ky


def thong_ke(du_lieu):
    """Tra ve {truong: {'nho_nhat', 'lon_nhat', 'trung_binh', 'vuot_nguong',
       'nguong', 'don_vi'}} cho 3 truong so; {} neu du_lieu rong."""
    if not du_lieu:
        return {}
    kq = {}
    for ten in TRUONG_SO:
        gt = [bg[ten] for bg in du_lieu]
        kq[ten] = {'nho_nhat': min(gt), 'lon_nhat': max(gt),
                   'trung_binh': round(sum(gt) / len(gt), 3),
                   'vuot_nguong': len([x for x in gt if x > NGUONG[ten]]),
                   'nguong': NGUONG[ten], 'don_vi': DON_VI[ten]}
    return kq


def ghi_ket_qua(thu_muc, du_lieu, nhat_ky, tk):
    """Gia thiet: thu_muc da ton tai.
       Hieu ung phu: ghi so_lieu_sach.csv, nhat_ky_loi.csv, thong_ke.json
       vao thu_muc (ghi de neu da co). Tra ve danh sach duong dan."""
    tep = [os.path.join(thu_muc, 'so_lieu_sach.csv'),
           os.path.join(thu_muc, 'nhat_ky_loi.csv'),
           os.path.join(thu_muc, 'thong_ke.json')]
    with open(tep[0], 'w', encoding='utf-8', newline='') as f:
        ghi = csv.DictWriter(f, delimiter=';', lineterminator='\n',
                             fieldnames=['thoi_diem', 'nhiet_do', 'dong_dien',
                                         'do_rung', 'trang_thai'])
        ghi.writeheader()
        for bg in du_lieu:
            dong = bg.copy()                 # khong sua ban ghi goc
            dong['trang_thai'] = phan_loai(bg['nhiet_do'], bg['dong_dien'],
                                           bg['do_rung'])
            ghi.writerow(dong)
    with open(tep[1], 'w', encoding='utf-8', newline='') as f:
        ghi = csv.DictWriter(f, delimiter=';', lineterminator='\n',
                             fieldnames=['so_dong', 'ly_do', 'noi_dung'])
        ghi.writeheader()
        for so_dong, noi_dung, ly_do in nhat_ky:
            ghi.writerow({'so_dong': so_dong, 'ly_do': ly_do,
                          'noi_dung': noi_dung})
    with open(tep[2], 'w', encoding='utf-8') as f:
        json.dump({'so_dong_hop_le': len(du_lieu), 'so_dong_bi_loai': len(nhat_ky),
                   'thong_ke': tk}, f, ensure_ascii=False, indent=2)
    return tep


def ve_do_thi(du_lieu, ten_tep_anh):
    """Hieu ung phu: ve 3 do thi (T, I, V theo thoi gian) co duong nguong,
       nhan truc co don vi; luu ra ten_tep_anh. Tra ve doi tuong Figure."""
    import matplotlib.pyplot as plt
    phut = []                       # so phut ke tu 08:00, tu chuoi 'HH:MM'
    for bg in du_lieu:
        hh_mm = bg['thoi_diem'][-5:]
        phut.append(int(hh_mm[:2]) * 60 + int(hh_mm[3:]) - 8 * 60)
    hinh, truc = plt.subplots(3, 1, figsize=(9, 8), sharex=True)
    for ax, ten in zip(truc, TRUONG_SO):
        ax.plot(phut, [bg[ten] for bg in du_lieu], 'o-', label=ten)
        ax.axhline(NGUONG[ten], color='red', linestyle='--',
                   label=f'nguong {NGUONG[ten]:g} {DON_VI[ten]}')
        ax.set_ylabel(f'{ten} ({DON_VI[ten]})')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper left')
    truc[-1].set_xlabel('Thoi gian ke tu 08:00 (phut), ngay 20/11/2026')
    truc[0].set_title('Dong co DC-01 - so lieu da lam sach')
    hinh.tight_layout()
    hinh.savefig(ten_tep_anh, dpi=120)
    return hinh


if __name__ == '__main__':
    du_lieu, nhat_ky = doc_so_lieu(os.path.join('du_lieu', 'dong_co_DC01.csv'))
    print('Hop le:', len(du_lieu), '| bi loai:', len(nhat_ky))
    for so_dong, noi_dung, ly_do in nhat_ky:
        print(f'  dong {so_dong:>2}: {ly_do:<24} | {noi_dung}')
    tk = thong_ke(du_lieu)
    for ten, d in tk.items():
        print(ten, d)
    thu_muc = os.path.join('du_lieu', 'ket_qua_5_20')
    for duong in ghi_ket_qua(thu_muc, du_lieu, nhat_ky, tk):
        print('Da ghi', duong)
    ve_do_thi(du_lieu, os.path.join(thu_muc, 'do_thi_DC01.png'))
    print('Da ve', os.path.join(thu_muc, 'do_thi_DC01.png'))
