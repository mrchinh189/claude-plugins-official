# Data Dictionary & ERD: Phê duyệt mua hàng

Trích xuất từ [BRD](./BRD-phe-duyet-mua-hang.md) và [user stories](./user-stories/US-phe-duyet-mua-hang.md).

## 1. Sơ đồ quan hệ (ERD)

```mermaid
erDiagram
    USER ||--o{ PURCHASE_REQUEST : "tạo"
    PURCHASE_REQUEST ||--o{ APPROVAL : "có"
    USER ||--o{ APPROVAL : "thực hiện"
    APPROVAL_RULE ||--o{ APPROVAL : "định tuyến"
    PURCHASE_REQUEST ||--o| PURCHASE_ORDER : "sinh ra"
    SUPPLIER ||--o{ PURCHASE_ORDER : "cung cấp"
    PURCHASE_REQUEST ||--o{ AUDIT_LOG : "ghi nhận"
```

## 2. Từ điển dữ liệu

### Thực thể: PurchaseRequest (Đề nghị mua hàng)
| Thuộc tính | Kiểu | Bắt buộc | Ràng buộc | Ghi chú |
|---|---|---|---|---|
| pr_id | string | Có | duy nhất | business key (FR-001) |
| item_category | string | Có | thuộc danh mục | hạng mục |
| amount | decimal | Có | > 0 | đơn vị VND |
| department_id | ref(Department) | Có | | phòng ban |
| reason | text | Có | | lý do mua |
| status | enum | Có | {Draft, Pending, Approved, Rejected} | vòng đời |
| created_by | ref(User) | Có | | SoD: ≠ người duyệt (NFR-002) |
| created_at | datetime | Có | | audit |

### Thực thể: Approval (Phê duyệt)
| Thuộc tính | Kiểu | Bắt buộc | Ràng buộc | Ghi chú |
|---|---|---|---|---|
| approval_id | string | Có | duy nhất | |
| pr_id | ref(PurchaseRequest) | Có | | |
| approver_id | ref(User) | Không | | rỗng nếu auto-approve |
| level | int | Có | ≥ 1 | cấp phê duyệt |
| decision | enum | Có | {Pending, Approved, Rejected, Auto} | FR-002/003/004 |
| reason | text | Có khi Rejected | | lý do bắt buộc (FR-004) |
| decided_at | datetime | Không | | |

### Thực thể: ApprovalRule (Quy tắc phê duyệt)
| Thuộc tính | Kiểu | Bắt buộc | Ràng buộc | Ghi chú |
|---|---|---|---|---|
| rule_id | string | Có | duy nhất | |
| category | string | Không | | áp theo hạng mục |
| min_amount | decimal | Có | ≥ 0 | |
| max_amount | decimal | Có | > min_amount | |
| approver_role | string | Có | | vai trò duyệt |
| auto_approve | boolean | Có | | FR-003 |

### Thực thể: PurchaseOrder (Đơn đặt hàng)
| Thuộc tính | Kiểu | Bắt buộc | Ràng buộc | Ghi chú |
|---|---|---|---|---|
| po_id | string | Có | duy nhất | |
| pr_id | ref(PurchaseRequest) | Có | | liên kết ngược (FR-005) |
| supplier_id | ref(Supplier) | Có | | |
| amount | decimal | Có | > 0 | |
| erp_sync_status | enum | Có | {Pending, Synced, Failed} | hàng đợi/retry |

### Thực thể: AuditLog (Nhật ký audit)
| Thuộc tính | Kiểu | Bắt buộc | Ràng buộc | Ghi chú |
|---|---|---|---|---|
| log_id | string | Có | duy nhất | |
| entity | string | Có | | PR/PO/Approval |
| action | string | Có | | tạo/duyệt/từ chối... |
| actor_id | ref(User) | Có | | |
| before / after | json | Không | | giá trị trước/sau (FR-006) |
| created_at | datetime | Có | | lưu ≥ 7 năm (NFR-003) |

## 3. Quy tắc nghiệp vụ liên quan dữ liệu
- **BR-002/NFR-002:** `PurchaseRequest.created_by` ≠ `Approval.approver_id` (SoD).
- **FR-002:** định tuyến chọn `ApprovalRule` theo `amount` ∈ [min_amount, max_amount].
- **FR-005:** mỗi `PurchaseRequest` sinh tối đa **một** `PurchaseOrder`; retry không tạo bản trùng.

## 4. Cảnh báo PII / dữ liệu nhạy cảm (NFR-005)
- `Supplier` (thông tin nhà cung cấp), `User` (thông tin nhân viên) → **PII**: mã hóa khi lưu, kiểm soát truy cập theo vai trò.
- `AuditLog` chứa giá trị trước/sau có thể lộ dữ liệu nhạy cảm → giới hạn quyền đọc.
