---
description: Dựng Requirements Traceability Matrix (RTM) liên kết business need đến yêu cầu, thiết kế, test case
argument-hint: "[đường dẫn thư mục yêu cầu, mặc định docs/requirements]"
allowed-tools: [Read, Glob, Grep, Write, Edit]
---

# Requirements Traceability Matrix (RTM)

Mục tiêu: đảm bảo **không yêu cầu nào bị bỏ sót** và **không hạng mục nào thừa** — mọi yêu cầu đều truy được ngược về một nhu cầu nghiệp vụ và xuôi tới test case.

Phạm vi quét: **$ARGUMENTS** (mặc định `docs/requirements/`).

## Quy trình

1. **Thu thập mã định danh**: dùng Grep tìm các pattern `BR-\d+`, `FR-\d+`, `NFR-\d+`, `US-\d+`, `TC-\d+` trong phạm vi quét.
2. **Xây liên kết** theo chuỗi truy vết:

   `Business Need → BR → FR/NFR → User Story → Design/Component → Test Case`

3. **Phát hiện lỗ hổng (gap)**:
   - FR không gắn với BR nào → có thể là scope creep.
   - BR không có FR/US nào → yêu cầu chưa được triển khai.
   - Yêu cầu không có TC → thiếu kiểm thử (rủi ro chất lượng).

4. **Xuất bảng RTM** dạng Markdown:

```markdown
| Business Need | BR | FR/NFR | User Story | Thành phần/Module | Test Case | Trạng thái |
|---|---|---|---|---|---|---|
| Giảm thời gian phê duyệt | BR-001 | FR-012 | US-034 | approval-service | TC-101 | Covered |
| ... | ... | ... | ... | ... | ... | Gap: thiếu TC |
```

5. Ghi vào `docs/requirements/RTM.md` và **liệt kê riêng phần "Gaps cần xử lý"** ở cuối.

## Đầu ra mong đợi

- Bảng RTM đầy đủ.
- Danh sách gap (yêu cầu mồ côi / yêu cầu chưa có test) kèm khuyến nghị hành động.
- Tỷ lệ độ phủ: % yêu cầu đã có test case.
