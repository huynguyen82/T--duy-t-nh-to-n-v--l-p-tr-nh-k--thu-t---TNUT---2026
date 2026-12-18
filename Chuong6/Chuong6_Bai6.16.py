"""Bai 6.16 - Goi thu tung ham thu vien (statistics, datetime) trong mot chuong
trinh do AI sinh (MINH HOA): ton tai? cach truyen tham so? kieu tra ve?

Chay    : python Chuong6_Bai6.16.py
"""


import statistics
from datetime import datetime, timedelta

MAU = [78.2, 81.5, 96.4]


def thu_strptime():
    return datetime.strptime('2026-11-20 08:00', format='%Y-%m-%d %H:%M')


def thu_total_minutes():
    return timedelta(minutes=5).total_minutes()


def thu_average():
    return statistics.average(MAU)


def thu_stdev():
    return statistics.stdev(MAU)


def thu_median():
    return statistics.median(MAU)


def thu_linear_regression():
    return statistics.linear_regression([0, 5, 10], MAU).slope


LOI_GOI = [['datetime.strptime(s, format=...)', thu_strptime],
           ['timedelta.total_minutes()', thu_total_minutes],
           ['statistics.average(ds)', thu_average],
           ['statistics.stdev(ds)', thu_stdev],
           ['statistics.median(ds)', thu_median],
           ['statistics.linear_regression(x, y).slope', thu_linear_regression]]


def goi_thu(mo_ta, ham):
    """Hieu ung phu: goi ham() va in ket qua (kem kieu) hoac ngoai le."""
    try:
        kq = ham()
        print(f'{mo_ta:<42} -> {type(kq)}: {kq}')
    except Exception as e:
        print(f'{mo_ta:<42} -> LOI {type(e).__name__}: {e}')


if __name__ == '__main__':
    for mo_ta, ham in LOI_GOI:
        goi_thu(mo_ta, ham)
