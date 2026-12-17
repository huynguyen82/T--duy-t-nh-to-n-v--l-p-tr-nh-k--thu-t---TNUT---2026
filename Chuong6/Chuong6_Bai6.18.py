"""Bai 6.18 - Nam loi da gap: thong bao loi that, gia thuyet, thi nghiem xac nhan.
(Cot "giai thich cua cong cu" do nguoi hoc dien.)

Chay    : python Chuong6_Bai6.18.py
"""


import traceback

THI_NGHIEM = [
    # (ma gay loi, ma thi nghiem xac nhan, gia thuyet cua minh)
    ("diem = [9.5, 8.0]\ndiem = diem.sort()\ndiem[0]",
     "diem = [9.5, 8.0]\nprint('sort() tra ve:', diem.sort(), '| diem sau sort:', diem)",
     'sort() sap xep tai cho va tra ve None, nen diem bi gan None'),
    ("dem = 0\ndef tang():\n    dem += 1\ntang()",
     "dem = 0\ndef tang():\n    global dem\n    dem += 1\ntang()\nprint('voi global: dem =', dem)",
     'phep gan trong ham bien dem thanh bien cuc bo; doc truoc khi gan'),
    ("float('97,8')",
     "print(float('97,8'.replace(',', '.')), '| float(\"97.8\") hop le')",
     'float chi nhan dau cham thap phan'),
    ("du_lieu = []\ntong = 0\nfor i in range(1, len(du_lieu)):\n    tong += du_lieu[i]\ntong / len(du_lieu)",
     "du_lieu = []\nprint('len(du_lieu) =', len(du_lieu), '-> chia cho 0; vong lap khong chay lan nao')",
     'danh sach rong nen len = 0'),
    ("ds = [1, 2, 3]\nfor i in range(len(ds) + 1):\n    ds[i]",
     "ds = [1, 2, 3]\nprint('chi so hop le:', list(range(len(ds))), '| range(len+1):', list(range(len(ds) + 1)))",
     'chi so cuoi bang len(ds), vuot qua chi so lon nhat len(ds) - 1'),
]


def dong_cuoi_vet(ma):
    """Chay ma; tra ve dong cuoi cua vet ngan xep (hoac 'khong loi')."""
    try:
        exec(ma, {})
    except Exception:
        return traceback.format_exc().strip().splitlines()[-1]
    return 'khong loi'


if __name__ == '__main__':
    for so, (ma, xac_nhan, gia_thuyet) in enumerate(THI_NGHIEM, 1):
        print(f'Loi {so}: {dong_cuoi_vet(ma)}')
        print(f'   Gia thuyet: {gia_thuyet}')
        exec(xac_nhan, {})
