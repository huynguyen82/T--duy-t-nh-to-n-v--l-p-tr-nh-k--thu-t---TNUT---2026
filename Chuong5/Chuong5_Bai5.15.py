"""Bai 5.15 - Chuyen doi CSV -> JSON -> CSV cho so lieu do nhieu thiet bi.

Dau vao : du_lieu/nhiet_do_thiet_bi.csv
Dau ra  : du_lieu/ket_qua_5_15/*.json, *_khu_hoi.csv; bang kiem thu.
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
        doc = csv.reader(f, delimiter=';')
        next(doc, None)                      # bo tieu de (neu co)
        for truong in doc:
            if len(truong) < 5:
                continue
            try:
                gia_tri = float(truong[3])
            except ValueError:
                continue
            ket_qua.append([truong[0], truong[1], truong[2], gia_tri, truong[4]])
    return ket_qua


def csv_sang_json(tep_csv, tep_json):
    """Hieu ung phu: ghi tep_json {ma: {'ten', 'don_vi', 'so_do'}}.
       Tra ve tu dien da ghi."""
    du_lieu = {}
    for ma, ten, thoi_diem, gia_tri, don_vi in doc_csv_hop_le(tep_csv):
        tb = du_lieu.setdefault(ma, {'ten': ten, 'don_vi': don_vi, 'so_do': []})
        tb['so_do'].append([thoi_diem, gia_tri])
    with open(tep_json, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
    return du_lieu


def json_sang_csv(tep_json, tep_csv):
    """Hieu ung phu: ghi tep_csv (tieu de + moi phep do mot dong)."""
    with open(tep_json, encoding='utf-8') as f:
        du_lieu = json.load(f)
    with open(tep_csv, 'w', encoding='utf-8', newline='') as f:
        ghi = csv.writer(f, delimiter=';', lineterminator='\n')
        ghi.writerow(TIEU_DE)
        for ma, tb in du_lieu.items():
            for thoi_diem, gia_tri in tb['so_do']:
                ghi.writerow([ma, tb['ten'], thoi_diem, repr(gia_tri), tb['don_vi']])


def khu_hai_lan(tep_csv, thu_muc_ra):
    """Chuyen CSV -> JSON -> CSV trong thu_muc_ra.
       Tra ve (du_lieu_hop_le_goc, du_lieu_hop_le_sau, tep_json)."""
    os.makedirs(thu_muc_ra, exist_ok=True)
    goc = os.path.splitext(os.path.basename(tep_csv))[0]
    tep_json = os.path.join(thu_muc_ra, goc + '.json')
    tep_ve = os.path.join(thu_muc_ra, goc + '_khu_hoi.csv')
    csv_sang_json(tep_csv, tep_json)
    json_sang_csv(tep_json, tep_ve)
    return doc_csv_hop_le(tep_csv), doc_csv_hop_le(tep_ve), tep_json


_ket_qua = {'dat': 0, 'hong': 0}


def kiem_tra(mo_ta, thuc_te, mong_doi):
    """Hieu ung phu: in DAT/HONG cho mot ca kiem thu va cap nhat bo dem."""
    if thuc_te == mong_doi:
        _ket_qua['dat'] += 1
        print(f'  DAT  | {mo_ta}')
    else:
        _ket_qua['hong'] += 1
        print(f'  HONG | {mo_ta}: nhan {thuc_te!r}, cho doi {mong_doi!r}')


def tong_ket():
    """In tong so ca dat / hong va tra ve so ca hong."""
    print(f"Tong ket: {_ket_qua['dat']} dat, {_ket_qua['hong']} hong.")
    return _ket_qua['hong']


def chay_kiem_thu(thu_muc='du_lieu/ket_qua_5_15'):
    _ket_qua['dat'] = _ket_qua['hong'] = 0
    os.makedirs(thu_muc, exist_ok=True)
    rong = os.path.join(thu_muc, 'rong.csv')
    chi_td = os.path.join(thu_muc, 'chi_tieu_de.csv')
    open(rong, 'w', encoding='utf-8').close()
    with open(chi_td, 'w', encoding='utf-8') as f:
        f.write(';'.join(TIEU_DE) + '\n')
    for ten, tep in (('tep rong', rong), ('tep chi co tieu de', chi_td)):
        goc, sau, tep_json = khu_hai_lan(tep, thu_muc)
        with open(tep_json, encoding='utf-8') as f:
            kiem_tra(f'{ten}: JSON = {{}}', json.load(f), {})
        kiem_tra(f'{ten}: khu hoi khong co dong', sau, [])
    goc, sau, tep_json = khu_hai_lan('du_lieu/nhiet_do_thiet_bi.csv', thu_muc)
    with open(tep_json, encoding='utf-8') as f:
        nd = f.read()
    kiem_tra('tieng Viet giu nguyen trong JSON', 'Động cơ bơm nước' in nd, True)
    kiem_tra('khu hoi: cung tap dong hop le', sorted(goc), sorted(sau))
    kiem_tra('so dong hop le = 5', len(sau), 5)
    return tong_ket()


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    chay_kiem_thu()
