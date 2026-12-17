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


NEN = {'t': 70.0, 'i': 40.0, 'v': 2.0}          # muc nen: binh thuong

CA_NHANH = [
    ('nhanh BINH THUONG', {}, 'BINH THUONG'),
    ('nhanh THEO DOI', {'t': 85.0}, 'THEO DOI'),
    ('nhanh CANH BAO', {'t': 100.0}, 'CANH BAO'),
    ('nhanh SU CO', {'t': 130.0}, 'SU CO'),
]

# (dai luong, nguong, muc duoi/bang, muc tren)
NGUONG = [('t', 80.0, 'BINH THUONG', 'THEO DOI'),
          ('t', 95.0, 'THEO DOI', 'CANH BAO'),
          ('t', 120.0, 'CANH BAO', 'SU CO'),
          ('i', 60.0, 'BINH THUONG', 'CANH BAO'),
          ('i', 75.0, 'CANH BAO', 'SU CO'),
          ('v', 4.5, 'BINH THUONG', 'THEO DOI'),
          ('v', 7.1, 'THEO DOI', 'CANH BAO')]


def tao_ca_bien():
    """Tra ve 21 ca bien: (mo ta, thay doi so voi NEN, ket qua mong doi)."""
    ca = []
    for ten, nguong, muc_duoi, muc_tren in NGUONG:
        for nhan, gia_tri, mong_doi in (('duoi', nguong - 0.1, muc_duoi),
                                        ('bang', nguong, muc_duoi),
                                        ('tren', nguong + 0.1, muc_tren)):
            ca.append((f'{ten} {nhan} {nguong:g}: {ten}={gia_tri:g}',
                       {ten: round(gia_tri, 1)}, mong_doi))
    return ca


def chay_kiem_thu(ham=phan_loai, in_chi_tiet=True):
    """Chay 4 ca nhanh + 21 ca bien; tra ve danh sach mo ta cac ca HONG."""
    hong = []
    for mo_ta, thay_doi, mong_doi in CA_NHANH + tao_ca_bien():
        vao = {**NEN, **thay_doi}
        thuc_te = ham(vao['t'], vao['i'], vao['v'])
        ok = thuc_te == mong_doi
        if not ok:
            hong.append(mo_ta)
        if in_chi_tiet:
            print(f"  {'DAT ' if ok else 'HONG'} | {mo_ta:<24} -> {thuc_te}")
    so_ca = len(CA_NHANH) + len(tao_ca_bien())
    print(f'Tong ket: {so_ca - len(hong)}/{so_ca} ca dat')
    return hong


if __name__ == '__main__':
    chay_kiem_thu()
