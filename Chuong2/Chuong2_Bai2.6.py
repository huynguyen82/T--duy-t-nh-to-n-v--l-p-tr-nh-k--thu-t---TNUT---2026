"""Bai 2.6 - Tich luy sai so: cong buoc mot trieu lan (cong don vs math.fsum).

Dau vao : buoc cong (0.001 hoac 0.5) - nhap tu ban phim.
Dau ra  : gia tri, sai so tuyet doi, sai so tuong doi cua moi cach (.15f, .3e).
Chay    : python Chuong2_Bai2.6.py  (chay hai lan: 0.001 roi 0.5)
"""


import math

buoc = float(input('Buoc cong (vd 0.001 hoac 0.5): '))
so_lan = 1000000
gia_tri_dung = buoc * so_lan          # mot phep nhan: chi lam tron 1 lan

tong = 0.0
for i in range(so_lan):               # cach 1: cong don
    tong = tong + buoc
tong_fsum = math.fsum([buoc] * so_lan)   # cach 2: math.fsum

sai_so_1 = abs(tong - gia_tri_dung)
sai_so_2 = abs(tong_fsum - gia_tri_dung)
print(f'Cong {buoc} dung {so_lan:,} lan; gia tri dung = {gia_tri_dung}')
print(f'  cong don : {tong:.15f} | tuyet doi {sai_so_1:.3e}'
      f' | tuong doi {sai_so_1 / gia_tri_dung:.3e}')
print(f'  math.fsum: {tong_fsum:.15f} | tuyet doi {sai_so_2:.3e}'
      f' | tuong doi {sai_so_2 / gia_tri_dung:.3e}')
