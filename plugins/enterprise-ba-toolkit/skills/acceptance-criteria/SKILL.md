---
name: acceptance-criteria
description: Sử dụng khi người dùng viết hoặc rà soát acceptance criteria, điều kiện nghiệm thu, kịch bản Gherkin (Given/When/Then), Definition of Done, hoặc tiêu chí kiểm thử cho user story. Cung cấp khuôn mẫu viết tiêu chí chấp nhận kiểm thử được cho ứng dụng doanh nghiệp.
version: 1.0.0
---

# Viết Acceptance Criteria kiểm thử được

Hướng dẫn viết điều kiện nghiệm thu rõ ràng, kiểm thử được, không mơ hồ.

## Khi nào áp dụng

Khi cần định nghĩa "thế nào là xong/đạt" cho một user story hoặc yêu cầu, hoặc khi rà soát chất lượng tiêu chí hiện có.

## Nguyên tắc

1. **Kiểm thử được**: mỗi tiêu chí phải trả lời được Đạt/Không đạt một cách khách quan.
2. **Tập trung vào hành vi**, không vào cách hiện thực ("hệ thống làm gì", không phải "dùng bảng nào").
3. **Bao phủ đủ**: happy path + ngoại lệ + biên + phân quyền.
4. **Độc lập với UI** khi có thể (mô tả hành vi, không mô tả vị trí nút).

## Mẫu Gherkin

```gherkin
Scenario: <tên kịch bản mô tả ý định>
  Given <bối cảnh / trạng thái ban đầu>
    And <điều kiện bổ sung>
  When <một hành động kích hoạt>
  Then <kết quả quan sát được>
    And <hiệu ứng phụ: ghi log, gửi thông báo, cập nhật trạng thái>
```

Quy tắc: mỗi Scenario có **một** When chính. Nhiều When liên tiếp → tách kịch bản.

## Checklist độ bao phủ (đặc thù doanh nghiệp/ERP)

- [ ] Happy path: đầu vào hợp lệ → kết quả đúng.
- [ ] Biên dữ liệu: rỗng, tối đa, vượt ngưỡng (vd hạn mức phê duyệt).
- [ ] Phân quyền: vai trò không đủ quyền bị chặn đúng cách.
- [ ] Luồng phê duyệt: từ chối, thu hồi, phê duyệt nhiều cấp.
- [ ] Toàn vẹn dữ liệu: giao dịch thất bại không để lại dữ liệu nửa vời (atomic).
- [ ] Audit trail: ai làm gì, khi nào được ghi nhận.
- [ ] Tích hợp lỗi: hệ thống ngoài không phản hồi → xử lý duyên dáng (graceful).
- [ ] Tuân thủ: ràng buộc pháp lý/chính sách được thực thi.

## Ví dụ tốt vs chưa tốt

**Chưa tốt**: "Hệ thống xử lý đơn nhanh và thân thiện."
→ không đo được, không kiểm thử được.

**Tốt**:
```gherkin
Scenario: Phê duyệt đơn mua dưới hạn mức
  Given người dùng có vai trò "Quản lý" với hạn mức 50.000.000đ
    And đơn mua có giá trị 30.000.000đ ở trạng thái "Chờ duyệt"
  When người dùng phê duyệt đơn
  Then trạng thái đơn chuyển sang "Đã duyệt"
    And một bản ghi audit được tạo với mã người duyệt và thời gian
    And đơn được đẩy sang module tạo PO
```

## Quan hệ với Definition of Done

Acceptance criteria = điều kiện cho **một story cụ thể**. Definition of Done = chuẩn chung cho **mọi story** (đã review, có test, đã cập nhật tài liệu, đã pass UAT...). Đừng trộn lẫn hai thứ.
