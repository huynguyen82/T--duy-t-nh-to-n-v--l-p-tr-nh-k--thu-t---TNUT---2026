"""Bai 4.2 - Ham co_chua(s1, s2) va ham kiem thu tu dong 5 ca.

Chay    : python Chuong4_Bai4.2.py
"""


def co_chua(s1, s2):
    """Gia thiet: s1, s2 la chuoi (str).
       Tra ve: True neu s1 la chuoi con cua s2 hoac s2 la chuoi con cua s1;
               False neu nguoc lai. Chuoi rong la chuoi con cua moi chuoi,
               nen chi can mot trong hai chuoi rong la ket qua True.
       Hieu ung phu: khong co."""
    return s1 in s2 or s2 in s1


CA_KIEM_THU = [('abc', 'b', True), ('b', 'abc', True), ('abc', 'xyz', False),
               ('abc', '', True), ('', '', True)]


def kiem_thu_co_chua():
    """Chay moi ca trong CA_KIEM_THU; in DAT/HONG; tra ve so ca hong."""
    hong = 0
    for so, (s1, s2, mong_doi) in enumerate(CA_KIEM_THU, start=1):
        thuc_te = co_chua(s1, s2)
        if thuc_te == mong_doi:
            print(f'Ca {so}: DAT  co_chua({s1!r}, {s2!r}) = {thuc_te}')
        else:
            hong += 1
            print(f'Ca {so}: HONG co_chua({s1!r}, {s2!r}) = {thuc_te},'
                  f' cho doi {mong_doi}')
    print(f'{len(CA_KIEM_THU) - hong}/{len(CA_KIEM_THU)} ca dat')
    return hong


if __name__ == '__main__':
    kiem_thu_co_chua()
