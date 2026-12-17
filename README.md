# Bài giải mẫu thảm khảo — TEE109 Tư duy tính toán và lập trình kỹ thuật
12-2026, Bài tập trong Bài giảng

Lời giải mẫu tham khảo cho **toàn bộ bài tập cuối chương** của bài giảng TEE109
(Trường Đại học Kỹ thuật Công nghiệp Thái Nguyên). Tài liệu chỉ dùng nội bộ cho
việc dạy và học học phần.
GV: Nguyễn Văn Huy, huynguyen@tnut.edu.vn

## Mỗi bài gồm gì

Bài tập chia hai loại, và lời giải trình bày theo đúng loại của đề:

| Loại bài | Tệp | Nội dung |
|---|---|---|
| **Lập trình** — đề yêu cầu viết và chạy chương trình | `ChuongX_BaiX.Y.py` + `ChuongX_BaiX.Y.ipynb` | `.py`: mã nguồn **hoàn chỉnh, chạy được**, có đặc tả tệp ở đầu và docstring cho từng hàm. `.ipynb`: **phân tích chi tiết** — lựa chọn cách giải, giải thích tham số và từng dòng lệnh, đầu vào/đầu ra, kết quả chạy thật của từng bước và ý nghĩa lý thuyết. **Nên đọc tệp `.ipynb` trước.** |
| **Làm bằng tay** — đề yêu cầu truy vết, vẽ lưu đồ, viết mã giả, dự đoán kết quả, lập bảng, viết phiếu | chỉ `ChuongX_BaiX.Y.ipynb` | Lời giải trình bày **như làm trên giấy**: bảng truy vết từng bước, lưu đồ, mã giả, sơ đồ, phép tính tay. Không có tệp `.py`. Ba bài 4.4, 5.2, 5.3 có thêm **một** ô mã ở cuối vì chính đề yêu cầu "chạy để đối chiếu" sau khi đã dự đoán. |
| Bộ kiểm thử của bài tích hợp | `ChuongX_BaiX.Y_KiemThu.*` | Chạy tự động các ca kiểm thử, in ĐẠT/HỎNG. |

