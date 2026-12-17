"""Bai 2.3 - Lay nam sinh tu chuoi dd/mm/yyyy; chap nhan dau '-' va '.'.

Dau vao : chuoi ngay sinh.
Dau ra  : 'Ban sinh nam yyyy.' hoac thong bao dinh dang khong hop le.
Chay    : python Chuong2_Bai2.3.py
"""


def lay_nam_sinh(chuoi_ngay):
    """Gia thiet: chuoi_ngay la chuoi ngay sinh dang dd/mm/yyyy.
       Phuong an cho dinh dang khac (yeu cau bo sung): cac dau '-' va '.'
       duoc chuan hoa thanh '/' (vd 15-08-2006, 15.08.2006 deu chap nhan).
       Moi dinh dang khac (thieu phan, nam khong phai 4 chu so) -> None.
       Tra ve: nam sinh (chuoi 4 chu so) hoac None.
       Hieu ung phu: khong co."""
    s = chuoi_ngay.strip().replace('-', '/').replace('.', '/')
    phan = s.split('/')
    if len(phan) != 3:
        return None
    nam = phan[2]
    if len(nam) != 4 or not nam.isdigit():
        return None
    return nam


def thong_bao(chuoi_ngay):
    """Tra ve dong thong bao cho nguoi dung."""
    nam = lay_nam_sinh(chuoi_ngay)
    if nam is None:
        return 'Dinh dang khong hop le, hay nhap dd/mm/yyyy.'
    return f'Ban sinh nam {nam}.'


def hoi(loi_nhac):
    """Doc mot dong tu ban phim; tra ve '' neu khong con du lieu vao."""
    try:
        return input(loi_nhac).strip()
    except EOFError:
        return ''


if __name__ == '__main__':
    for s in ('15/08/2006', '01/01/2000', '15-08-2006'):
        print(s, '->', thong_bao(s))
    while True:
        s = hoi('\nNgay sinh dd/mm/yyyy (Enter de thoat): ')
        if s == '':
            break
        print(thong_bao(s))
