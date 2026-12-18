"""Bai 5.7 - Thong ke theo nhom: {ma: (so_mau, trung_binh, lon_nhat)}.

Chay    : python Chuong5_Bai5.7.py
"""


def thong_ke_nhom(cac_phep_do):
    """Gia thiet: cac_phep_do la danh sach tuple (ma_thiet_bi, gia_tri).
       Tra ve: dict {ma: (so_mau, trung_binh lam tron 2 chu so, lon_nhat)};
               danh sach rong -> {}.
       Hieu ung phu: khong co."""
    nhom = {}
    for ma, gia_tri in cac_phep_do:
        if ma not in nhom:
            nhom[ma] = []
        nhom[ma].append(gia_tri)
    ket_qua = {}
    for ma, ds in nhom.items():
        ket_qua[ma] = (len(ds), round(sum(ds) / len(ds), 2), max(ds))
    return ket_qua


if __name__ == '__main__':
    print(thong_ke_nhom([('DC-01', 78.2), ('DC-02', 72.0), ('DC-01', 96.4),
                         ('DC-01', 81.5)]))
