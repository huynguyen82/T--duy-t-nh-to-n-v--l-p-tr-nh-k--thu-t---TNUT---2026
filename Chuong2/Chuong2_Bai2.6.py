"""Bai 2.6 - Tich luy sai so: cong 0.001 mot trieu lan (cong don vs math.fsum).

Dau ra  : gia tri, sai so tuyet doi, sai so tuong doi cua moi cach (.15f, .3e);
          lap lai voi 0.5.
Chay    : python Chuong2_Bai2.6.py
"""


import math


def thi_nghiem(buoc, so_lan):
    """Gia thiet: buoc la so thuc, so_lan nguyen duong.
       Tra ve: dict {ten_cach: (gia_tri, sai_so_tuyet_doi, sai_so_tuong_doi)}
               so voi gia tri dung buoc * so_lan.
       Hieu ung phu: khong co."""
    dung = buoc * so_lan              # tich mot lan - chi lam tron 1 lan
    tong = 0.0
    for _ in range(so_lan):
        tong += buoc
    ket_qua = {}
    for ten, gt in (('cong don', tong),
                    ('math.fsum', math.fsum([buoc] * so_lan))):
        tuyet_doi = abs(gt - dung)
        ket_qua[ten] = (gt, tuyet_doi, tuyet_doi / abs(dung))
    return ket_qua


def in_ket_qua(buoc, so_lan):
    """Hieu ung phu: in bang ket qua thi nghiem."""
    print(f'Cong {buoc} dung {so_lan:,} lan; gia tri dung = {buoc * so_lan}')
    for ten, (gt, td, tdoi) in thi_nghiem(buoc, so_lan).items():
        print(f'  {ten:<10}: {gt:.15f} | sai so tuyet doi {td:.3e}'
              f' | tuong doi {tdoi:.3e}')


if __name__ == '__main__':
    in_ket_qua(0.001, 1_000_000)
    in_ket_qua(0.5, 1_000_000)
