"""Bai 5.8 - Bang hai chieu: trung_binh_hang, trung_binh_cot, chuyen_vi,
o_lon_nhat; xu ly bang rong, mot hang, bang khong vuong (ValueError).

Chay    : python Chuong5_Bai5.8.py
"""


def _kiem_tra_chu_nhat(bang):
    """Gay ra ValueError neu cac hang cua bang khong cung do dai."""
    for hang in bang:
        if len(hang) != len(bang[0]):
            raise ValueError('Bang khong vuong (cac hang khac so cot)')


def trung_binh_hang(bang):
    """Gia thiet: bang la danh sach cac danh sach so (co the rang cua).
       Tra ve: danh sach tb tung hang (hang rong -> None); bang rong -> []."""
    return [sum(h) / len(h) if h else None for h in bang]


def trung_binh_cot(bang):
    """Gia thiet: bang chu nhat (cac hang cung do dai).
       Tra ve: danh sach tb tung cot; bang rong -> [].
       Gay ra ValueError neu bang khong vuong."""
    if not bang:
        return []
    _kiem_tra_chu_nhat(bang)
    return [sum(hang[j] for hang in bang) / len(bang)
            for j in range(len(bang[0]))]


def chuyen_vi(bang):
    """Gia thiet: bang chu nhat. Tra ve bang MOI n x m; bang rong -> [].
       Gay ra ValueError neu bang khong vuong."""
    if not bang:
        return []
    _kiem_tra_chu_nhat(bang)
    return [[hang[j] for hang in bang] for j in range(len(bang[0]))]


def o_lon_nhat(bang):
    """Gia thiet: bang la danh sach cac danh sach so (co the rang cua).
       Tra ve: (chi_so_hang, chi_so_cot, gia_tri) cua o lon nhat; neu co
               nhieu o bang nhau, lay o gap dau tien (theo hang, roi cot);
               None neu bang khong co o nao."""
    tot_nhat = None
    for i, hang in enumerate(bang):
        for j, v in enumerate(hang):
            if tot_nhat is None or v > tot_nhat[2]:
                tot_nhat = (i, j, v)
    return tot_nhat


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


def chay_kiem_thu():
    dem_ca[0] = dem_ca[1] = 0
    MAU = [[78.2, 81.5, 96.4], [72.0, 88.1, 91.3], [79.8, 84.2, 86.0]]
    tb_hang = [round(v, 2) for v in trung_binh_hang(MAU)]
    tb_cot = [round(v, 2) for v in trung_binh_cot(MAU)]
    kiem_tra('mau: tb hang', tb_hang, [85.37, 83.8, 83.33])
    kiem_tra('mau: tb cot', tb_cot, [76.67, 84.6, 91.23])
    kiem_tra('mau: o lon nhat', o_lon_nhat(MAU), (0, 2, 96.4))
    kiem_tra('mau: chuyen vi hang 0', chuyen_vi(MAU)[0], [78.2, 72.0, 79.8])
    kiem_tra('rong: tb hang', trung_binh_hang([]), [])
    kiem_tra('rong: tb cot', trung_binh_cot([]), [])
    kiem_tra('rong: chuyen vi', chuyen_vi([]), [])
    kiem_tra('rong: o lon nhat', o_lon_nhat([]), None)
    MOT = [[5.0, 7.0, 6.0]]
    kiem_tra('mot hang: tb cot', trung_binh_cot(MOT), [5.0, 7.0, 6.0])
    kiem_tra('mot hang: chuyen vi', chuyen_vi(MOT), [[5.0], [7.0], [6.0]])
    kiem_tra('mot hang: o lon nhat', o_lon_nhat(MOT), (0, 1, 7.0))
    RANG = [[1.0, 2.0, 3.0], [4.0], []]
    kiem_tra('rang cua: tb hang', trung_binh_hang(RANG), [2.0, 4.0, None])
    kiem_tra('rang cua: o lon nhat', o_lon_nhat(RANG), (1, 0, 4.0))
    try:
        trung_binh_cot(RANG)
        kiem_tra('rang cua: tb cot gay ValueError', 'khong loi', 'ValueError')
    except ValueError:
        kiem_tra('rang cua: tb cot gay ValueError', 'ValueError', 'ValueError')
    try:
        chuyen_vi(RANG)
        kiem_tra('rang cua: chuyen vi gay ValueError', 'khong loi', 'ValueError')
    except ValueError:
        kiem_tra('rang cua: chuyen vi gay ValueError', 'ValueError', 'ValueError')
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
