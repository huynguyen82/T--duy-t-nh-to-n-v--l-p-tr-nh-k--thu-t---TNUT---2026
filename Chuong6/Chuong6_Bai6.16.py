"""Bai 6.16 - Tra cuu tung ham thu vien (statistics, datetime) trong mot chuong
trinh do AI sinh (MINH HOA): ton tai? ten tham so? kieu tra ve?

Chay    : python Chuong6_Bai6.16.py
"""


MA_NHAN_DUOC = """
import statistics
from datetime import datetime, timedelta

thoi_diem = ['2026-11-20 08:00', '2026-11-20 08:05', '2026-11-20 08:10']
nhiet_do = [78.2, 81.5, 96.4]

t = [datetime.strptime(s, format='%Y-%m-%d %H:%M') for s in thoi_diem]
phut = [(x - t[0]).total_minutes() for x in t]
tb = statistics.average(nhiet_do)
dlc = statistics.stdev(nhiet_do)
tv = statistics.median(nhiet_do)
xu_huong = statistics.linear_regression(phut, nhiet_do)
print(tb, dlc, tv, xu_huong.slope)
"""


import inspect
import statistics
import sys
from datetime import datetime, timedelta

MAU = [78.2, 81.5, 96.4]
DOC = 'https://docs.python.org/3/library/'

# (loi goi trong ma, doi tuong chua, ten, cach goi thu, tai lieu)
LOI_GOI = [
    ("datetime.strptime(s, format=...)", datetime, 'strptime',
     lambda f: f('2026-11-20 08:00', format='%Y-%m-%d %H:%M'),
     DOC + 'datetime.html#datetime.datetime.strptime'),
    ("timedelta.total_minutes()", timedelta, 'total_minutes',
     lambda f: f(timedelta(minutes=5)), DOC + 'datetime.html#timedelta-objects'),
    ("statistics.average(ds)", statistics, 'average', lambda f: f(MAU),
     DOC + 'statistics.html'),
    ("statistics.stdev(ds)", statistics, 'stdev', lambda f: f(MAU),
     DOC + 'statistics.html#statistics.stdev'),
    ("statistics.median(ds)", statistics, 'median', lambda f: f(MAU),
     DOC + 'statistics.html#statistics.median'),
    ("statistics.linear_regression(x, y).slope", statistics, 'linear_regression',
     lambda f: f([0, 5, 10], MAU).slope, DOC + 'statistics.html#statistics.linear_regression'),
]


def tra_cuu(doi_tuong, ten, goi_thu):
    """Tra ve (ton_tai, chu_ky, ket_qua_goi_thu)."""
    if not hasattr(doi_tuong, ten):
        return False, '-', '-'
    ham = getattr(doi_tuong, ten)
    try:
        chu_ky = str(inspect.signature(ham))
    except (TypeError, ValueError):
        chu_ky = '(khong lay duoc chu ky - ham viet bang C)'
    try:
        kq = goi_thu(ham)
        kq = f'{type(kq).__name__}: {kq!r}'
    except Exception as e:
        kq = f'{type(e).__name__}: {e}'
    return True, chu_ky, kq


if __name__ == '__main__':
    for loi_goi, dt, ten, goi_thu, tai_lieu in LOI_GOI:
        print(loi_goi, '->', tra_cuu(dt, ten, goi_thu))
