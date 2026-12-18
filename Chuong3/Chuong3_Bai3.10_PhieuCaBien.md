# Bài 3.10. Phiếu ghi hai ca biên tự viết

*Lời giải mẫu — học phần TEE109. Bài không yêu cầu chạy chương trình.*

**Chương trình:** `Chuong3_Bai3.10.py`, khối phân loại `if-elif-else` với
I_dm = 50 A. Kết quả thực tế là kết quả chạy chương trình.

| Ca | T (°C) | I (A) | V (mm/s) | Kết quả dự kiến | Kết quả thực tế | Đạt? |
|---|---|---|---|---|---|---|
| B1 | 95,0 | 50,0 | 3,0 | THEO DOI | THEO DOI | Đạt |
| B2 | 70,0 | 60,0 | 2,0 | BINH THUONG | BINH THUONG | Đạt |

**Lý do chọn ca**

* **B1** — nhiệt độ **đúng bằng** ngưỡng CANH BAO (95 °C). Đặc tả dùng "lớn
  hơn 95", nên 95,0 chưa cảnh báo; đồng thời 95 > 80 nên phải là THEO DOI chứ
  không phải BINH THUONG. Ca này phát hiện cả lỗi viết `>=` thay cho `>` lẫn lỗi
  sắp sai thứ tự nhánh.
* **B2** — dòng điện **đúng bằng** 1,2·I_dm = 60 A, các đại lượng khác ở mức
  bình thường để không che điều kiện đang xét. Ngưỡng được tính bằng phép nhân
  số thực; ca này xác nhận phép so sánh cho kết quả đúng (với hệ số 1,2 thì
  `1.2 * 50 == 60.0`; với hệ số 1,1 thì không — xem bài 2.10, thí nghiệm 1).

**Kết luận:** hai ca đạt. Bộ kiểm thử đầy đủ cho khối phân loại (ba ca cho mỗi
ngưỡng: dưới, bằng, trên) được xây dựng ở bài 4.7, khi khối này đã thành hàm.
