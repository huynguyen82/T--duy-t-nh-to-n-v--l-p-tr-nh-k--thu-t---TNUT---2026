# Bài giải mẫu tham khảo — TEE109 Tư duy tính toán và lập trình kỹ thuật
12-2026, Bài tập trong Bài giảng

Lời giải mẫu tham khảo cho **toàn bộ bài tập cuối chương** của bài giảng TEE109
(Trường Đại học Kỹ thuật Công nghiệp Thái Nguyên). Tài liệu chỉ dùng nội bộ cho
việc dạy và học học phần.

GV: Nguyễn Văn Huy, huynguyen@tnut.edu.vn

## Mỗi bài tập gồm:

* **Nếu yêu cầu Bài tập là lập trình:** Giải mẫu sẽ có 2 files:
  - `ChuongX_BaiX.Y.py` (mã hoàn chỉnh, chạy bằng cú pháp **python <ChuongX_BaiX.Y.py>**)
  - `ChuongX_BaiX.Y.ipynb` (Bài giải kèm theo phân tích từng bước, giải thích lệnh, kết quả chạy thật từng lệnh). **Nên đọc `.ipynb` trước.**
* **Nếu yêu cầu Bài tập làm bằng tay (tức tự lập luận và chạy chương trình bằng tay không sử dụng máy tính)** (đánh dấu ✍): Bài mẫu sẽ chi có file `.ipynb`, trình bày như làm trên giấy
  — bảng truy vết, lưu đồ (theo bảng 1.3), mã giả (theo mục 1.4.3).
* File `..._KiemThu.*`: bộ dữ liệu kiểm thử tự động.

## Cách chạy trên máy tính cá nhân

Cần **Python 3.10+**. Cài thư viện (matplotlib và Jupyter):

```bash
pip install -r requirements.txt
```

* **Tệp `.py`:** mở bằng Thonny / VS Code rồi Run. Chú ý luôn chạy **trong thư mục
  chương** (`cd Chuong5`) tức thu mục hiện thời luôn phải là "ChuongX" chứa file đó. Vì nhiều bài đọc/ghi tệp (file) trong `du_lieu/` và
  `import` các module ở cùng thư mục theo chương. Nếu không chương trình **sẽ báo lỗi không tìm thấy file/thư mục**
* **Tệp `.ipynb`:** mở bằng VS Code (phần mở rộng Jupyter) hoặc `jupyter notebook`,
  chọn *Run All*. Notebook đã chạy sẵn nên đọc thẳng trên GitHub cũng được.

## Cách chạy bằng Google Colab (cloud, laptop/điện thoại không cần cài thêm gì ngoài trình duyệt)

**Cách 1 — mở một notebook.** Mở notebook trên GitHub, rồi trong thanh địa chỉ
thay `github.com` bằng `colab.research.google.com/github`:

```
https://github.com/<tài-khoản>/<kho>/blob/main/Chuong2/Chuong2_Bai2.1.ipynb
https://colab.research.google.com/github/<tài-khoản>/<kho>/blob/main/Chuong2/Chuong2_Bai2.1.ipynb
```

(Hoặc vào <https://colab.research.google.com> → **File → Open notebook** → thẻ
**GitHub** → dán địa chỉ kho.) Cách này đủ cho chương 1–3 và phần lớn chương 4.

**Cách 2 — bài cần tệp dữ liệu hoặc module** (4.10, chương 5, chương 6). Colab
chỉ mở riêng tệp notebook, nên phải tải cả kho về. Thêm **một ô mới ở đầu**
notebook, chạy ô đó trước rồi *Runtime → Run all*:

```python
!git clone https://github.com/<tài-khoản>/<kho>.git
%cd <kho>/Chuong5
```

(đổi `Chuong5` thành chương của bài). Dữ liệu sửa trên Colab mất khi đóng phiên;
muốn giữ thì *File → Save a copy in Drive*.

## Lưu ý

* **Bài 6.12–6.20:** mã đánh dấu **MINH HỌA** do người soạn chuẩn bị theo các kiểu
  lỗi ở bảng 6.7, không phải câu trả lời thật của công cụ AI nào. Khi làm bài,
  dán mã mình nhận được vào ô mã minh họa rồi chạy lại. Cột "giải thích của công
  cụ" (6.18) và phiếu khai báo AI do người học tự điền.
