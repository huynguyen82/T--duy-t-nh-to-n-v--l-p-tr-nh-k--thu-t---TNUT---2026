"""Bai 5.15 - Chuyen doi CSV -> JSON -> CSV cho so lieu do nhieu thiet bi.

Dau vao : du_lieu/nhiet_do_thiet_bi.csv
Dau ra  : du_lieu/nhiet_do_thiet_bi.json, ..._khu_hoi.csv; bang kiem thu.
Chay    : python Chuong5_Bai5.15.py
"""


import csv
import json
import os

TIEU_DE = ['ma_thiet_bi', 'ten_thiet_bi', 'thoi_diem', 'gia_tri', 'don_vi']


def doc_csv_hop_le(ten_tep):
    """Tra ve danh sach dong hop le [ma, ten, thoi_diem, gia_tri(float), dv];
       bo dong tieu de, dong thieu truong, dong gia tri khong phai so.
       Tep rong hoac chi co tieu de -> []."""
    ket_qua = []
    with open(ten_tep, encoding='utf-8', newline='') as f:
        for dong in csv.DictReader(f, delimiter=';'):
            if dong['don_vi'] is None:       # dong thieu truong
                continue
            try:
                gia_tri = float(dong['gia_tri'])
            except ValueError:
                continue
            ket_qua.append([dong['ma_thiet_bi'], dong['ten_thiet_bi'],
                            dong['thoi_diem'], gia_tri, dong['don_vi']])
    return ket_qua


def csv_sang_json(tep_csv, tep_json):
    """Hieu ung phu: ghi tep_json {ma: {'ten', 'don_vi', 'so_do'}}.
       Tra ve tu dien da ghi."""
    du_lieu = {}
    for ma, ten, thoi_diem, gia_tri, don_vi in doc_csv_hop_le(tep_csv):
        if ma not in du_lieu:
            du_lieu[ma] = {'ten': ten, 'don_vi': don_vi, 'so_do': []}
        du_lieu[ma]['so_do'].append([thoi_diem, gia_tri])
    with open(tep_json, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
    return du_lieu


def json_sang_csv(tep_json, tep_csv):
    """Hieu ung phu: ghi tep_csv (tieu de + moi phep do mot dong)."""
    with open(tep_json, encoding='utf-8') as f:
        du_lieu = json.load(f)
    with open(tep_csv, 'w', encoding='utf-8', newline='') as f:
        ghi = csv.DictWriter(f, fieldnames=TIEU_DE, delimiter=';',
                             lineterminator='\n')
        ghi.writeheader()
        for ma, tb in du_lieu.items():
            for thoi_diem, gia_tri in tb['so_do']:
                ghi.writerow({'ma_thiet_bi': ma, 'ten_thiet_bi': tb['ten'],
                              'thoi_diem': thoi_diem, 'gia_tri': str(gia_tri),
                              'don_vi': tb['don_vi']})


def khu_hai_lan(tep_csv, tep_json, tep_ve):
    """Chuyen tep_csv -> tep_json -> tep_ve (CSV).
       Tra ve (du_lieu_hop_le_goc, du_lieu_hop_le_sau)."""
    csv_sang_json(tep_csv, tep_json)
    json_sang_csv(tep_json, tep_ve)
    return doc_csv_hop_le(tep_csv), doc_csv_hop_le(tep_ve)


dem_ca = [0, 0]                 # [so ca DAT, so ca HONG]


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """In DAT/HONG cho mot ca kiem thu (khuon mau muc 4.6.3)."""
    if thuc_te == mong_doi:
        dem_ca[0] = dem_ca[0] + 1
        print(f'DAT  : {mo_ta}')
    else:
        dem_ca[1] = dem_ca[1] + 1
        print(f'HONG : {mo_ta} -> nhan {thuc_te}, cho doi {mong_doi}')


def tong_ket():
    """In tong so ca dat / hong; tra ve so ca hong."""
    print(f'Tong ket: {dem_ca[0]} dat, {dem_ca[1]} hong.')
    return dem_ca[1]


def chay_kiem_thu():
    dem_ca[0] = dem_ca[1] = 0
    tep_json = os.path.join('du_lieu', 'thu_5_15.json')
    tep_ve = os.path.join('du_lieu', 'thu_5_15_khu_hoi.csv')
    # Ca 1: tep rong (0 byte)
    rong = os.path.join('du_lieu', 'thu_5_15_rong.csv')
    with open(rong, 'w', encoding='utf-8') as f:
        f.write('')
    goc, sau = khu_hai_lan(rong, tep_json, tep_ve)
    with open(tep_json, encoding='utf-8') as f:
        kiem_tra('tep rong: JSON = {}', json.load(f), {})
    kiem_tra('tep rong: khu hoi khong co dong', sau, [])
    # Ca 2: tep chi co dong tieu de
    chi_td = os.path.join('du_lieu', 'thu_5_15_chi_tieu_de.csv')
    with open(chi_td, 'w', encoding='utf-8') as f:
        f.write(';'.join(TIEU_DE) + '\n')
    goc, sau = khu_hai_lan(chi_td, tep_json, tep_ve)
    with open(tep_json, encoding='utf-8') as f:
        kiem_tra('tep chi co tieu de: JSON = {}', json.load(f), {})
    kiem_tra('tep chi co tieu de: khu hoi khong co dong', sau, [])
    # Ca 3: tep co tieu de tieng Viet
    goc, sau = khu_hai_lan('du_lieu/nhiet_do_thiet_bi.csv', tep_json, tep_ve)
    with open(tep_json, encoding='utf-8') as f:
        nd = f.read()
    kiem_tra('tieng Viet giu nguyen trong JSON', 'Động cơ bơm nước' in nd, True)
    kiem_tra('khu hoi: cung tap dong hop le', sorted(goc), sorted(sau))
    kiem_tra('so dong hop le = 5', len(sau), 5)
    return tong_ket()


if __name__ == '__main__':
    chay_kiem_thu()
