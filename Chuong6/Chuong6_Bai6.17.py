"""Bai 6.17 - Hieu ung phu khong khai bao: ham xoa_ngoai_pham_vi lan 1 (sua danh
sach goc, sot gia tri) va lan 2 (tra ve danh sach moi). Ma la MINH HOA.

Chay    : python Chuong6_Bai6.17.py
"""


def thu_hieu_ung_phu(ham):
    """Ca kiem thu bat buoc: goi ham roi in lai danh sach goc."""
    so_do = [78.2, 250.0, -60.0, 81.5, 96.4]
    ban_sao = so_do.copy()
    kq = ham(so_do, -40.0, 200.0)
    print('  ket qua tra ve :', kq)
    print('  danh sach goc  :', so_do)
    print('  goc bi sua?    :', so_do != ban_sao)
    print('  kq la chinh goc:', kq is so_do)
    return kq, so_do != ban_sao


# ----- Ma nhan duoc lan 1 (nguyen van)
def xoa_ngoai_pham_vi(so_do, thap, cao):
    for x in so_do:
        if x < thap or x > cao:
            so_do.remove(x)
    return so_do


lan_1 = xoa_ngoai_pham_vi

# ----- Ma nhan duoc lan 2 (nguyen van)
def xoa_ngoai_pham_vi(so_do, thap, cao):
    """Tra ve danh sach MOI gom cac gia tri trong [thap, cao], giu thu tu.
       Khong sua so_do."""
    return [x for x in so_do if thap <= x <= cao]


lan_2 = xoa_ngoai_pham_vi


if __name__ == '__main__':
    print('Lan 1:')
    thu_hieu_ung_phu(lan_1)
    print('Lan 2:')
    thu_hieu_ung_phu(lan_2)