**Lưu đồ và sơ đồ** được vẽ theo quy ước bảng 1.3 của giáo trình (hình bầu dục:
Bắt đầu/Kết thúc; hình bình hành: Nhập/Xuất; hình chữ nhật: xử lý; hình thoi:
điều kiện có hai nhánh ghi *Đúng*/*Sai*). Ảnh được nhúng sẵn trong notebook và
có bản rời trong thư mục `hinh/` của từng chương. **Mã giả** viết theo quy ước
mục 1.4.3: `NHẬP`, `XUẤT`, `NẾU … THÌ … NGƯỢC LẠI`, `TRONG KHI … THÌ`,
`VỚI MỖI … TRONG …`, phép gán `←`, khối lệnh thể hiện bằng thụt dòng.

Mọi con số trong lời giải là **kết quả tính thật** (bảng truy vết của bài làm
bằng tay cũng được tính lại bằng máy khi soạn để không có số sai). Notebook đã
chạy sẵn nên đọc trực tiếp trên GitHub được, không cần cài đặt.

## Cài đặt

* **Python 3.10 trở lên** (bài 6.16 dùng `statistics.linear_regression`, có từ 3.10).
  Đã chạy kiểm trên Python 3.13.
* Thư viện ngoài chỉ có **matplotlib** (bài 5.20 vẽ đồ thị) và **Jupyter** để mở notebook:

```bash
pip install -r requirements.txt
```

Mọi thư viện khác (`math`, `os`, `csv`, `json`, `statistics`, `datetime`…) có sẵn trong Python.

## Cách chạy

**Tệp `.py`** (bài lập trình) — mở trong Thonny / VS Code rồi bấm Run, hoặc trong cửa sổ lệnh:

```bash
cd Chuong3
python Chuong3_Bai3.4.py
```

Luôn **chạy từ trong thư mục chương**, vì nhiều bài đọc/ghi tệp trong thư mục con
`du_lieu/` của chương. Một số bài có phần nhập từ bàn phím sau khi chạy xong các
ca kiểm thử: nhấn Enter trên dòng trống để thoát.

**Tệp `.ipynb`** — mở bằng VS Code (cài phần mở rộng Jupyter) hoặc:

```bash
jupyter notebook
```

rồi chọn notebook; *Run All* để chạy lại toàn bộ. Có thể sửa dữ liệu trong ô mã
và chạy lại để quan sát kết quả thay đổi.

## Lưu ý về các bài làm việc với công cụ AI (6.12 – 6.20)

Các đoạn mã đánh dấu **MINH HỌA** trong những bài này là mã do người soạn chuẩn bị
theo đúng các kiểu lỗi thường gặp (bảng 6.7 của bài giảng), **không phải kết quả
thật của một công cụ AI cụ thể**. Khi làm bài, người học dán mã mình thực sự nhận
được vào biến tương ứng (`MA_NHAN_DUOC`, `MA_LAN_1`…) rồi chạy lại notebook — bộ
kiểm thử và bảng kết quả tự cập nhật. Cột "giải thích của công cụ" trong bài 6.18
và các phiếu khai báo AI là phần người học tự điền.

## Một số chỗ lời giải khác với đề trong bài giảng

Khi chạy thật, lời giải phát hiện một số chỗ đề bài cần đính chính; notebook của
từng bài giải thích chi tiết:

* **Bài 5.6, ca 3:** đề cho kết quả mong đợi 0,8880 tại 32 °C; nội suy tuyến tính
  đúng là **0,916** (0,888 ứng với khoảng 34,3 °C).
* **Bài 3.5, ca 3:** kỳ vọng về số bước của phương pháp chia đôi và về lỗi của
  phương pháp Newton không khớp với kết quả chạy thật.
* **Bài 4.7:** đề ghi sáu ngưỡng/18 ca, nhưng bảng ở mục 3.1.4 có bảy ngưỡng nên
  bộ ca đầy đủ là 21 ca.
* **Bài 5.4:** tiêu đề ghi `uu_tien_phan_tu_chung`, nội dung ghi `phan_tu_chung`;
  lời giải dùng `phan_tu_chung`.
* **Số hiệu bảng ở chương 5–6** còn theo đánh số cũ: "bảng 6.4" là bảng 5.11;
  "bảng 7.4", "7.5", "7.6" là bảng 6.4, 6.5, 6.11; "bảng 8.2", "8.4" là bảng 6.7,
  6.9; "bài 6.4" trong bài 5.17 là bài 5.14.

## Danh mục bài

### Chương 1. Tư duy tính toán và thuật toán

| Bài | Nội dung | Cách làm | Lời giải |
|---|---|---|---|
| 1.1 | Thuật toán cho người và thuật toán cho máy | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.1.ipynb) |
| 1.2 | Phương pháp Heron | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.2.ipynb) |
| 1.3 | Lưu đồ giải phương trình bậc hai | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.3.ipynb) |
| 1.4 | Phân rã bài toán tính tiền điện | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.4.ipynb) |
| 1.5 | Truy vết vòng lặp có lỗi | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.5.ipynb) |
| 1.6 | Nhận dạng mẫu | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.6.ipynb) |
| 1.7 | Trừu tượng hóa dữ liệu đo | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.7.ipynb) |
| 1.8 | Lưu đồ phân loại tiết diện dây dẫn | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.8.ipynb) |
| 1.9 | Thuật toán không dừng (dãy Collatz) | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.9.ipynb) |
| 1.10 | Bài tập tích hợp: phân rã đề bài và lập lưu đồ (TL1) | Làm bằng tay | [`.ipynb`](Chuong1/Chuong1_Bai1.10.ipynb) |

### Chương 2. Kiểu dữ liệu, biểu thức, vào/ra

| Bài | Nội dung | Cách làm | Lời giải |
|---|---|---|---|
| 2.1 | Chuyển công thức kỹ thuật thành biểu thức Python | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.1.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.1.ipynb) |
| 2.2 | Phân tích một số thành giờ, phút, giây | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.2.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.2.ipynb) |
| 2.3 | Ngày sinh | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.3.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.3.ipynb) |
| 2.4 | Số lẻ lớn nhất trong ba số | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.4.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.4.ipynb) |
| 2.5 | Hệ nhị phân | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.5.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.5.ipynb) |
| 2.6 | Thí nghiệm về tích lũy sai số | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.6.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.6.ipynb) |
| 2.7 | So sánh số thực | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.7.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.7.ipynb) |
| 2.8 | Mô phỏng tràn số 16 bit | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.8.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.8.ipynb) |
| 2.9 | Bảng kết quả có định dạng | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.9.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.9.ipynb) |
| 2.10 | Bài tập tích hợp: chương trình đầu tiên cho động cơ DC-01 (TH1) | Lập trình | [`.py`](Chuong2/Chuong2_Bai2.10.py) · [`.ipynb`](Chuong2/Chuong2_Bai2.10.ipynb) |

### Chương 3. Cấu trúc điều khiển

| Bài | Nội dung | Cách làm | Lời giải |
|---|---|---|---|
| 3.1 | In ký tự X n lần | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.1.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.1.ipynb) |
| 3.2 | Tổng các số nguyên tố | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.2.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.2.ipynb) |
| 3.3 | Số lẻ lớn nhất trong 10 số nhập vào | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.3.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.3.ipynb) |
| 3.4 | Bảng tra tiết diện dây dẫn (nhập liên tiếp) | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.4.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.4.ipynb) |
| 3.5 | Xấp xỉ căn bậc hai bằng ba phương pháp | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.5.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.5.ipynb) |
| 3.6 | Tòa nhà Empire State | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.6.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.6.ipynb) |
| 3.7 | Thống kê số liệu đo | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.7.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.7.ipynb) |
| 3.8 | Dãy Collatz có giới hạn an toàn | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.8.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.8.ipynb) |
| 3.9 | Ma trận và hoán vị hàng cột | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.9.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.9.ipynb) |
| 3.10 | Bài tập tích hợp: phân loại trạng thái động cơ DC-01 (TL2–TH2) | Lập trình | [`.py`](Chuong3/Chuong3_Bai3.10.py) · [`.ipynb`](Chuong3/Chuong3_Bai3.10.ipynb) |

### Chương 4. Hàm và tổ chức chương trình

| Bài | Nội dung | Cách làm | Lời giải |
|---|---|---|---|
| 4.1 | Hàm tim_nghiem tổng quát | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.1.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.1.ipynb) |
| 4.2 | Hàm co_chua | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.2.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.2.ipynb) |
| 4.3 | Hàm nhan với số tham số thay đổi | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.3.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.3.ipynb) |
| 4.4 | Phạm vi biến | Làm bằng tay (chạy máy chỉ để đối chiếu) | [`.ipynb`](Chuong4/Chuong4_Bai4.4.ipynb) |
| 4.5 | Tách chương trình tính tiền điện | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.5.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.5.ipynb) |
| 4.6 | Hàm xử lý số liệu đo | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.6.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.6.ipynb) |
| 4.7 | Hàm phân loại trạng thái | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.7.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.7.ipynb) |
| 4.8 | Hàm chuyển đơn vị | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.8.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.8.ipynb) |
| 4.9 | So sánh hai cách tổ chức mã | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.9.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.9.ipynb) |
| 4.10 | Bài tập tích hợp: chia chương trình DC-01 thành hàm (TH3) | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.10.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.10.ipynb) |
| 4.10 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | Lập trình | [`.py`](Chuong4/Chuong4_Bai4.10_KiemThu.py) · [`.ipynb`](Chuong4/Chuong4_Bai4.10_KiemThu.ipynb) |

### Chương 5. Cấu trúc dữ liệu, module và tệp

| Bài | Nội dung | Cách làm | Lời giải |
|---|---|---|---|
| 5.1 | Thao tác cơ bản trên danh sách | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.1.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.1.ipynb) |
| 5.2 | Lát cắt | Làm bằng tay (chạy máy chỉ để đối chiếu) | [`.ipynb`](Chuong5/Chuong5_Bai5.2.ipynb) |
| 5.3 | Bí danh | Làm bằng tay (chạy máy chỉ để đối chiếu) | [`.ipynb`](Chuong5/Chuong5_Bai5.3.ipynb) |
| 5.4 | Hàm phan_tu_chung | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.4.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.4.ipynb) |
| 5.5 | Đếm ký tự | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.5.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.5.ipynb) |
| 5.6 | Bảng tra có nội suy | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.6.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.6.ipynb) |
| 5.7 | Thống kê theo nhóm | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.7.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.7.ipynb) |
| 5.8 | Bảng số liệu hai chiều | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.8.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.8.ipynb) |
| 5.9 | Loại bỏ trùng lặp giữ thứ tự | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.9.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.9.ipynb) |
| 5.10 | Bài tập tích hợp: chọn cấu trúc dữ liệu cho DC-01 (TL3) | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.10.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.10.ipynb) |
| 5.10 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.10_KiemThu.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.10_KiemThu.ipynb) |
| 5.11 | Module hình học | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.11.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.11.ipynb) |
| 5.12 | Ghi và đọc dãy Fibonacci | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.12.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.12.ipynb) |
| 5.13 | Đếm dòng, từ và ký tự | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.13.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.13.ipynb) |
| 5.14 | Đọc tệp số liệu đo | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.14.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.14.ipynb) |
| 5.15 | Chuyển đổi định dạng CSV ↔ JSON | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.15.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.15.ipynb) |
| 5.16 | Bảng quy tắc và cài đặt — tệp máy bơm | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.16.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.16.ipynb) |
| 5.17 | Ghi báo cáo ra tệp | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.17.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.17.ipynb) |
| 5.18 | Gộp nhiều tệp | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.18.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.18.ipynb) |
| 5.19 | Tệp cấu hình | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.19.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.19.ipynb) |
| 5.20 | Bài tập tích hợp: đọc, làm sạch và biểu diễn số liệu đo (TH4) | Lập trình | [`.py`](Chuong5/Chuong5_Bai5.20.py) · [`.ipynb`](Chuong5/Chuong5_Bai5.20.ipynb) |

### Chương 6. Kiểm thử, gỡ lỗi và làm việc với công cụ AI

| Bài | Nội dung | Cách làm | Lời giải |
|---|---|---|---|
| 6.1 | Phân hoạch đầu vào | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.1.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.1.ipynb) |
| 6.2 | Hàm tong_chu_so | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.2.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.2.ipynb) |
| 6.3 | Kiểm thử hộp kính | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.3.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.3.ipynb) |
| 6.4 | Nhập liệu an toàn | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.4.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.4.ipynb) |
| 6.5 | Ngoại lệ hay giá trị trả về | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.5.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.5.ipynb) |
| 6.6 | Khẳng định trong hàm kỹ thuật | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.6.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.6.ipynb) |
| 6.7 | Săn lỗi — chương trình đã sửa | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.7.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.7.ipynb) |
| 6.7 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.7_KiemThu.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.7_KiemThu.ipynb) |
| 6.8 | Đọc vết ngăn xếp | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.8.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.8.ipynb) |
| 6.9 | Bộ kiểm thử hồi quy | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.9.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.9.ipynb) |
| 6.10 | Bài tập tích hợp: thiết kế ca kiểm thử và sửa lỗi (TL4) | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.10.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.10.ipynb) |
| 6.10 (kiểm thử) | Bộ kiểm thử tự động cho chương trình của bài | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.10_KiemThu.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.10_KiemThu.ipynb) |
| 6.11 | Viết yêu cầu đầy đủ | Viết trên giấy | [`.ipynb`](Chuong6/Chuong6_Bai6.11.ipynb) |
| 6.12 | Kiểm chứng hàm dem_vuot_nguong | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.12.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.12.ipynb) |
| 6.13 | Săn lỗi hai đoạn mã sinh tự động | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.13.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.13.ipynb) |
| 6.14 | Thực nghiệm về điểm biên | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.14.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.14.ipynb) |
| 6.15 | Sinh ca kiểm thử | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.15.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.15.ipynb) |
| 6.16 | Gọi hàm không tồn tại | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.16.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.16.ipynb) |
| 6.17 | Hiệu ứng phụ không khai báo | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.17.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.17.ipynb) |
| 6.18 | Giải thích thông báo lỗi | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.18.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.18.ipynb) |
| 6.19 | Phiếu khai báo sử dụng AI | Viết trên giấy | [`.ipynb`](Chuong6/Chuong6_Bai6.19.ipynb) |
| 6.20 | Bài tập tích hợp: kiểm tra mã AI và hoàn thiện chương trình (TL5–TH5) | Lập trình | [`.py`](Chuong6/Chuong6_Bai6.20.py) · [`.ipynb`](Chuong6/Chuong6_Bai6.20.ipynb) |
