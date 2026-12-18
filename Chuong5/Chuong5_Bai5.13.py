"""Bai 5.13 - Dem so dong, so tu, so ky tu (ke ca '\n') cua tep van ban.

Dau vao : ten tep.
Dau ra  : ba so nguyen.
Chay    : python Chuong5_Bai5.13.py
"""


import os

THU_MUC = 'du_lieu'


def dem_tep(ten_tep):
    """Gia thiet: ten_tep la tep van ban UTF-8 ton tai.
       Tra ve: (so_dong, so_tu, so_ky_tu) voi
         so_dong  = so phan tu cua f.readlines() - dong cuoi khong co '\n'
                    van tinh, mot dong trong o cuoi (chi gom '\n') cung tinh;
         so_tu    = so cum ky tu phan cach boi khoang trang;
         so_ky_tu = MOI ky tu KE CA '\n', dem sau khi Python chuan hoa
                    '\r\n' thanh '\n'.
       Hieu ung phu: khong co."""
    with open(ten_tep, encoding='utf-8') as f:
        cac_dong = f.readlines()
    so_tu = 0
    so_ky_tu = 0
    for dong in cac_dong:
        so_tu += len(dong.split())
        so_ky_tu += len(dong)
    return len(cac_dong), so_tu, so_ky_tu


def tao_tep_thu():
    """Hieu ung phu: tao cac tep thu trong THU_MUC; tra ve dict ten -> noi dung."""
    tep = {'rong.txt': '', 'mot_dong.txt': 'abc def',
           'mot_dong_co_xuong_dong.txt': 'abc def\n',
           'dong_trong_o_cuoi.txt': 'abc def\nxyz\n\n'}
    for ten, nd in tep.items():
        with open(os.path.join(THU_MUC, ten), 'w', encoding='utf-8',
                  newline='\n') as f:
            f.write(nd)
    return tep


if __name__ == '__main__':
    for ten in tao_tep_thu():
        so_dong, so_tu, so_ky_tu = dem_tep(os.path.join(THU_MUC, ten))
        print(f'{ten:<28}', so_dong, so_tu, so_ky_tu)
    s = input('Ten tep can dem (Enter de thoat): ').strip()
    if s != '':
        so_dong, so_tu, so_ky_tu = dem_tep(s)
        print(so_dong, so_tu, so_ky_tu)