* **Đính chính đề** (giải thích trong notebook từng bài): 5.6 ca 3 đúng là
  **0,916** (không phải 0,8880); 3.5 ca 3 — kỳ vọng số bước không khớp kết quả
  chạy thật; 4.7 có bảy ngưỡng nên đủ bộ là 21 ca; 5.4 dùng tên `phan_tu_chung`;
  số bảng chương 5–6 theo đánh số cũ ("bảng 8.2" là bảng 6.7, "bảng 7.4" là
  bảng 6.4…).

## Danh mục bài

**Chương 1. Tư duy tính toán và thuật toán**

| Bài | Nội dung | Mở |
|---|---|---|
| 1.1 | Thuật toán cho người và thuật toán cho máy ✍ | [ipynb](Chuong1/Chuong1_Bai1.1.ipynb) |
| 1.2 | Phương pháp Heron ✍ | [ipynb](Chuong1/Chuong1_Bai1.2.ipynb) |
| 1.3 | Lưu đồ giải phương trình bậc hai ✍ | [ipynb](Chuong1/Chuong1_Bai1.3.ipynb) |
| 1.4 | Phân rã bài toán tính tiền điện ✍ | [ipynb](Chuong1/Chuong1_Bai1.4.ipynb) |
| 1.5 | Truy vết vòng lặp có lỗi ✍ | [ipynb](Chuong1/Chuong1_Bai1.5.ipynb) |
| 1.6 | Nhận dạng mẫu ✍ | [ipynb](Chuong1/Chuong1_Bai1.6.ipynb) |
| 1.7 | Trừu tượng hóa dữ liệu đo ✍ | [ipynb](Chuong1/Chuong1_Bai1.7.ipynb) |
| 1.8 | Lưu đồ phân loại tiết diện dây dẫn ✍ | [ipynb](Chuong1/Chuong1_Bai1.8.ipynb) |
| 1.9 | Thuật toán không dừng (dãy Collatz) ✍ | [ipynb](Chuong1/Chuong1_Bai1.9.ipynb) |
| 1.10 | Bài tập tích hợp: phân rã đề bài và lập lưu đồ (TL1) ✍ | [ipynb](Chuong1/Chuong1_Bai1.10.ipynb) |

**Chương 2. Kiểu dữ liệu, biểu thức, vào/ra**

| Bài | Nội dung | Mở |
|---|---|---|
| 2.1 | Chuyển công thức kỹ thuật thành biểu thức Python | [py](Chuong2/Chuong2_Bai2.1.py) · [ipynb](Chuong2/Chuong2_Bai2.1.ipynb) |
| 2.2 | Phân tích một số thành giờ, phút, giây | [py](Chuong2/Chuong2_Bai2.2.py) · [ipynb](Chuong2/Chuong2_Bai2.2.ipynb) |
| 2.3 | Ngày sinh | [py](Chuong2/Chuong2_Bai2.3.py) · [ipynb](Chuong2/Chuong2_Bai2.3.ipynb) |
| 2.4 | Số lẻ lớn nhất trong ba số | [py](Chuong2/Chuong2_Bai2.4.py) · [ipynb](Chuong2/Chuong2_Bai2.4.ipynb) |
| 2.5 | Hệ nhị phân | [py](Chuong2/Chuong2_Bai2.5.py) · [ipynb](Chuong2/Chuong2_Bai2.5.ipynb) |
| 2.6 | Thí nghiệm về tích lũy sai số | [py](Chuong2/Chuong2_Bai2.6.py) · [ipynb](Chuong2/Chuong2_Bai2.6.ipynb) |
| 2.7 | So sánh số thực | [py](Chuong2/Chuong2_Bai2.7.py) · [ipynb](Chuong2/Chuong2_Bai2.7.ipynb) |
| 2.8 | Mô phỏng tràn số 16 bit | [py](Chuong2/Chuong2_Bai2.8.py) · [ipynb](Chuong2/Chuong2_Bai2.8.ipynb) |
| 2.9 | Bảng kết quả có định dạng | [py](Chuong2/Chuong2_Bai2.9.py) · [ipynb](Chuong2/Chuong2_Bai2.9.ipynb) |
| 2.10 | Bài tập tích hợp: chương trình đầu tiên cho động cơ DC-01 (TH1) | [py](Chuong2/Chuong2_Bai2.10.py) · [ipynb](Chuong2/Chuong2_Bai2.10.ipynb) |

**Chương 3. Cấu trúc điều khiển**

