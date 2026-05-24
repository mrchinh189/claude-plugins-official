# BRD: Số hóa quy trình phê duyệt mua hàng ERP

| Trường | Giá trị |
|---|---|
| Mã tài liệu | BRD-phe-duyet-mua-hang-v0.1 |
| Tác giả (BA) | [BA] |
| Ngày | 2026-05-24 |
| Trạng thái | Draft |
| Người duyệt | CFO (A), Trưởng phòng Mua hàng (R) |

## 1. Tóm tắt điều hành
Quy trình phê duyệt mua hàng hiện chậm (~5 ngày), thủ công qua email, thiếu kiểm soát hạn mức và audit trail. Dự án số hóa quy trình trên ERP nhằm rút ngắn chu trình ≥ 50%, tự động hóa định tuyến theo hạn mức, và đảm bảo truy vết/tuân thủ.

## 2. Bối cảnh & Vấn đề nghiệp vụ
- Đề nghị mua hàng gửi qua email, dễ thất lạc, không rõ trạng thái.
- Không có ngưỡng auto-approve → quản lý duyệt cả khoản nhỏ, gây nghẽn.
- Thiếu phân tách nhiệm vụ (SoD) và audit trail → rủi ro kiểm toán.
- Nhập liệu lại sang ERP → sai sót, tốn công kế toán.

## 3. Mục tiêu & Tiêu chí thành công (đo lường được)
| Mã | Mục tiêu | Chỉ số |
|---|---|---|
| G1 | Rút ngắn chu trình phê duyệt | Thời gian trung bình ≤ 2 ngày (giảm ≥ 50%) |
| G2 | Giảm phê duyệt thủ công khoản nhỏ | ≥ 60% PR dưới ngưỡng được auto-approve |
| G3 | Đảm bảo truy vết | 100% phê duyệt có audit trail |
| G4 | Loại bỏ nhập liệu trùng | 0 thao tác nhập tay PO sang ERP |

## 4. Phạm vi
**In-scope:** tạo đề nghị mua hàng (PR), định tuyến phê duyệt theo hạn mức, auto-approve, sinh PO & đẩy ERP, thông báo, audit trail.
**Out-of-scope:** quản lý nhà cung cấp, đấu thầu, thanh toán, quản lý hợp đồng (giai đoạn sau).

## 5. Các bên liên quan
Xem [phân tích stakeholder](../stakeholders/phe-duyet-mua-hang.md). Quyết định cuối: CFO (A).

## 6. Quy trình As-Is & To-Be
Xem [sơ đồ quy trình](../processes/phe-duyet-mua-hang.md).

## 7. Business Requirements (BR)
| Mã | Yêu cầu nghiệp vụ | Liên kết mục tiêu |
|---|---|---|
| BR-001 | Rút ngắn thời gian chu trình phê duyệt mua hàng | G1 |
| BR-002 | Kiểm soát hạn mức phê duyệt và phân tách nhiệm vụ (SoD) | G2 |
| BR-003 | Truy vết & audit đầy đủ mọi quyết định phê duyệt | G3 |
| BR-004 | Tích hợp ERP, loại bỏ nhập liệu trùng | G4 |

## 8. Functional Requirements (FR) — ánh xạ về BR
| Mã | Yêu cầu chức năng | Truy vết |
|---|---|---|
| FR-001 | Tạo đề nghị mua hàng (PR) với trường bắt buộc (hạng mục, số tiền, phòng ban, lý do) | BR-001 |
| FR-002 | Định tuyến phê duyệt nhiều cấp theo hạn mức cấu hình | BR-002 |
| FR-003 | Tự động phê duyệt (auto-approve) khi giá trị dưới ngưỡng cấu hình | BR-001, BR-002 |
| FR-004 | Cho phép từ chối/thu hồi kèm lý do bắt buộc | BR-002, BR-003 |
| FR-005 | Sinh PO tự động sau khi duyệt và đẩy sang ERP | BR-004 |
| FR-006 | Ghi audit trail: ai, hành động, thời gian, giá trị trước/sau | BR-003 |
| FR-007 | Thông báo cho người duyệt và người đề nghị theo trạng thái | BR-001 |

## 9. Non-Functional Requirements (NFR)
| Mã | Yêu cầu phi chức năng | Truy vết |
|---|---|---|
| NFR-001 | Hành động phê duyệt phản hồi p95 < 2 giây | BR-001 |
| NFR-002 | Phân quyền theo vai trò (RBAC) và thực thi SoD (người tạo ≠ người duyệt) | BR-002 |
| NFR-003 | Lưu audit trail tối thiểu 7 năm (tuân thủ) | BR-003 |
| NFR-004 | Khả dụng dịch vụ ≥ 99.5% | BR-004 |
| NFR-005 | Dữ liệu nhạy cảm/PII (nhà cung cấp, nhân viên) mã hóa & kiểm soát truy cập | BR-003 |

## 10. Giả định & Ràng buộc
- **Giả định:** ERP hiện có API tạo PO; tổ chức đã có danh mục phòng ban/ngân sách.
- **Ràng buộc:** tuân thủ chính sách tài chính nội bộ; lưu trữ theo quy định kế toán.
- `[CẦN LÀM RÕ]` Ngưỡng auto-approve cụ thể theo từng nhóm hạng mục?

## 11. Rủi ro & Phụ thuộc
| Rủi ro/Phụ thuộc | Mức | Giảm thiểu |
|---|---|---|
| API ERP không ổn định | Cao | Hàng đợi + retry, xử lý lỗi duyên dáng (FR-005) |
| Người dùng kháng cự thay đổi | TB | Đào tạo, demo sớm, giữ giao diện đơn giản |
| Quy tắc hạn mức phức tạp | TB | Cấu hình hóa (ApprovalRule), không hard-code |

## 12. Phụ lục
- PR = Purchase Request (đề nghị mua hàng); PO = Purchase Order (đơn đặt hàng).
- SoD = Separation of Duties (phân tách nhiệm vụ).
- Liên quan: [User stories](./user-stories/US-phe-duyet-mua-hang.md) · [Data dictionary](./data-dictionary.md) · [RTM](./RTM.md).
