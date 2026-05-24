---
description: Vẽ sơ đồ quy trình nghiệp vụ (as-is/to-be) bằng Mermaid kèm phân tích điểm nghẽn và cơ hội tự động hóa
argument-hint: "<tên quy trình nghiệp vụ, vd: quy trình phê duyệt mua hàng>"
allowed-tools: [Read, Glob, Grep, Write, Edit, Task]
---

# Lập Sơ đồ Quy trình (Process Mapping)

Đầu vào: **$ARGUMENTS**

Tạo sơ đồ quy trình nghiệp vụ trực quan bằng **Mermaid flowchart** (render được trên GitHub/IDE), tập trung vào ứng dụng ERP/vận hành nội bộ.

## Quy trình

1. **Làm rõ phạm vi quy trình**: điểm bắt đầu (trigger), điểm kết thúc, các actor/phòng ban tham gia, hệ thống liên quan. Hỏi nếu chưa rõ.

2. **Vẽ AS-IS** (hiện trạng) với swimlane theo vai trò:

```mermaid
flowchart TD
    subgraph NhanVien["Nhân viên"]
        A[Tạo đề nghị mua hàng] --> B{Đủ thông tin?}
    end
    subgraph QuanLy["Quản lý"]
        B -->|Có| C[Phê duyệt cấp 1]
        B -->|Không| A
        C --> D{Giá trị > 50tr?}
    end
    subgraph GiamDoc["Giám đốc"]
        D -->|Có| E[Phê duyệt cấp 2]
        D -->|Không| F[Tạo PO]
        E --> F
    end
    F --> G[(ERP: ghi nhận PO)]
```

3. **Phân tích quy trình AS-IS**:
   - **Điểm nghẽn (bottleneck)**: bước chờ lâu, phê duyệt thủ công nhiều cấp.
   - **Lãng phí**: thao tác trùng lặp, nhập liệu thủ công, chuyển đổi tài liệu.
   - **Rủi ro kiểm soát**: thiếu audit trail, không có ngưỡng kiểm soát rõ.

4. **Đề xuất TO-BE** (tương lai): vẽ sơ đồ mới, đánh dấu rõ chỗ **tự động hóa** (auto-approval theo rule, tích hợp hệ thống, loại bỏ bước thừa).

5. **Bảng so sánh** As-Is vs To-Be: số bước, thời gian chu trình ước tính, điểm kiểm soát, mức tự động hóa.

6. Ghi vào `docs/processes/<slug>.md`.

## Lưu ý

- Mỗi quyết định (diamond) phải có điều kiện rõ ràng và đầy đủ các nhánh.
- Đánh dấu rõ điểm tích hợp hệ thống bằng node hình trụ `[(Hệ thống)]`.
- Nếu cần phân tích sâu để tối ưu, có thể uỷ thác cho agent `process-analyst`.
