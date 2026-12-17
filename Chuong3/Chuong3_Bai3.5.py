"""Bai 3.5 - Can bac hai bang vet can, tim kiem nhi phan, Newton-Raphson.

Dau vao : x >= 0, epsilon > 0.
Dau ra  : bang (ten, gia tri xap xi, so lan lap, sai so |ans^2 - x|).
Ghi chu : ham newton() la ban da sua (xu ly x = 0, x < 0, phong doan dau > 0).
Chay    : python Chuong3_Bai3.5.py
"""


def vet_can(x, epsilon, buoc=0.0001):
    """Gia thiet: x >= 0, epsilon > 0.
       Tra ve: (ans, so_buoc) hoac (None, so_buoc) neu vuot qua can bac hai
               ma chua dat sai so."""
    ans, so_buoc = 0.0, 0
    while abs(ans ** 2 - x) >= epsilon and ans * ans <= x:
        ans += buoc
        so_buoc += 1
    if abs(ans ** 2 - x) >= epsilon:
        return None, so_buoc
    return ans, so_buoc


def nhi_phan(x, epsilon):
    """Gia thiet: x >= 0, epsilon > 0. Tra ve (ans, so_buoc)."""
    thap, cao = 0.0, max(1.0, x)
    ans, so_buoc = (thap + cao) / 2, 0
    while abs(ans ** 2 - x) >= epsilon:
        if ans ** 2 < x:
            thap = ans
        else:
            cao = ans
        ans = (thap + cao) / 2
        so_buoc += 1
    return ans, so_buoc


def newton_sach(x, epsilon):
    """Dung nhu muc 3.5.3: phong doan dau x/2, khong kiem tra gi them."""
    g, so_buoc = x / 2.0, 0
    while abs(g * g - x) >= epsilon:
        g = g - (g * g - x) / (2 * g)
        so_buoc += 1
    return g, so_buoc


def bang_so_sanh(x, epsilon, newton):
    """Hieu ung phu: in bang so sanh ba thuat toan cho (x, epsilon)."""
    print(f'x = {x}, epsilon = {epsilon}')
    for ten, ham in (('Vet can', vet_can), ('Nhi phan', nhi_phan),
                     ('Newton', newton)):
        try:
            ans, so_buoc = ham(x, epsilon)
            print(f'  {ten:<9}| ans = {ans:.6f} | {so_buoc:>6} buoc'
                  f' | sai so {abs(ans * ans - x):.2e}')
        except ZeroDivisionError:
            print(f'  {ten:<9}| LOI: ZeroDivisionError')


def newton(x, epsilon, so_buoc_toi_da=1000):
    """Gia thiet: x >= 0, epsilon > 0.
       Tra ve: (ans, so_buoc) voi abs(ans*ans - x) < epsilon.
       Gay ra ValueError neu x < 0 hoac khong hoi tu sau so_buoc_toi_da.
       Hieu ung phu: khong co."""
    if x < 0:
        raise ValueError('Khong co can bac hai thuc cua so am')
    if x == 0:
        return 0.0, 0
    g, so_buoc = max(x / 2.0, 1.0), 0
    while abs(g * g - x) >= epsilon:
        if so_buoc >= so_buoc_toi_da:
            raise ValueError('Newton khong hoi tu')
        g = g - (g * g - x) / (2 * g)          # g > 0 luon dung voi x > 0
        so_buoc += 1
    return g, so_buoc


if __name__ == '__main__':
    for x, eps in [(25, 0.01), (0.25, 0.0001), (0, 0.01)]:
        bang_so_sanh(x, eps, newton)
