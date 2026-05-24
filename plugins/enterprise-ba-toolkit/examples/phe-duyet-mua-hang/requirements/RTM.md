# Requirements Traceability Matrix (RTM): Phê duyệt mua hàng

Truy vết: **Nhu cầu nghiệp vụ → BR → FR/NFR → User Story → Thành phần → Test Case**. Nguồn: [BRD](./BRD-phe-duyet-mua-hang.md), [User stories](./user-stories/US-phe-duyet-mua-hang.md).

## 1. Ma trận truy vết

| Nhu cầu | BR | FR/NFR | User Story | Thành phần/Module | Test Case | Trạng thái |
|---|---|---|---|---|---|---|
| Rút ngắn chu trình | BR-001 | FR-001 | US-001 | pr-form-service | TC-001, TC-002 | Covered |
| Rút ngắn chu trình | BR-001 | FR-007 | US-004 | notification-service | TC-008 | Covered |
| Kiểm soát hạn mức + SoD | BR-002 | FR-002 | US-002 | workflow-engine | TC-003, TC-004 | Covered |
| Kiểm soát hạn mức + SoD | BR-002 | NFR-002 | US-002 | rbac/auth | TC-004 | Covered |
| Rút ngắn + kiểm soát | BR-001, BR-002 | FR-003 | US-003 | workflow-engine | TC-005 | Covered |
| Truy vết/tuân thủ | BR-002, BR-003 | FR-004 | US-004 | approval-service | TC-006 | Covered |
| Loại bỏ nhập trùng | BR-004 | FR-005 | US-005 | erp-connector | TC-007, TC-009 | Covered |
| Truy vết/audit | BR-003 | FR-006 | US-004 | audit-service | — | **Gap: thiếu TC** |
| Hiệu năng | BR-001 | NFR-001 | — | workflow-engine | — | **Gap: thiếu US + TC** |
| Tuân thủ lưu trữ | BR-003 | NFR-003 | — | audit-service | — | **Gap: thiếu TC** |
| Khả dụng | BR-004 | NFR-004 | US-005 | infra | TC-009 | Partial |
| Bảo mật PII | BR-003 | NFR-005 | — | data-layer | — | **Gap: thiếu US + TC** |

## 2. Danh sách Test Case (tóm tắt)
| TC | Mô tả | Story |
|---|---|---|
| TC-001 | Tạo PR hợp lệ | US-001 |
| TC-002 | Chặn PR thiếu trường bắt buộc | US-001 |
| TC-003 | Định tuyến lên cấp cao khi vượt hạn mức | US-002 |
| TC-004 | SoD: người tạo không tự duyệt | US-002 |
| TC-005 | Auto-approve dưới ngưỡng | US-003 |
| TC-006 | Từ chối bắt buộc lý do | US-004 |
| TC-007 | Sinh PO sau duyệt + liên kết PR | US-005 |
| TC-008 | Thông báo trạng thái cho các bên | US-004 |
| TC-009 | ERP không phản hồi → hàng đợi, không trùng | US-005 |

## 3. Gaps cần xử lý
| # | Vấn đề | Hạng mục | Hành động đề xuất |
|---|---|---|---|
| 1 | FR-006 (audit trail) chưa có test case | FR-006 | Bổ sung TC kiểm tra ghi before/after |
| 2 | NFR-001 (hiệu năng) chưa có US + TC | NFR-001 | Thêm test hiệu năng p95 < 2s |
| 3 | NFR-003 (lưu trữ 7 năm) chưa có TC | NFR-003 | Thêm test/kiểm thử chính sách lưu trữ |
| 4 | NFR-005 (PII) chưa có US + TC | NFR-005 | Thêm story mã hóa/kiểm soát truy cập + TC |

## 4. Độ phủ
- Yêu cầu (FR+NFR) có ≥ 1 test case: **8/12 ≈ 67%**.
- Khuyến nghị: đóng 4 gap NFR/audit trước go-live (đều là yêu cầu tuân thủ/chất lượng).

> Ghi chú: các "Gap" ở đây được **cố ý** để minh họa khả năng phát hiện thiếu sót của `/enterprise-ba-toolkit:traceability` — một RTM tốt phải làm lộ ra phần chưa được kiểm thử.
