"""Bai 2.8 - Mo phong tran so 16 bit co dau va khoi phuc so dem thuc.

Dau vao : gia tri khoi dau, so lan tang - nhap tu ban phim.
Dau ra  : day gia tri bo dem 16 bit va so dem thuc sau khi "mo vong".
Chay    : python Chuong2_Bai2.8.py  (vd 32760 va 10)
"""


def tran_16bit(x):
    """Mo phong so nguyen 16 bit co dau (bu hai): tra ve gia tri trong
    doan [-32768; 32767] ma thanh ghi 16 bit luu khi gan x cho no."""
    return (x + 2**15) % 2**16 - 2**15


khoi_dau = int(input('Gia tri khoi dau: '))
so_lan_tang = int(input('So lan tang: '))

gia_tri = khoi_dau
truoc = khoi_dau                  # gia tri doc o lan truoc
bu = 0                            # so da cong bu do cac vong tran
for lan in range(1, so_lan_tang + 1):
    gia_tri = tran_16bit(gia_tri + 1)
    if gia_tri - truoc < -2**15:          # nhay xuong qua nua vong: da tran
        bu = bu + 2**16
    print(f'Lan {lan:>2}: bo dem 16 bit = {gia_tri:>6} | so dem thuc = {gia_tri + bu}')
    truoc = gia_tri
