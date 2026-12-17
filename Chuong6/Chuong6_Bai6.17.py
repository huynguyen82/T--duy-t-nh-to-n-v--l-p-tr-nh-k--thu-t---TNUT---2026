"""Bai 6.17 - Hieu ung phu khong khai bao: ham xoa_ngoai_pham_vi lan 1 (sua danh
sach goc, sot gia tri) va lan 2 (tra ve danh sach moi). Ma la MINH HOA.

Chay    : python Chuong6_Bai6.17.py
"""


def nap(ma):
    g = {}
    exec(ma, g)
    return g['xoa_ngoai_pham_vi']


def thu_hieu_ung_phu(ham):
    """Ca kiem thu bat buoc: goi ham roi in lai danh sach goc."""
    so_do = [78.2, 250.0, -60.0, 81.5, 96.4]
    ban_sao = list(so_do)
    kq = ham(so_do, -40.0, 200.0)
    print('  ket qua tra ve :', kq)
    print('  danh sach goc  :', so_do)
    print('  goc bi sua?    :', so_do != ban_sao)
    print('  kq la chinh goc:', kq is so_do)
    return kq, so_do != ban_sao


MA_LAN_1 = r'''
def xoa_ngoai_pham_vi(so_do, thap, cao):
    for x in so_do:
        if x < thap or x > cao:
            so_do.remove(x)
    return so_do
'''
MA_LAN_2 = r'''
def xoa_ngoai_pham_vi(so_do, thap, cao):
    """Tra ve danh sach MOI gom cac gia tri trong [thap, cao], giu thu tu.
       Khong sua so_do."""
    return [x for x in so_do if thap <= x <= cao]
'''


if __name__ == '__main__':
    print('Lan 1:')
    thu_hieu_ung_phu(nap(MA_LAN_1))
    print('Lan 2:')
    thu_hieu_ung_phu(nap(MA_LAN_2))
