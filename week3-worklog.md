# BÁO CÁO TIẾN ĐỘ TUẦN 3 (WEEKLY WORKLOG - WEEK 3)

- **Đề tài:** On-Demand (On-the-Fly) Image Resize Service with S3 Caching (Serverless)
- **Giảng viên hướng dẫn:** ThS. Huỳnh Xuân Phụng
- **Sinh viên thực hiện:** Nguyễn Chí Thành — MSSV: `24110326`
- **Môi trường triển khai:** AWS Academy Learner Lab | **Account ID:** `5748-3658-5943` | **Region:** `us-east-1`
- **GitHub Repository:** https://github.com/thanhzper1702/aws-serverless-image-resizer
- **Tổng thời gian thực hiện:** 9.0 giờ 

> **Giải trình nhận xét Tuần 2 (mục 15/12):** Ngày 15/12 (3.0 giờ) em chạy kiểm thử thủ công 4 kịch bản trên API Gateway, chụp ảnh minh chứng. Nhưng hôm đó em quên commit ảnh minh chứng, tới hôm cuối em mới nhớ và commit lên, nên ngày 15/12 không có commit trên repo github.

---

## 1. NỘI DUNG CÔNG VIỆC ĐÃ THỰC HIỆN (TUẦN 3)

### Thống kê thời gian thực hiện

| Ngày | Nội dung công việc | Số giờ | Commit đối chiếu |
| :--- | :--- | :---: | :---: |
| **20/12** | Thiết lập CloudWatch Dashboard (`image-resizer-dashboard`), Alarm (`image-resizer-errors-alarm`) và chụp ảnh minh chứng | 2.5 giờ | [`f9285b3`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/f9285b3e9f036863e2648c83411189963634543b) |
| **21/12** | Chạy benchmark RAM Lambda (`256 / 512 / 1024 MB`) với ảnh `anhlon.jpg`, lập bảng so sánh tốc độ và lưu minh chứng | 2.0 giờ | [`bde03b9`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/bde03b9) |
| **22/12** | Cấu hình S3 Lifecycle rule `expire-cached-images-30-days` cho `img-resize-cache-24110326` và kiểm tra trạng thái | 1.5 giờ | [`0b4bb65`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/0b4bb65) |
| **23/12** | Viết `scripts/deploy.sh`, xử lý lỗi CloudShell, chạy smoke tests (`400`, `404`, `302 X-Cache: HIT`) và hoàn thiện `week3-worklog.md` | 3.0 giờ | [`4ff4f62`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/4ff4f62), [`8d658d1`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/8d658d1) |
| **Tổng cộng** | | **9.0 giờ** | |

1. **Thiết lập giám sát & cảnh báo trên Amazon CloudWatch** 
   - Tạo dashboard `image-resizer-dashboard` theo dõi `Invocations`, `Duration`, `Errors`, `Throttles` của hàm `image-resizer-function`.
   - Tạo cảnh báo `image-resizer-errors-alarm` với điều kiện `Errors >= 1` trong chu kỳ 1 phút (trạng thái `OK`).
   - Bắn tập request kiểm thử đa kịch bản xác nhận biểu đồ cập nhật đủ `6` invocations, `0` errors.

2. **Thử nghiệm tối ưu bộ nhớ RAM Lambda (`256 / 512 / 1024 MB`)** 
   - Chạy benchmark tự động trên ảnh lớn `anhlon.jpg` (4.1 MB) ở kích thước `1024x768`, xóa cache trước mỗi lượt để đo chính xác cả `Cache MISS` và `Cache HIT`:

   | Mức RAM Lambda | Cache MISS (Resize + Lưu S3) | Cache HIT (Đọc thẳng từ Cache) | Chênh lệch tốc độ |
   | :--- | :---: | :---: | :---: |
   | **256 MB** | `5.96s` | `0.077s` | Nhanh hơn ~78 lần |
   | **512 MB** | `3.28s` | `0.077s` | Nhanh hơn ~43 lần |
   | **1024 MB** | `2.18s` | `0.067s` | Nhanh hơn ~32 lần |

   - **Kết luận:** Mức **`512 MB`** là điểm cân bằng tối ưu giữa tốc độ xử lý (giảm gần một nửa thời gian so với 256 MB) và chi phí vận hành. Sau khi benchmark đã trả cấu hình hàm về `512 MB`.

3. **Cấu hình S3 Lifecycle 30 ngày cho Cache Bucket**
   - Thiết lập rule `expire-cached-images-30-days` (`Enabled`) áp dụng toàn bộ bucket `img-resize-cache-24110326` để tự động xóa ảnh cache sau 30 ngày (`Day 30 - Objects expire`), giữ nguyên `img-resize-origin-24110326` không bị ảnh hưởng.

4. **Xây dựng kịch bản triển khai tự động (`scripts/deploy.sh`)** 
   - Viết script Bash tự động đóng gói `src/lambda_function.py`, cập nhật mã nguồn và cấu hình (`512 MB`, `15s`, biến môi trường), đồng thời chạy kiểm thử hồi quy (`400`, `404`, `302 X-Cache: HIT`).

---

