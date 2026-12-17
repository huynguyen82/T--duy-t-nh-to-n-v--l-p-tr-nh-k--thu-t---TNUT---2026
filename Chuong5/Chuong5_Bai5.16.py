"""Bai 5.16 - Bang quy tac va chuong trinh xu ly tep so lieu may bom B-12.

Ket qua : 4 hop le (12.5 / 12.8 / 47.16 / 13.4 m3/h), 5 bi loai, dong 12
          (999.9, cam bien S2) cach ly "nghi van"; in ti le % bi loai.
Chay    : python Chuong5_Bai5.16.py
"""


import os

SO_TRUONG = 4
HE_SO_QUY_DOI = {'m3/h': 1.0, 'l/s': 3.6}       # -> m3/h
MA_BAO_LOI = {999.9}
PHAN_CACH = ';'


def phan_loai_dong(dong):
    """Gia thiet: dong da bo khoang trang hai dau, khong rong, khong phai chu
       thich hay tieu de.
       Tra ve mot trong ba dang:
         ('hop_le', thoi_diem, luu_luong_m3h)
         ('loai', ly_do)
         ('nghi_van', ly_do)"""
    truong = [t.strip() for t in dong.split(PHAN_CACH)]
    if len(truong) < SO_TRUONG:
        return ('loai', 'thieu truong')
    thoi_diem, gt_txt, don_vi = truong[0], truong[1].replace(',', '.'), truong[2]
    if gt_txt == '':
        return ('loai', 'o trong')
    try:
        gia_tri = float(gt_txt)
    except ValueError:
        return ('loai', 'khong phai so')
    if gia_tri in MA_BAO_LOI:
        return ('nghi_van', f'ma bao loi {gia_tri} (cam bien {truong[3]})')
    if don_vi not in HE_SO_QUY_DOI:
        return ('loai', 'don vi la')
    gia_tri = gia_tri * HE_SO_QUY_DOI[don_vi]
    if gia_tri < 0:
        return ('loai', 'ngoai pham vi vat ly')
    return ('hop_le', thoi_diem, gia_tri)


def xu_ly_tep(ten_tep):
    """Tra ve (hop_le, bi_loai, nghi_van, so_dong_so_lieu):
         hop_le   : danh sach (so_dong, thoi_diem, luu_luong_m3h)
         bi_loai  : danh sach (so_dong, noi_dung, ly_do)
         nghi_van : danh sach (so_dong, noi_dung, ly_do)
       so_dong_so_lieu = so dong khong phai trong / chu thich / tieu de."""
    hop_le, bi_loai, nghi_van, da_gap = [], [], [], set()
    so_dong_so_lieu, da_qua_tieu_de = 0, False
    with open(ten_tep, encoding='utf-8') as f:
        for so_dong, dong in enumerate(f, start=1):
            dong = dong.strip()
            if not dong or dong.startswith('#'):
                continue
            if not da_qua_tieu_de:              # dong khong chu thich dau tien
                da_qua_tieu_de = True
                continue
            so_dong_so_lieu += 1
            kq = phan_loai_dong(dong)
            if kq[0] == 'loai':
                bi_loai.append((so_dong, dong, kq[1]))
            elif kq[0] == 'nghi_van':
                nghi_van.append((so_dong, dong, kq[1]))
            elif kq[1] in da_gap:
                bi_loai.append((so_dong, dong, 'trung thoi diem'))
            else:
                da_gap.add(kq[1])
                hop_le.append((so_dong, kq[1], kq[2]))
    return hop_le, bi_loai, nghi_van, so_dong_so_lieu


def bao_cao(ten_tep):
    """Tra ve danh sach dong bao cao (kem ti le phan tram du lieu bi loai)."""
    hop_le, bi_loai, nghi_van, n = xu_ly_tep(ten_tep)
    dong = [f'So dong so lieu: {n}', 'Hop le:']
    dong += [f'  dong {s:>2}  {td}  {v:.2f} m3/h' for s, td, v in hop_le]
    dong.append('Bi loai:')
    dong += [f'  dong {s:>2}  {ld:<22}| {nd}' for s, nd, ld in bi_loai]
    dong.append('Nghi van (cach ly, can kiem tra):')
    dong += [f'  dong {s:>2}  {ld:<22}| {nd}' for s, nd, ld in nghi_van]
    if n:
        dong.append(f'Ti le bi loai              : {len(bi_loai)}/{n}'
                    f' = {100 * len(bi_loai) / n:.1f} %')
        khong_dung = len(bi_loai) + len(nghi_van)
        dong.append(f'Ti le khong dung de tinh   : {khong_dung}/{n}'
                    f' = {100 * khong_dung / n:.1f} %')
    if hop_le:
        gt = [v for _, _, v in hop_le]
        dong.append(f'Luu luong TB (hop le)      : {sum(gt) / len(gt):.2f} m3/h')
    return dong


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print('\n'.join(bao_cao(os.path.join('du_lieu', 'may_bom_B12.csv'))))
