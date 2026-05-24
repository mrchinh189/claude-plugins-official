---
name: requirements-elicitation
description: Sử dụng khi người dùng cần khai thác/làm rõ yêu cầu nghiệp vụ, chuẩn bị phỏng vấn stakeholder, chạy workshop, áp dụng MoSCoW, phân biệt yêu cầu functional/non-functional, hoặc nói tới "elicitation", "thu thập yêu cầu", "phân tích nhu cầu", "làm rõ scope". Cung cấp kỹ thuật và checklist khai thác yêu cầu cho ứng dụng doanh nghiệp/ERP.
version: 1.0.0
---

# Khai thác Yêu cầu (Requirements Elicitation)

Hướng dẫn khai thác yêu cầu một cách có hệ thống cho Business Analyst ứng dụng doanh nghiệp.

## Khi nào áp dụng

Khi cần biến nhu cầu mơ hồ của stakeholder thành yêu cầu rõ ràng, đầy đủ, không mâu thuẫn — trước khi viết BRD/user story.

## Các kỹ thuật khai thác (chọn theo ngữ cảnh)

| Kỹ thuật | Dùng khi | Lưu ý |
|---|---|---|
| Phỏng vấn 1-1 | Cần chiều sâu, chủ đề nhạy cảm | Chuẩn bị câu hỏi mở; ghi chú actor/đau điểm |
| Workshop (JAD) | Nhiều phòng ban, cần đồng thuận nhanh | Có facilitator; chốt quyết định ngay |
| Quan sát (job shadowing) | Quy trình vận hành thực tế khác tài liệu | Phát hiện workaround ẩn |
| Phân tích tài liệu | Có hệ thống/quy trình cũ | Đối chiếu as-is thực tế |
| Khảo sát | Số đông người dùng cuối | Câu hỏi đóng để định lượng |
| Prototyping | Yêu cầu UI khó mô tả bằng lời | Lấy phản hồi sớm |

## Bộ câu hỏi nền tảng (luôn hỏi)

1. **Vấn đề & giá trị**: Vấn đề thực sự là gì? Nếu không làm thì sao? Đo lường thành công thế nào?
2. **Actor & quyền**: Ai dùng? Vai trò/phân quyền nào? Ai phê duyệt?
3. **Quy trình**: Luồng hiện tại từng bước? Ngoại lệ xảy ra khi nào? Tần suất?
4. **Dữ liệu**: Dữ liệu vào/ra? Nguồn? Quy tắc hợp lệ? Lưu trữ/lưu vết bao lâu?
5. **Tích hợp**: Liên kết hệ thống nào (ERP, HR, kế toán)? Đồng bộ hay bất đồng bộ?
6. **Phi chức năng**: Hiệu năng, số người dùng đồng thời, bảo mật, tuân thủ, khả dụng (SLA).
7. **Ràng buộc**: Ngân sách, thời hạn, công nghệ bắt buộc, quy định pháp lý.

## Ưu tiên hóa bằng MoSCoW

- **Must**: thiếu là dự án thất bại / không tuân thủ.
- **Should**: quan trọng nhưng có giải pháp tạm.
- **Could**: nice-to-have, làm nếu còn nguồn lực.
- **Won't (this time)**: ghi nhận nhưng để sau (chống scope creep).

## Tín hiệu cảnh báo cần đào sâu

- Từ ngữ mơ hồ: "tự động", "linh hoạt", "thân thiện" → yêu cầu định lượng.
- Yêu cầu mô tả giải pháp thay vì nhu cầu ("thêm nút X") → hỏi "để làm gì?".
- Mâu thuẫn giữa các stakeholder → ghi nhận và đưa lên người có quyền quyết (A trong RACI).
- Quy trình "luôn luôn/không bao giờ" → tìm ngoại lệ thực tế.

## Đầu ra của bước khai thác

Một danh sách yêu cầu thô đã làm rõ, đủ để chuyển sang `/enterprise-ba-toolkit:brd` hoặc `/enterprise-ba-toolkit:user-story`. Mỗi mục nên có: nhu cầu nghiệp vụ, actor, quy tắc, ràng buộc, mức ưu tiên MoSCoW.
