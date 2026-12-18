"""Bai 5.10 (TL3) - Cau truc du lieu cho bai dai DC-01: danh sach phep do,
tuple (thoi_diem, gia_tri, don_vi), tu dien nguong, tu dien long nhau danh muc
thiet bi; ham thong ke theo nhom.

Kiem thu: Chuong5_Bai5.10_KiemThu.py
Chay    : python Chuong5_Bai5.10.py
"""


from cau_truc_dc01 import thong_ke_theo_nhom, DANH_MUC


if __name__ == '__main__':
    for ma, kq in thong_ke_theo_nhom(DANH_MUC).items():
        print(ma)
        for truong, gia_tri_truong in kq.items():
            print('   ', truong, ':', gia_tri_truong)
