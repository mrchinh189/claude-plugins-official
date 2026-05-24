# Phân tích Stakeholder: Số hóa phê duyệt mua hàng

| Trường | Giá trị |
|---|---|
| Dự án | Số hóa quy trình phê duyệt mua hàng ERP |
| Tác giả (BA) | [BA] |
| Ngày | 2026-05-24 |
| Trạng thái | Draft |

## 1. Danh sách stakeholder

| Stakeholder | Vai trò | Mối quan tâm chính |
|---|---|---|
| Giám đốc Tài chính (CFO) | Sponsor | Kiểm soát chi phí, tuân thủ, hạn mức |
| Trưởng phòng Mua hàng | Product Owner nghiệp vụ | Tốc độ xử lý, giảm thao tác thủ công |
| Nhân viên mua hàng | Người dùng cuối | Tạo đề nghị nhanh, ít sai sót |
| Quản lý các phòng ban | Người duyệt cấp 1 | Duyệt đúng ngân sách phòng |
| Kế toán | Bên liên quan | Đối soát PO, hóa đơn |
| Bộ phận Tuân thủ/Kiểm toán | Bên kiểm soát | Audit trail, phân tách nhiệm vụ (SoD) |
| Đội IT/ERP | Triển khai & vận hành | Tích hợp, bảo mật, khả dụng |

## 2. Lưới Power/Interest

```mermaid
quadrantChart
    title Power / Interest Grid
    x-axis "Mức quan tâm thấp" --> "Mức quan tâm cao"
    y-axis "Quyền lực thấp" --> "Quyền lực cao"
    quadrant-1 "Quản lý chặt"
    quadrant-2 "Giữ hài lòng"
    quadrant-3 "Theo dõi"
    quadrant-4 "Cập nhật thường xuyên"
    "CFO (Sponsor)": [0.55, 0.92]
    "Trưởng phòng Mua hàng": [0.9, 0.7]
    "Bộ phận Tuân thủ": [0.45, 0.82]
    "Đội IT/ERP": [0.6, 0.65]
    "Nhân viên mua hàng": [0.85, 0.25]
    "Kế toán": [0.5, 0.4]
```

## 3. Ma trận RACI

> R=Thực thi, A=Chịu trách nhiệm cuối (đúng một A/hàng), C=Tham vấn, I=Được thông báo.

| Hoạt động / Quyết định | CFO | TP Mua hàng | BA | IT/ERP | Tuân thủ | Kế toán |
|---|---|---|---|---|---|---|
| Duyệt phạm vi (scope) | A | R | C | C | C | I |
| Phê duyệt yêu cầu (BRD) | A | R | R | C | C | I |
| Định nghĩa quy tắc hạn mức | A | C | R | I | C | C |
| Quyết định kiến trúc tích hợp | I | I | C | A/R | I | I |
| Nghiệm thu UAT | A | R | C | C | C | R |
| Vận hành & audit định kỳ | I | C | I | R | A | C |

## 4. Chiến lược giao tiếp

| Nhóm | Kênh | Tần suất | Định dạng |
|---|---|---|---|
| CFO, Tuân thủ (quyền lực cao) | Họp điều hành | Theo cột mốc | Báo cáo điều hành 1 trang |
| TP Mua hàng, IT (quản lý chặt) | Họp dự án | Hàng tuần | Demo + danh sách quyết định |
| Nhân viên, Kế toán | Email/đào tạo | Trước go-live | Hướng dẫn sử dụng + UAT |
