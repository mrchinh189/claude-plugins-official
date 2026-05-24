# Sơ đồ quy trình: Phê duyệt mua hàng

## 1. AS-IS (hiện trạng)

```mermaid
flowchart TD
    subgraph NV["Nhân viên mua hàng"]
        A[Soạn đề nghị trên Excel] --> B[Gửi email cho quản lý]
    end
    subgraph QL["Quản lý phòng"]
        B --> C{Xem email khi rảnh}
        C --> D{Đồng ý?}
        D -->|Không| A
        D -->|Có| E[Forward email cho cấp trên]
    end
    subgraph GD["Cấp trên / Giám đốc"]
        E --> F{Duyệt thủ công}
        F -->|Có| G[Email xác nhận]
    end
    subgraph KT["Kế toán"]
        G --> H[Nhập tay PO vào ERP]
        H --> I[(ERP)]
    end
```

## 2. Phân tích vấn đề AS-IS

| Vấn đề | Loại | Tác động | Bước |
|---|---|---|---|
| Duyệt qua email, không rõ trạng thái | Điểm nghẽn | Chu trình ~5 ngày | C, F |
| Khoản nhỏ cũng phải duyệt nhiều cấp | Lãng phí | Quản lý quá tải | D, F |
| Nhập tay PO vào ERP | Lãng phí + lỗi | Sai sót, tốn công | H |
| Không có audit trail | Rủi ro kiểm soát | Khó kiểm toán | toàn bộ |
| Người tạo có thể tự duyệt | Rủi ro SoD | Gian lận tiềm ẩn | C–F |

## 3. TO-BE (mục tiêu)

```mermaid
flowchart TD
    subgraph NV["Nhân viên mua hàng"]
        A[Tạo PR trên hệ thống<br/>trường bắt buộc đầy đủ] --> B{Hệ thống kiểm tra<br/>giá trị vs ngưỡng}
    end
    subgraph SYS["Hệ thống (workflow engine)"]
        B -->|Dưới ngưỡng| C[Auto-approve - FR-003]
        B -->|Trên ngưỡng| D[Định tuyến theo hạn mức - FR-002]
    end
    subgraph QL["Người duyệt theo cấp"]
        D --> E{Duyệt / Từ chối<br/>kèm lý do - FR-004}
        E -->|Từ chối| A
        E -->|Duyệt| F
    end
    C --> F[Sinh PO tự động - FR-005]
    F --> G[(Đẩy sang ERP qua API)]
    F --> H[Ghi audit trail - FR-006]
    F --> I[Thông báo các bên - FR-007]
```

## 4. So sánh As-Is vs To-Be

| Tiêu chí | As-Is | To-Be |
|---|---|---|
| Số bước thủ công | 6+ | 1–2 |
| Thời gian chu trình | ~5 ngày | ≤ 2 ngày (≤ tức thời nếu auto-approve) |
| Mức tự động hóa | Thấp | Cao (auto-approve, sinh PO, đẩy ERP) |
| Điểm kiểm soát | Không rõ | Hạn mức + SoD + audit trail |
| Nhập liệu ERP | Thủ công | Tự động qua API |

## 5. Khuyến nghị triển khai (ưu tiên)
1. **Quick win:** số hóa form PR + thông báo trạng thái (FR-001, FR-007).
2. Workflow định tuyến + auto-approve (FR-002, FR-003) — cần chốt ngưỡng `[CẦN LÀM RÕ]`.
3. Tích hợp ERP sinh PO (FR-005) — phụ thuộc API ERP.
4. Audit & RBAC/SoD (FR-006, NFR-002) — bắt buộc trước go-live.
