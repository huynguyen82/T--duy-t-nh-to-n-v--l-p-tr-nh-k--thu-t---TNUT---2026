"""Bai 4.7 - Ham phan_loai (muc 3.1.4) voi dac ta day du; 4 ca phu nhanh va
21 ca bien (7 nguong x duoi/bang/tren); thu dot bien > thanh >=.

Chay    : python Chuong4_Bai4.7.py
"""


I_DM = 50.0


def phan_loai(t, i, v, i_dm=I_DM):
    """Gia thiet: t (do C), i (A), v (mm/s) la so thuc huu han; i >= 0,
       v >= 0; i_dm > 0.
       Tra ve: 'SU CO'       neu t > 120 hoac i > 1.5*i_dm;
               'CANH BAO'    neu khong thuoc muc tren va
                             (t > 95 hoac i > 1.2*i_dm hoac v > 7.1);
               'THEO DOI'    neu khong thuoc hai muc tren va
                             (t > 80 hoac v > 4.5);
               'BINH THUONG' trong moi truong hop con lai.
               Gia tri dung bang nguong KHONG vuot nguong.
       Hieu ung phu: khong co."""
    if t > 120 or i > 1.5 * i_dm:
        return 'SU CO'
    if t > 95 or i > 1.2 * i_dm or v > 7.1:
        return 'CANH BAO'
    if t > 80 or v > 4.5:
        return 'THEO DOI'
    return 'BINH THUONG'


def vuot(gia_tri, nguong, so_thu_tu, so_dot_bien):
    """Tra ve gia_tri > nguong; rieng nguong co so_thu_tu == so_dot_bien
       thi dung >= (phien ban dot bien). so_dot_bien = -1: khong dot bien."""
    if so_thu_tu == so_dot_bien:
        return gia_tri >= nguong
    return gia_tri > nguong


def phan_loai_dot_bien(t, i, v, so_dot_bien, i_dm=I_DM):
    """Giong phan_loai, nhung nguong thu so_dot_bien (0..6, thu tu trong
       bang NGUONG) dung >= thay cho >."""
    if vuot(t, 120, 2, so_dot_bien) or vuot(i, 1.5 * i_dm, 4, so_dot_bien):
        return 'SU CO'
    if (vuot(t, 95, 1, so_dot_bien) or vuot(i, 1.2 * i_dm, 3, so_dot_bien)
            or vuot(v, 7.1, 6, so_dot_bien)):
        return 'CANH BAO'
    if vuot(t, 80, 0, so_dot_bien) or vuot(v, 4.5, 5, so_dot_bien):
        return 'THEO DOI'
    return 'BINH THUONG'


T_NEN = 70.0          # muc nen: ca ba dai luong o muc binh thuong
I_NEN = 40.0
V_NEN = 2.0

# Moi dong: [ten dai luong, nguong, muc khi duoi/bang, muc khi tren]
NGUONG = [['t', 80.0, 'BINH THUONG', 'THEO DOI'],
          ['t', 95.0, 'THEO DOI', 'CANH BAO'],
          ['t', 120.0, 'CANH BAO', 'SU CO'],
          ['i', 60.0, 'BINH THUONG', 'CANH BAO'],
          ['i', 75.0, 'CANH BAO', 'SU CO'],
          ['v', 4.5, 'BINH THUONG', 'THEO DOI'],
          ['v', 7.1, 'THEO DOI', 'CANH BAO']]


def tao_ca_kiem_thu():
    """Tra ve danh sach ca [mo_ta, t, i, v, mong_doi]:
       4 ca phu nhanh, roi 21 ca bien (7 nguong x duoi/bang/tren)."""
    ca = [['nhanh BINH THUONG', T_NEN, I_NEN, V_NEN, 'BINH THUONG'],
          ['nhanh THEO DOI', 85.0, I_NEN, V_NEN, 'THEO DOI'],
          ['nhanh CANH BAO', 100.0, I_NEN, V_NEN, 'CANH BAO'],
          ['nhanh SU CO', 130.0, I_NEN, V_NEN, 'SU CO']]
    for ten, nguong, muc_duoi, muc_tren in NGUONG:
        ba_ca = [['duoi', round(nguong - 0.1, 1), muc_duoi],
                 ['bang', nguong, muc_duoi],
                 ['tren', round(nguong + 0.1, 1), muc_tren]]
        for nhan, gia_tri, mong_doi in ba_ca:
            t = T_NEN
            i = I_NEN
            v = V_NEN
            if ten == 't':
                t = gia_tri
            elif ten == 'i':
                i = gia_tri
            else:
                v = gia_tri
            mo_ta = f'{ten} {nhan} {nguong:g}: {ten}={gia_tri:g}'
            ca.append([mo_ta, t, i, v, mong_doi])
    return ca


def chay_kiem_thu(so_dot_bien=-1, in_chi_tiet=True):
    """Chay moi ca; so_dot_bien = -1 thu phan_loai, 0..6 thu ban dot bien.
       Tra ve: danh sach mo ta cac ca HONG."""
    hong = []
    cac_ca = tao_ca_kiem_thu()
    for mo_ta, t, i, v, mong_doi in cac_ca:
        if so_dot_bien == -1:
            thuc_te = phan_loai(t, i, v)
        else:
            thuc_te = phan_loai_dot_bien(t, i, v, so_dot_bien)
        if thuc_te == mong_doi:
            danh_gia = 'DAT '
        else:
            danh_gia = 'HONG'
            hong.append(mo_ta)
        if in_chi_tiet:
            print(f'  {danh_gia} | {mo_ta:<24} -> {thuc_te}')
    if in_chi_tiet:
        print(f'Tong ket: {len(cac_ca) - len(hong)}/{len(cac_ca)} ca dat')
    return hong


ca_hong = chay_kiem_thu()
print()
print('Thu dot bien > thanh >= o tung nguong:')
for so_thu_tu in range(len(NGUONG)):
    ca_hong = chay_kiem_thu(so_dot_bien=so_thu_tu, in_chi_tiet=False)
    print(f'  nguong {NGUONG[so_thu_tu][0]} {NGUONG[so_thu_tu][1]:g}:', ca_hong)
