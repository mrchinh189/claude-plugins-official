# Ví dụ mẫu (worked example): Số hóa quy trình phê duyệt mua hàng ERP

Đây là **bộ artifact BA hoàn chỉnh** sinh ra từ quy trình ở [docs/02 §5](../../../../docs/02-ung-dung-ba-doanh-nghiep.md), minh họa `enterprise-ba-toolkit` chạy end-to-end. Các artifact **truy vết chéo nhất quán**: Business Need → BR → FR/NFR → US → TC.

## Bối cảnh

> Quy trình phê duyệt mua hàng hiện tại chậm (trung bình 5 ngày), phê duyệt thủ công qua email, thiếu kiểm soát hạn mức và không có audit trail. Mục tiêu: số hóa trên ERP.

## Thứ tự đọc (theo dòng chảy BA)

| # | Artifact | Lệnh tương ứng | File |
|---|---|---|---|
| 1 | Phân tích stakeholder | `/stakeholder-map` | [stakeholders/phe-duyet-mua-hang.md](./stakeholders/phe-duyet-mua-hang.md) |
| 2 | BRD (BR/FR/NFR) | `/brd` | [requirements/BRD-phe-duyet-mua-hang.md](./requirements/BRD-phe-duyet-mua-hang.md) |
| 3 | Sơ đồ quy trình as-is/to-be | `/process-map` | [processes/phe-duyet-mua-hang.md](./processes/phe-duyet-mua-hang.md) |
| 4 | User stories + Gherkin | `/user-story` | [requirements/user-stories/US-phe-duyet-mua-hang.md](./requirements/user-stories/US-phe-duyet-mua-hang.md) |
| 5 | Data dictionary + ERD | agent `data-dictionary-builder` | [requirements/data-dictionary.md](./requirements/data-dictionary.md) |
| 6 | Ma trận truy vết (RTM) | `/traceability` | [requirements/RTM.md](./requirements/RTM.md) |

## Sơ đồ truy vết tổng thể

```mermaid
flowchart LR
    BN["Nhu cầu nghiệp vụ"] --> BR["BR-001..004"]
    BR --> FR["FR-001..007"]
    BR --> NFR["NFR-001..005"]
    FR --> US["US-001..005"]
    US --> TC["TC-001..009"]
    FR --> DD["Data Dictionary"]
```

> Dùng bộ này làm khuôn: sao chép cấu trúc thư mục, thay nội dung theo dự án của bạn. Hook governance của plugin được gated theo đúng các đường dẫn `requirements/`, `processes/`, `stakeholders/`.
