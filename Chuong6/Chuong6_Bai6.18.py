"""Bai 6.18 - Nam loi da gap: thong bao loi that, gia thuyet, thi nghiem xac nhan.
(Cot "giai thich cua cong cu" do nguoi hoc dien.)

Chay    : python Chuong6_Bai6.18.py
"""


def loi_1():
    diem = [9.5, 8.0]
    diem = diem.sort()
    return diem[0]


def tn_1():
    diem = [9.5, 8.0]
    print('sort() tra ve:', diem.sort(), '| diem sau sort:', diem)


dem = 0


def tang():
    dem += 1


def loi_2():
    tang()


def tang_global():
    global dem
    dem += 1


def tn_2():
    tang_global()
    print('voi global: dem =', dem)


def loi_3():
    return float('97,8')


def tn_3():
    print(float('97,8'.replace(',', '.')), '| float("97.8") hop le')


def loi_4():
    du_lieu = []
    tong = 0
    for i in range(1, len(du_lieu)):
        tong += du_lieu[i]
    return tong / len(du_lieu)


def tn_4():
    du_lieu = []
    print('len(du_lieu) =', len(du_lieu), '-> chia cho 0; vong lap khong chay lan nao')


def loi_5():
    ds = [1, 2, 3]
    for i in range(len(ds) + 1):
        ds[i]


def tn_5():
    ds = [1, 2, 3]
    print('chi so hop le:', list(range(len(ds))),
          '| range(len + 1):', list(range(len(ds) + 1)))


def dong_cuoi_vet(ham):
    """Goi ham(); tra ve '<LoaiLoi>: <thong diep>' - dung bang dong cuoi cua vet
       ngan xep - hoac 'khong loi'."""
    try:
        ham()
    except Exception as e:
        return f'{type(e).__name__}: {e}'
    return 'khong loi'


if __name__ == '__main__':
    LOI = [loi_1, loi_2, loi_3, loi_4, loi_5]
    THI_NGHIEM = [tn_1, tn_2, tn_3, tn_4, tn_5]
    for so in range(5):
        print(f'Loi {so + 1}: {dong_cuoi_vet(LOI[so])}')
        print('   Thi nghiem:', end=' ')
        THI_NGHIEM[so]()
