"""Bai 5.6 - Bang tra he so hieu chinh theo nhiet do, noi suy tuyen tinh.

Ghi chu : he_so(32) = 0.916 (de bai ghi 0.8880 - khong khop voi bang tra).
Chay    : python Chuong5_Bai5.6.py
"""


BANG_HE_SO = [(25, 1.00), (30, 0.94), (35, 0.88), (40, 0.82)]


def he_so(nhiet_do, bang=BANG_HE_SO):
    """Gia thiet: nhiet_do la so thuc (do C); bang la danh sach (t, k) sap
       tang theo t, it nhat 2 moc.
       Tra ve: k tai nhiet_do, noi suy tuyen tinh giua hai moc ke nhau;
               None neu nhiet_do ngoai [t_dau; t_cuoi].
       Hieu ung phu: khong co."""
    for (t0, k0), (t1, k1) in zip(bang, bang[1:]):
        if t0 <= nhiet_do <= t1:
            return k0 + (k1 - k0) * (nhiet_do - t0) / (t1 - t0)
    return None


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    for t in (25, 40, 32, 27.5, 20, 45):
        print(t, '->', he_so(t))
    while True:
        s = hoi('Nhiet do moi truong (Enter de thoat): ')
        if s == '':
            break
        print('He so:', he_so(float(s)))
