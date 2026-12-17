"""Ban goc cua bai tap thao luan muc 6.9.1 - CHUA NAM LOI (giu nguyen de doi
chieu; khong dung trong thuc te)."""
NGUONG = 85.0


def doc_du_lieu(ten_tep):
    f = open(ten_tep)
    du_lieu = []
    for dong in f:
        du_lieu.append(float(dong))
    return du_lieu


def thong_ke(du_lieu):
    tong = 0
    lon_nhat = 0
    for i in range(1, len(du_lieu)):
        tong = tong + du_lieu[i]
        if du_lieu[i] > lon_nhat:
            lon_nhat = du_lieu[i]
    trung_binh = tong / len(du_lieu)
    return trung_binh, lon_nhat


def phan_loai(gia_tri):
    if gia_tri > NGUONG:
        return 'VUOT'
    if gia_tri == NGUONG:
        return 'DUNG NGUONG'
    if gia_tri < NGUONG:
        return 'OK'


def chay(ten_tep):
    du_lieu = doc_du_lieu(ten_tep)
    tb, max_ = thong_ke(du_lieu)
    print('Trung binh:', tb)
    print('Lon nhat:', max_)
    for v in du_lieu:
        if phan_loai(v) == 'VUOT':
            du_lieu.remove(v)
    print('Con lai:', len(du_lieu))
