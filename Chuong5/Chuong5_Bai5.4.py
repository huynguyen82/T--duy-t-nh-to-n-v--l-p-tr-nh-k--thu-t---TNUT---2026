"""Bai 5.4 - phan_tu_chung(ds1, ds2): ban vong lap va ban tap hop; do thoi gian.

Chay    : python Chuong5_Bai5.4.py
"""


def phan_tu_chung_vong_lap(ds1, ds2):
    """Gia thiet: ds1, ds2 la danh sach.
       Tra ve: danh sach MOI cac phan tu co trong ca ds1 va ds2, khong lap,
               theo thu tu xuat hien lan dau trong ds1.
       Hieu ung phu: khong co (khong sua ds1, ds2)."""
    ket_qua = []
    for x in ds1:
        if x in ds2 and x not in ket_qua:
            ket_qua.append(x)
    return ket_qua


def phan_tu_chung_tap_hop(ds1, ds2):
    """Nhu tren; dung tap hop de tra cuu nhanh.
       Gia thiet bo sung: cac phan tu bam duoc (hashable)."""
    trong_ds2 = set(ds2)
    da_co = set()
    ket_qua = []
    for x in ds1:
        if x in trong_ds2 and x not in da_co:
            da_co.add(x)
            ket_qua.append(x)
    return ket_qua


if __name__ == '__main__':
    for ds1, ds2 in ([1, 2, 3, 4], [3, 4, 5]), ([1, 1, 2], [1]), ([1, 2], [3, 4]):
        print(ds1, ds2, '->', phan_tu_chung_vong_lap(ds1, ds2),
              phan_tu_chung_tap_hop(ds1, ds2))