## 2. DANH MỤC MINH CHỨNG TUẦN 3 (`docs/evidence-week3/`)

| STT | Tên file ảnh | Nội dung minh chứng | Commit |
| :---: | :--- | :--- | :---: |
| 01 | [`01-cloudwatch-dashboard.png`](https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week3/01-cloudwatch-dashboard.png) | Dashboard `image-resizer-dashboard` hiển thị 6 Invocations, 0 Errors và đường Duration | [`f9285b3`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/f9285b3e9f036863e2648c83411189963634543b) |
| 02 | [`02-cloudwatch-alarm.png`](https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week3/02-cloudwatch-alarm.png) | Alarm `image-resizer-errors-alarm` (`Errors >= 1`) ở trạng thái `OK` | [`f9285b3`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/f9285b3e9f036863e2648c83411189963634543b) |
| 03 | [`03-lambda-memory-benchmark.png`](https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week3/03-lambda-memory-benchmark.png) | Kết quả benchmark `256 / 512 / 1024 MB` trên CloudShell | [`bde03b9`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/bde03b9) |
| 04 | [`04-s3-lifecycle-30days.png`](https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week3/04-s3-lifecycle-30days.png) | Rule `expire-cached-images-30-days` (`Enabled`, `Day 30`) trên `img-resize-cache-24110326` | [`0b4bb65`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/0b4bb65) |
| 05 | [`05-deploy-script-run.png`](https://github.com/thanhzper1702/aws-serverless-image-resizer/blob/main/docs/evidence-week3/05-deploy-script-run.png) | Kết quả chạy thành công `./scripts/deploy.sh` kèm smoke tests | [`8d658d1`](https://github.com/thanhzper1702/aws-serverless-image-resizer/commit/8d658d1) |

---

## 3. NHIỆM VỤ TUẦN TỚI (KẾ HOẠCH TUẦN 4 - TUẦN CUỐI)
1. Kiểm thử tổng thể End-to-End và đo lường thống kê độ trễ Cache Hit vs. Cache Miss.
2. Thống kê chi phí thực tế trên AWS Billing & Cost Management (đối chiếu ngân sách $50 Learner Lab).
3. Viết script dọn dẹp tài nguyên (`teardown`) và hoàn thiện báo cáo tổng kết kèm video demo.

---

## 4. NHẬT KÝ SỬ DỤNG AI HỖ TRỢ (AI LOG)
## 4. NHẬT KÝ SỬ DỤNG AI HỖ TRỢ (AI LOG)

### AI Hỗ Trợ 1: Viết script benchmark RAM Lambda (`256 / 512 / 1024 MB`)
- **Công cụ:** Gemini
- **PROMPT:** `"hướng dẫn tôi cách test RAM 256, 512 với 1024 MB cho ảnh anhlon.jpg, nhớ xóa cache trước khi đo để xem tốc độ MISS với HIT chênh nhau như thế nào"`
- **AI TẠO RA:** Viết một vòng lặp Bash chạy trên CloudShell tự động đổi RAM qua `aws lambda update-function-configuration`, xóa ảnh cũ trên `img-resize-cache-24110326`, rồi dùng `curl` đo thời gian phản hồi cho cả 2 lượt gọi MISS và HIT.
- **SV ĐÃ SỬA:** chạy trực tiếp trên CloudShell , ghi lại kết quả thực tế 

### AI Hỗ Trợ 2: Viết file `scripts/deploy.sh` để triển khai và test nhanh
- **Công cụ:** Gemini
- **PROMPT:** `"viết file deploy.sh để tự động zip code lambda, update lại hàm với test nhanh mấy case 400, 404, hit cache "`
- **AI TẠO RA:** Đưa ra script Bash 4 bước: nén `src/lambda_function.py`, gọi `update-function-code`, cập nhật cấu hình (`512 MB`, `15s`, biến môi trường) và bắn 3 lệnh `curl` để kiểm tra hồi quy (`400`, `404`, `302 X-Cache: HIT`).
- **SV ĐÃ SỬA:** tạo file trên CloudShell chạy thử trước cho chắc ăn không lỗi, chụp lại kết quả 

### AI Hỗ Trợ 3: Tạo CloudWatch Dashboard/Alarm và hỏi vụ số liệu lên chậm
- **Công cụ:** Gemini
- **PROMPT:** `"hướng dẫn làm chặng 1 tạo dashboard với alarm trên CloudWatch, sao tôi curl 6 lần rồi mà dashboard mới hiện có 1 vậy"`
- **AI TẠO RA:** Chỉ cách tạo widget `Line`/`Number`, tạo Alarm `image-resizer-errors-alarm` (bỏ qua bước gửi email SNS do dùng Learner Lab), và giải thích CloudWatch hay cập nhật trễ vài phút nên cần chỉnh `Period: 1 minute` với bật tự làm mới.
- **SV ĐÃ SỬA:** vào AWS Console chỉnh lại `Statistic` sang `Sum`, chờ thêm một lát và bấm refresh thì dashboard nhảy đủ `6` Invocations, `0` Errors, Alarm ở trạng thái `OK` nên chụp lại 2 ảnh minh chứng
