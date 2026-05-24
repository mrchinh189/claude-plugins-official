---
description: Chuyển yêu cầu nghiệp vụ thành user story theo chuẩn INVEST kèm acceptance criteria dạng Gherkin
argument-hint: "<tính năng / mã FR / mô tả nhu cầu người dùng>"
allowed-tools: [Read, Glob, Grep, Write, Edit]
---

# Sinh User Story (INVEST) + Acceptance Criteria (Gherkin)

Đầu vào: **$ARGUMENTS**

## Nguyên tắc INVEST

Mỗi story phải: **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable. Nếu một story quá to → tách (split) theo workflow steps, business rules, hoặc CRUD.

## Quy trình

1. Nếu đầu vào tham chiếu mã FR (vd `FR-012`), tìm trong `docs/requirements/` để lấy ngữ cảnh.
2. Với mỗi nhu cầu, viết story theo mẫu:

```markdown
### US-<id>: <tiêu đề ngắn>
**Là** <vai trò / persona>
**tôi muốn** <hành động / năng lực>
**để** <giá trị nghiệp vụ đạt được>

- Truy vết: <FR-xxx / BR-xxx>
- Ưu tiên (MoSCoW): Must / Should / Could / Won't
- Ước lượng: <story points>

#### Acceptance Criteria (Gherkin)
```gherkin
Scenario: <kịch bản chính>
  Given <điều kiện tiền đề>
  When <hành động>
  Then <kết quả mong đợi>

Scenario: <kịch bản ngoại lệ / biên>
  Given ...
  When ...
  Then ...
```
```

3. Luôn bao gồm ít nhất: 1 happy path + các edge case quan trọng (dữ liệu rỗng, sai quyền, vượt hạn mức, lỗi tích hợp). Với ứng dụng ERP/nội bộ, đặc biệt chú ý: phân quyền (authorization), luồng phê duyệt (approval), tính toàn vẹn dữ liệu, audit trail.

4. Ghi kết quả vào `docs/requirements/user-stories/` (hỏi nếu repo có quy ước khác).

## Lưu ý chất lượng

- Acceptance criteria phải **kiểm thử được** — tránh từ mơ hồ ("nhanh", "thân thiện"); lượng hóa khi có thể.
- Một story = một giá trị độc lập có thể demo. Nếu không demo được riêng → cân nhắc tách hoặc gộp.
- Khi cần độ sâu về cách viết acceptance criteria, kỹ năng `acceptance-criteria` sẽ tự kích hoạt để hỗ trợ.