| Bài | Nội dung | Mở |
|---|---|---|
| 3.1 | In ký tự X n lần | [py](Chuong3/Chuong3_Bai3.1.py) · [ipynb](Chuong3/Chuong3_Bai3.1.ipynb) |
| 3.2 | Tổng các số nguyên tố | [py](Chuong3/Chuong3_Bai3.2.py) · [ipynb](Chuong3/Chuong3_Bai3.2.ipynb) |
| 3.3 | Số lẻ lớn nhất trong 10 số nhập vào | [py](Chuong3/Chuong3_Bai3.3.py) · [ipynb](Chuong3/Chuong3_Bai3.3.ipynb) |
| 3.4 | Bảng tra tiết diện dây dẫn (nhập liên tiếp) | [py](Chuong3/Chuong3_Bai3.4.py) · [ipynb](Chuong3/Chuong3_Bai3.4.ipynb) |
| 3.5 | Xấp xỉ căn bậc hai bằng ba phương pháp | [py](Chuong3/Chuong3_Bai3.5.py) · [ipynb](Chuong3/Chuong3_Bai3.5.ipynb) |
| 3.6 | Tòa nhà Empire State | [py](Chuong3/Chuong3_Bai3.6.py) · [ipynb](Chuong3/Chuong3_Bai3.6.ipynb) |
| 3.7 | Thống kê số liệu đo | [py](Chuong3/Chuong3_Bai3.7.py) · [ipynb](Chuong3/Chuong3_Bai3.7.ipynb) |
| 3.8 | Dãy Collatz có giới hạn an toàn | [py](Chuong3/Chuong3_Bai3.8.py) · [ipynb](Chuong3/Chuong3_Bai3.8.ipynb) |
| 3.9 | Ma trận và hoán vị hàng cột | [py](Chuong3/Chuong3_Bai3.9.py) · [ipynb](Chuong3/Chuong3_Bai3.9.ipynb) |
| 3.10 | Bài tập tích hợp: phân loại trạng thái động cơ DC-01 (TL2–TH2) | [py](Chuong3/Chuong3_Bai3.10.py) · [ipynb](Chuong3/Chuong3_Bai3.10.ipynb) |

**Chương 4. Hàm và tổ chức chương trình**

| Bài | Nội dung | Mở |
|---|---|---|
| 4.1 | Hàm tim_nghiem tổng quát | [py](Chuong4/Chuong4_Bai4.1.py) · [ipynb](Chuong4/Chuong4_Bai4.1.ipynb) |
| 4.2 | Hàm co_chua | [py](Chuong4/Chuong4_Bai4.2.py) · [ipynb](Chuong4/Chuong4_Bai4.2.ipynb) |
| 4.3 | Hàm nhan với số tham số thay đổi | [py](Chuong4/Chuong4_Bai4.3.py) · [ipynb](Chuong4/Chuong4_Bai4.3.ipynb) |
| 4.4 | Phạm vi biến ✍ | [ipynb](Chuong4/Chuong4_Bai4.4.ipynb) |
| 4.5 | Tách chương trình tính tiền điện | [py](Chuong4/Chuong4_Bai4.5.py) · [ipynb](Chuong4/Chuong4_Bai4.5.ipynb) |
| 4.6 | Hàm xử lý số liệu đo | [py](Chuong4/Chuong4_Bai4.6.py) · [ipynb](Chuong4/Chuong4_Bai4.6.ipynb) |
| 4.7 | Hàm phân loại trạng thái | [py](Chuong4/Chuong4_Bai4.7.py) · [ipynb](Chuong4/Chuong4_Bai4.7.ipynb) |
| 4.8 | Hàm chuyển đơn vị | [py](Chuong4/Chuong4_Bai4.8.py) · [ipynb](Chuong4/Chuong4_Bai4.8.ipynb) |
| 4.9 | So sánh hai cách tổ chức mã | [py](Chuong4/Chuong4_Bai4.9.py) · [ipynb](Chuong4/Chuong4_Bai4.9.ipynb) |
| 4.10 | Bài tập tích hợp: chia chương trình DC-01 thành hàm (TH3) | [py](Chuong4/Chuong4_Bai4.10.py) · [ipynb](Chuong4/Chuong4_Bai4.10.ipynb) |
| 4.10 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | [py](Chuong4/Chuong4_Bai4.10_KiemThu.py) · [ipynb](Chuong4/Chuong4_Bai4.10_KiemThu.ipynb) |

