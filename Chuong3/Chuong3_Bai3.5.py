"""Bai 3.5 - Can bac hai bang vet can, tim kiem nhi phan, Newton-Raphson.

Dau vao : x >= 0, epsilon > 0 - nhap tu ban phim.
Dau ra  : bang (ten, gia tri xap xi, so lan lap, sai so |ans^2 - x|).
Ghi chu : khoi Newton la ban da sua (xu ly x = 0, x < 0, phong doan dau > 0).
Chay    : python Chuong3_Bai3.5.py
"""


x = float(input('x = '))
epsilon = float(input('epsilon = '))
print(f'x = {x}, epsilon = {epsilon}')
if x < 0:
    print('  Vet can va nhi phan chi dung cho x >= 0')
else:
    # --- Vet can, buoc 0.0001
    buoc = 0.0001
    ans = 0.0
    so_buoc = 0
    while abs(ans ** 2 - x) >= epsilon and ans * ans <= x:
        ans += buoc
        so_buoc += 1
    if abs(ans ** 2 - x) >= epsilon:
        print(f'  Vet can  | khong dat sai so sau {so_buoc} buoc')
    else:
        print(f'  Vet can  | ans = {ans:.6f} | {so_buoc:>6} buoc | sai so {abs(ans * ans - x):.2e}')
    # --- Tim kiem nhi phan
    thap = 0.0
    cao = max(1.0, x)
    ans = (thap + cao) / 2
    so_buoc = 0
    while abs(ans ** 2 - x) >= epsilon:
        if ans ** 2 < x:
            thap = ans
        else:
            cao = ans
        ans = (thap + cao) / 2
        so_buoc += 1
    print(f'  Nhi phan | ans = {ans:.6f} | {so_buoc:>6} buoc | sai so {abs(ans * ans - x):.2e}')
# --- Newton-Raphson DA SUA
if x < 0:
    print('  Newton   | khong co can bac hai thuc cua so am')
elif x == 0:
    print('  Newton   | ans = 0.000000 |      0 buoc | sai so 0.00e+00')
else:
    g = max(x / 2.0, 1.0)                 # phong doan dau luon duong
    so_buoc = 0
    while abs(g * g - x) >= epsilon and so_buoc < 1000:
        g = g - (g * g - x) / (2 * g)     # g > 0 nen khong bao gio chia cho 0
        so_buoc += 1
    if abs(g * g - x) >= epsilon:
        print('  Newton   | khong hoi tu sau 1000 buoc')
    else:
        print(f'  Newton   | ans = {g:.6f} | {so_buoc:>6} buoc | sai so {abs(g * g - x):.2e}')
