"""Bai 4.1 - Dung ham tim_nghiem (tim kiem nhi phan) cho can bac 2, 3, 4.

Dau ra  : tong can2(25) + can3(-8) + can4(16) ~ 5.0 (sai so < 0.01);
          tim_nghiem(-8, 2, ...) tra ve None.
Chay    : python Chuong4_Bai4.1.py
"""


def tim_nghiem(x, bac, epsilon):
    """Dau vao:
           x, epsilon la so thuc; bac la so nguyen duong;
           epsilon > 0;
           neu x < 0 thi bac phai le.
       Dau ra:
           mot so thuc ans sao cho abs(ans**bac - x) < epsilon,
           hoac None neu khong ton tai nghiem thuc.
       Hieu ung phu: khong co.
    """
    if x < 0 and bac % 2 == 0:
        return None
    thap = min(-1.0, x)
    cao = max(1.0, x)
    ans = (thap + cao) / 2
    while abs(ans ** bac - x) >= epsilon:
        if ans ** bac < x:
            thap = ans
        else:
            cao = ans
        ans = (thap + cao) / 2
    return ans


if __name__ == '__main__':
    tong = (tim_nghiem(25, 2, 0.001) + tim_nghiem(-8, 3, 0.001)
            + tim_nghiem(16, 4, 0.001))
    print('Tong:', tong)
    print('tim_nghiem(-8, 2, 0.001) =', tim_nghiem(-8, 2, 0.001))