**Chương 5. Cấu trúc dữ liệu, module và tệp**

| Bài | Nội dung | Mở |
|---|---|---|
| 5.1 | Thao tác cơ bản trên danh sách | [py](Chuong5/Chuong5_Bai5.1.py) · [ipynb](Chuong5/Chuong5_Bai5.1.ipynb) |
| 5.2 | Lát cắt ✍ | [ipynb](Chuong5/Chuong5_Bai5.2.ipynb) |
| 5.3 | Bí danh ✍ | [ipynb](Chuong5/Chuong5_Bai5.3.ipynb) |
| 5.4 | Hàm phan_tu_chung | [py](Chuong5/Chuong5_Bai5.4.py) · [ipynb](Chuong5/Chuong5_Bai5.4.ipynb) |
| 5.5 | Đếm ký tự | [py](Chuong5/Chuong5_Bai5.5.py) · [ipynb](Chuong5/Chuong5_Bai5.5.ipynb) |
| 5.6 | Bảng tra có nội suy | [py](Chuong5/Chuong5_Bai5.6.py) · [ipynb](Chuong5/Chuong5_Bai5.6.ipynb) |
| 5.7 | Thống kê theo nhóm | [py](Chuong5/Chuong5_Bai5.7.py) · [ipynb](Chuong5/Chuong5_Bai5.7.ipynb) |
| 5.8 | Bảng số liệu hai chiều | [py](Chuong5/Chuong5_Bai5.8.py) · [ipynb](Chuong5/Chuong5_Bai5.8.ipynb) |
| 5.9 | Loại bỏ trùng lặp giữ thứ tự | [py](Chuong5/Chuong5_Bai5.9.py) · [ipynb](Chuong5/Chuong5_Bai5.9.ipynb) |
| 5.10 | Bài tập tích hợp: chọn cấu trúc dữ liệu cho DC-01 (TL3) | [py](Chuong5/Chuong5_Bai5.10.py) · [ipynb](Chuong5/Chuong5_Bai5.10.ipynb) |
| 5.10 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | [py](Chuong5/Chuong5_Bai5.10_KiemThu.py) · [ipynb](Chuong5/Chuong5_Bai5.10_KiemThu.ipynb) |
| 5.11 | Module hình học | [py](Chuong5/Chuong5_Bai5.11.py) · [ipynb](Chuong5/Chuong5_Bai5.11.ipynb) |
| 5.12 | Ghi và đọc dãy Fibonacci | [py](Chuong5/Chuong5_Bai5.12.py) · [ipynb](Chuong5/Chuong5_Bai5.12.ipynb) |
| 5.13 | Đếm dòng, từ và ký tự | [py](Chuong5/Chuong5_Bai5.13.py) · [ipynb](Chuong5/Chuong5_Bai5.13.ipynb) |
| 5.14 | Đọc tệp số liệu đo | [py](Chuong5/Chuong5_Bai5.14.py) · [ipynb](Chuong5/Chuong5_Bai5.14.ipynb) |
| 5.15 | Chuyển đổi định dạng CSV ↔ JSON | [py](Chuong5/Chuong5_Bai5.15.py) · [ipynb](Chuong5/Chuong5_Bai5.15.ipynb) |
| 5.16 | Bảng quy tắc và cài đặt — tệp máy bơm | [py](Chuong5/Chuong5_Bai5.16.py) · [ipynb](Chuong5/Chuong5_Bai5.16.ipynb) |
| 5.17 | Ghi báo cáo ra tệp | [py](Chuong5/Chuong5_Bai5.17.py) · [ipynb](Chuong5/Chuong5_Bai5.17.ipynb) |
| 5.18 | Gộp nhiều tệp | [py](Chuong5/Chuong5_Bai5.18.py) · [ipynb](Chuong5/Chuong5_Bai5.18.ipynb) |
| 5.19 | Tệp cấu hình | [py](Chuong5/Chuong5_Bai5.19.py) · [ipynb](Chuong5/Chuong5_Bai5.19.ipynb) |
| 5.20 | Bài tập tích hợp: đọc, làm sạch và biểu diễn số liệu đo (TH4) | [py](Chuong5/Chuong5_Bai5.20.py) · [ipynb](Chuong5/Chuong5_Bai5.20.ipynb) |

**Chương 6. Kiểm thử, gỡ lỗi và làm việc với công cụ AI**

