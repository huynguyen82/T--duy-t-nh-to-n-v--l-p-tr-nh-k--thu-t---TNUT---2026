# Bài 2.10. Phiếu ghi năm thí nghiệm sai số (động cơ DC-01)

*Lời giải mẫu — học phần TEE109. Bài không yêu cầu chạy chương trình.*

**Thiết bị:** động cơ điện DC-01 — U = 380 V, I_dm = 50 A, cos φ = 0,85,
P = √3·U·I·cos φ ≈ 27,97 kW.
**Chương trình:** `Chuong2_Bai2.10_ThiNghiemSaiSo.py` (Python 3, máy tính
64 bit). Các kết quả dưới đây là kết quả chạy thật.

| TN | Phép tính trên dữ liệu thiết bị | Kết quả thực tế | Kết quả "mong đợi" | Bất thường? | Nguồn sai số |
|---|---|---|---|---|---|
| 1 | `55.0 >= 1.1 * 50` (quá tải nhẹ khi I ≥ 1,1·I_dm) | `1.1*50 = 55.00000000000001`; so sánh cho **False** | True | **Có** | Biểu diễn 1,1 không chính xác → phép so sánh đảo chiều |
| 2 | Cộng `P*0.1` 240 lần (24 h) so với `P*24` | 671,3428930136986 và 671,3428930136969; `==` cho **False** | Bằng nhau | **Có** | Tích lũy sai số làm tròn qua 240 phép cộng |
| 3 | `1870*7 // 1000` và `1870*7 / 1000` | 13 và 13,09 | 13,09 kWh | **Có** | Dùng nhầm chia nguyên `//` |
| 4 | Cộng 1 Wh 1 000 lần vào bộ đếm 10¹⁶ Wh | tăng **0,0** Wh; hai cách đặt ngoặc cho 0,0 và 2,0 | tăng 1 000 Wh | **Có** | Số nhỏ bị "nuốt" khi cộng vào số rất lớn; phép cộng không kết hợp |
| 5 | `95.0000001 - 95.0` (độ tăng nhiệt) | 9,999999406318238·10⁻⁸; sai số tương đối ~5,9·10⁻⁸ | 1·10⁻⁷ | **Có** | Triệt tiêu chữ số có nghĩa |

## Giải thích và biện pháp

1. **So sánh với ngưỡng tính toán (TN1).** Đây là thí nghiệm nguy hiểm nhất
   cho chương trình giám sát: một giá trị đúng bằng ngưỡng rơi sai nhánh. Biện
   pháp: tính sẵn ngưỡng dưới dạng hằng số đã làm tròn (`NGUONG = 55.0`), hoặc
   so sánh có dung sai `i >= nguong - 1e-9`, và **luôn có ca kiểm thử đúng bằng
   ngưỡng**.
2. **Tích lũy (TN2).** Độ lệch 10⁻¹² kWh không có ý nghĩa kỹ thuật, nhưng làm
   hỏng mọi phép `==`. Biện pháp: không so sánh số thực bằng `==`; dùng
   `math.isclose`; với tổng dài dùng `math.fsum`.
3. **Chia nguyên (TN3).** Lỗi lập trình, không phải giới hạn của máy. Biện
   pháp: chỉ dùng `//` khi bản chất bài toán là đếm nguyên.
4. **Bộ đếm lớn (TN4).** Bộ đếm năng lượng tích lũy lâu năm có thể "đứng yên".
   Biện pháp: lưu bộ đếm bằng **số nguyên** theo đơn vị nhỏ nhất (Wh) — số
   nguyên Python không mất chính xác.
5. **Triệt tiêu (TN5).** Khi cần độ tăng nhỏ của một đại lượng lớn, sai số
   tương đối của hiệu lớn hơn nhiều so với của từng số đo. Biện pháp: đo trực
   tiếp độ chênh nếu có thể; không dùng hiệu hai số rất gần nhau làm mẫu số.
