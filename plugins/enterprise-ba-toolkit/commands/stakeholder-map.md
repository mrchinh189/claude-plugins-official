---
description: Phân tích các bên liên quan bằng ma trận RACI và lưới Power/Interest, kèm chiến lược giao tiếp
argument-hint: "<tên dự án / sáng kiến>"
allowed-tools: [Read, Glob, Grep, Write, Edit]
---

# Phân tích Stakeholder

Đầu vào: **$ARGUMENTS**

Lập bản đồ các bên liên quan để BA biết: ai quyết định, ai cần được hỏi, ai cần được thông báo, và giao tiếp với mỗi nhóm thế nào.

## Quy trình

1. **Liệt kê stakeholder**: chủ đầu tư (sponsor), chủ sở hữu sản phẩm, người dùng cuối, phòng ban vận hành, IT/vận hành hệ thống, bộ phận tuân thủ/pháp chế, đối tác bên ngoài. Hỏi nếu thiếu.

2. **Lưới Power/Interest** (quyền lực / mức quan tâm):

```mermaid
quadrantChart
    title Power / Interest Grid
    x-axis "Mức quan tâm thấp" --> "Mức quan tâm cao"
    y-axis "Quyền lực thấp" --> "Quyền lực cao"
    quadrant-1 "Quản lý chặt (Manage Closely)"
    quadrant-2 "Giữ hài lòng (Keep Satisfied)"
    quadrant-3 "Theo dõi (Monitor)"
    quadrant-4 "Cập nhật thường xuyên (Keep Informed)"
    "Giám đốc tài chính": [0.4, 0.9]
    "Trưởng phòng vận hành": [0.9, 0.7]
    "Nhân viên nhập liệu": [0.8, 0.2]
    "Bộ phận tuân thủ": [0.3, 0.8]
```

3. **Ma trận RACI** cho các hoạt động/quyết định chính (R=Responsible thực thi, A=Accountable chịu trách nhiệm cuối, C=Consulted tham vấn, I=Informed được thông báo). Lưu ý: mỗi hoạt động chỉ có **đúng một A**.

```markdown
| Hoạt động / Quyết định | Sponsor | Product Owner | BA | IT | Vận hành | Tuân thủ |
|---|---|---|---|---|---|---|
| Duyệt phạm vi (scope) | A | R | C | I | C | I |
| Phê duyệt yêu cầu | A | R | R | C | C | C |
| Quyết định kiến trúc | I | C | C | A/R | I | C |
| Nghiệm thu (UAT) | A | R | C | C | R | C |
```

4. **Chiến lược giao tiếp**: với mỗi nhóm góc tư → kênh, tần suất, định dạng (báo cáo điều hành vs demo vs email cập nhật).

5. Ghi vào `docs/stakeholders/<slug>.md`.

## Đầu ra

- Lưới Power/Interest (Mermaid).
- Ma trận RACI (kiểm tra mỗi hoạt động có đúng một A).
- Kế hoạch giao tiếp ngắn gọn theo từng nhóm.
