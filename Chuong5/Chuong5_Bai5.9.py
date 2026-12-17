"""Bai 5.9 - loai_trung(ds): bo phan tu trung, giu thu tu xuat hien lan dau.

Chay    : python Chuong5_Bai5.9.py
"""


def loai_trung(ds):
    """Gia thiet: ds la danh sach cac phan tu bam duoc (so, chuoi, tuple).
       Tra ve: danh sach MOI, moi phan tu xuat hien mot lan, theo thu tu
               lan xuat hien dau tien trong ds.
       Hieu ung phu: khong co."""
    da_gap = set()
    ket_qua = []
    for x in ds:
        if x not in da_gap:
            da_gap.add(x)
            ket_qua.append(x)
    return ket_qua


if __name__ == '__main__':
    for ds in ([3, 1, 3, 2, 1], [], [1, 1, 1], ['a', 'b', 'a']):
        print(ds, '->', loai_trung(ds), '| list(set):', list(set(ds)))
