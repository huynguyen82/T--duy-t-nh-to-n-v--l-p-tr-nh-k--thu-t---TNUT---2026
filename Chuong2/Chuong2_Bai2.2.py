"""Bai 2.2 - Doi so giay thanh dang h:mm:ss bang // va %.

Dau vao : giay (so nguyen khong am) - nhap tu ban phim.
Dau ra  : chuoi h:mm:ss.
Chay    : python Chuong2_Bai2.2.py
"""


giay = int(input('So giay: '))

gio = giay // 3600
con_lai = giay % 3600             # so giay con lai sau khi bo cac gio tron
phut = con_lai // 60
giay_le = con_lai % 60

print(f'{gio}:{phut:02d}:{giay_le:02d}')
