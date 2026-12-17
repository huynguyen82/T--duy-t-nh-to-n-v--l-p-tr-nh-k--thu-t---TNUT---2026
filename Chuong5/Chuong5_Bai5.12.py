"""Bai 5.12 - Ghi 10 so Fibonacci vao du_lieu/fib.txt, doc lai; so sanh che do
'w' va 'a'.

Chay    : python Chuong5_Bai5.12.py
"""


import os

TEP = os.path.join('du_lieu', 'fib.txt')


def fibonacci(n):
    """Gia thiet: n nguyen >= 0. Tra ve danh sach n so Fibonacci dau tien."""
    day, a, b = [], 0, 1
    for _ in range(n):
        day.append(a)
        a, b = b, a + b
    return day


def ghi_tep(day, ten_tep, che_do='w'):
    """Hieu ung phu: ghi moi so mot dong vao ten_tep voi che_do 'w' hoac 'a'."""
    os.makedirs(os.path.dirname(ten_tep), exist_ok=True)
    with open(ten_tep, che_do, encoding='utf-8') as f:
        for so in day:
            f.write(f'{so}\n')


def doc_tep(ten_tep):
    """Tra ve danh sach so nguyen doc tu ten_tep (moi dong mot so)."""
    with open(ten_tep, encoding='utf-8') as f:
        return [int(dong) for dong in f]


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    ghi_tep(fibonacci(10), TEP)
    print(doc_tep(TEP))
