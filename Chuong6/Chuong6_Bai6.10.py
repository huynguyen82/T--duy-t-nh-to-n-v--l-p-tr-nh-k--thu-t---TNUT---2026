"""Bai 6.10 (TL4) - Chuong trinh giam sat dong co DC-01 voi xu ly ngoai le day du
(tep, chuyen kieu), khang dinh cho ham tinh toan, ma thoat ro rang.

Chay    : python Chuong6_Bai6.10.py   (Enter de dung tep mac dinh)
Ham     : trong module giam_sat_6_10.py
Kiem thu: Chuong6_Bai6.10_KiemThu.py
"""


from giam_sat_6_10 import main


if __name__ == '__main__':
    vao = input('Tep so lieu (Enter = du_lieu/dong_co_DC01.csv): ').strip()
    if vao == '':
        vao = 'du_lieu/dong_co_DC01.csv'
    ra = input('Tep ket qua (Enter = khong ghi): ').strip()
    if ra == '':
        ra = None
    main(vao, ra)