| Bài | Nội dung | Mở |
|---|---|---|
| 6.1 | Phân hoạch đầu vào | [py](Chuong6/Chuong6_Bai6.1.py) · [ipynb](Chuong6/Chuong6_Bai6.1.ipynb) |
| 6.2 | Hàm tong_chu_so | [py](Chuong6/Chuong6_Bai6.2.py) · [ipynb](Chuong6/Chuong6_Bai6.2.ipynb) |
| 6.3 | Kiểm thử hộp kính | [py](Chuong6/Chuong6_Bai6.3.py) · [ipynb](Chuong6/Chuong6_Bai6.3.ipynb) |
| 6.4 | Nhập liệu an toàn | [py](Chuong6/Chuong6_Bai6.4.py) · [ipynb](Chuong6/Chuong6_Bai6.4.ipynb) |
| 6.5 | Ngoại lệ hay giá trị trả về | [py](Chuong6/Chuong6_Bai6.5.py) · [ipynb](Chuong6/Chuong6_Bai6.5.ipynb) |
| 6.6 | Khẳng định trong hàm kỹ thuật | [py](Chuong6/Chuong6_Bai6.6.py) · [ipynb](Chuong6/Chuong6_Bai6.6.ipynb) |
| 6.7 | Săn lỗi — chương trình đã sửa | [py](Chuong6/Chuong6_Bai6.7.py) · [ipynb](Chuong6/Chuong6_Bai6.7.ipynb) |
| 6.7 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | [py](Chuong6/Chuong6_Bai6.7_KiemThu.py) · [ipynb](Chuong6/Chuong6_Bai6.7_KiemThu.ipynb) |
| 6.8 | Đọc vết ngăn xếp | [py](Chuong6/Chuong6_Bai6.8.py) · [ipynb](Chuong6/Chuong6_Bai6.8.ipynb) |
| 6.9 | Bộ kiểm thử hồi quy | [py](Chuong6/Chuong6_Bai6.9.py) · [ipynb](Chuong6/Chuong6_Bai6.9.ipynb) |
| 6.10 | Bài tập tích hợp: thiết kế ca kiểm thử và sửa lỗi (TL4) | [py](Chuong6/Chuong6_Bai6.10.py) · [ipynb](Chuong6/Chuong6_Bai6.10.ipynb) |
| 6.10 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | [py](Chuong6/Chuong6_Bai6.10_KiemThu.py) · [ipynb](Chuong6/Chuong6_Bai6.10_KiemThu.ipynb) |
| 6.11 | Viết yêu cầu đầy đủ ✍ | [ipynb](Chuong6/Chuong6_Bai6.11.ipynb) |
| 6.12 | Kiểm chứng hàm dem_vuot_nguong | [py](Chuong6/Chuong6_Bai6.12.py) · [ipynb](Chuong6/Chuong6_Bai6.12.ipynb) |
| 6.13 | Săn lỗi hai đoạn mã sinh tự động | [py](Chuong6/Chuong6_Bai6.13.py) · [ipynb](Chuong6/Chuong6_Bai6.13.ipynb) |
| 6.14 | Thực nghiệm về điểm biên | [py](Chuong6/Chuong6_Bai6.14.py) · [ipynb](Chuong6/Chuong6_Bai6.14.ipynb) |
| 6.15 | Sinh ca kiểm thử | [py](Chuong6/Chuong6_Bai6.15.py) · [ipynb](Chuong6/Chuong6_Bai6.15.ipynb) |
| 6.16 | Gọi hàm không tồn tại | [py](Chuong6/Chuong6_Bai6.16.py) · [ipynb](Chuong6/Chuong6_Bai6.16.ipynb) |
| 6.17 | Hiệu ứng phụ không khai báo | [py](Chuong6/Chuong6_Bai6.17.py) · [ipynb](Chuong6/Chuong6_Bai6.17.ipynb) |
| 6.18 | Giải thích thông báo lỗi | [py](Chuong6/Chuong6_Bai6.18.py) · [ipynb](Chuong6/Chuong6_Bai6.18.ipynb) |
| 6.19 | Phiếu khai báo sử dụng AI ✍ | [ipynb](Chuong6/Chuong6_Bai6.19.ipynb) |
| 6.20 | Bài tập tích hợp: kiểm tra mã AI và hoàn thiện chương trình (TL5–TH5) | [py](Chuong6/Chuong6_Bai6.20.py) · [ipynb](Chuong6/Chuong6_Bai6.20.ipynb) |
