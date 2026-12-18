"""Bai 2.3 - In nam sinh tu chuoi ngay sinh dd/mm/yyyy.

Dau vao : chuoi ngay sinh - nhap tu ban phim.
Dau ra  : 'Ban sinh nam yyyy.'
Chay    : python Chuong2_Bai2.3.py
"""


# Phuong an cho dinh dang khac (yeu cau bo sung): lay 4 KY TU CUOI cua chuoi.
# Nho vay 15/08/2006, 15-08-2006, 15.08.2006, 5/8/2006 deu cho nam 2006.
# Gioi han: khong kiem tra chuoi co dung la ngay hay khong (vd 'abcd2006'
# van cho '2006'); kiem tra day du can if (Chuong 3) va xu ly loi (Chuong 6).
ngay = input('Ngay sinh (dd/mm/yyyy): ').strip()
nam = ngay[-4:]
print('Ban sinh nam ' + nam + '.')
