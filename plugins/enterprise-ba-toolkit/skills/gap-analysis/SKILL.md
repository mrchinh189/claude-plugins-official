---
name: gap-analysis
description: Sử dụng khi người dùng cần phân tích khoảng cách (gap analysis) giữa hiện trạng và mục tiêu, so sánh as-is vs to-be, đánh giá fit-gap cho ERP/phần mềm đóng gói, lập fit-gap matrix, hoặc lên kế hoạch chuyển đổi. Cung cấp khung phân tích gap có cấu trúc cho ứng dụng doanh nghiệp.
version: 1.0.0
---

# Phân tích Khoảng cách (Gap Analysis)

Khung phân tích khoảng cách giữa trạng thái hiện tại (as-is) và trạng thái mục tiêu (to-be), đặc biệt cho triển khai/nâng cấp ERP và hệ thống vận hành nội bộ.

## Khi nào áp dụng

- Đánh giá phần mềm đóng gói/ERP có đáp ứng yêu cầu không (fit-gap).
- Lập kế hoạch chuyển đổi quy trình.
- Quyết định build vs configure vs customize.

## Quy trình 5 bước

1. **Xác định trạng thái mục tiêu (to-be)**: quy trình/năng lực mong muốn, có tiêu chí đo lường.
2. **Đánh giá hiện trạng (as-is)**: năng lực/quy trình/hệ thống đang có.
3. **Xác định gap**: chênh lệch giữa to-be và as-is, theo từng yêu cầu.
4. **Phân loại & ưu tiên gap**: theo tác động nghiệp vụ và nỗ lực xử lý.
5. **Lập phương án xử lý**: cho mỗi gap → cách đóng (đào tạo, cấu hình, tùy biến, đổi quy trình, mua bổ sung).

## Fit-Gap Matrix (cho ERP/đóng gói)

```markdown
| Mã YC | Yêu cầu | Mức đáp ứng | Loại | Phương án | Nỗ lực | Ưu tiên |
|---|---|---|---|---|---|---|
| FR-012 | Phê duyệt 2 cấp theo hạn mức | Fit | Standard | Cấu hình workflow | Thấp | Must |
| FR-018 | Tích hợp hóa đơn điện tử VN | Gap | Customize | Phát triển connector | Cao | Must |
| FR-025 | Báo cáo gộp đa chi nhánh | Partial | Configure+ | Cấu hình + report tùy biến | TB | Should |
```

Mức đáp ứng: **Fit** (đáp ứng sẵn) / **Partial** (cần cấu hình) / **Gap** (cần tùy biến hoặc bổ sung) / **No-fit** (không khả thi, cần đổi quy trình).

## Ma trận ưu tiên gap (Impact × Effort)

```mermaid
quadrantChart
    title Ưu tiên xử lý Gap
    x-axis "Nỗ lực thấp" --> "Nỗ lực cao"
    y-axis "Tác động thấp" --> "Tác động cao"
    quadrant-1 "Dự án lớn (lập kế hoạch kỹ)"
    quadrant-2 "Làm ngay (Quick Win)"
    quadrant-3 "Cân nhắc bỏ qua"
    quadrant-4 "Làm khi rảnh"
```

## Nguyên tắc quyết định Build / Configure / Customize

- **Ưu tiên Configure** > Customize: giảm chi phí bảo trì và rủi ro khi nâng cấp.
- **Customize** chỉ khi tạo lợi thế cạnh tranh hoặc bắt buộc tuân thủ địa phương.
- **Đổi quy trình nghiệp vụ** thay vì tùy biến hệ thống nếu quy trình hiện tại không tạo giá trị đặc thù.

## Đầu ra

Fit-gap matrix đầy đủ + danh sách gap ưu tiên + khuyến nghị phương án xử lý kèm ước lượng nỗ lực.
