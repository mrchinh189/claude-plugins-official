# Enterprise BA Toolkit

Bộ công cụ Claude Code cho **Business Analyst doanh nghiệp** — phục vụ cả vai trò **IT BA** (đặc tả, truy vết, mô hình hóa) lẫn **Agentic AI BA** (ủy thác phân tích cho agent tự hành). Trọng tâm: ứng dụng doanh nghiệp tổng quát và ERP/vận hành nội bộ.

Plugin này cũng là **ví dụ tham chiếu** minh họa cả 5 nguyên thủy mở rộng của Claude Code (Commands, Skills, Agents, Hooks, MCP) áp dụng vào một lĩnh vực thực tế. Xem giải thích cốt lõi tại `docs/` của repo.

## Cài đặt

```bash
# Cách 1: cài từ marketplace này
/plugin install enterprise-ba-toolkit@claude-plugins-official

# Cách 2: dùng trực tiếp khi phát triển
claude --plugin-dir /đường-dẫn/tới/plugins/enterprise-ba-toolkit
```

## Thành phần

### Commands (gõ `/` để dùng)
| Lệnh | Tác dụng |
|---|---|
| `/enterprise-ba-toolkit:brd` | Soạn Tài liệu Yêu cầu Nghiệp vụ (BRD) có cấu trúc, truy vết được |
| `/enterprise-ba-toolkit:user-story` | Sinh user story theo INVEST + acceptance criteria Gherkin |
| `/enterprise-ba-toolkit:traceability` | Dựng Requirements Traceability Matrix (RTM) + phát hiện gap |
| `/enterprise-ba-toolkit:process-map` | Vẽ process map as-is/to-be (Mermaid) + phân tích nghẽn |
| `/enterprise-ba-toolkit:stakeholder-map` | Phân tích stakeholder: RACI + Power/Interest |

### Skills (tự kích hoạt theo ngữ cảnh)
| Skill | Kích hoạt khi |
|---|---|
| `requirements-elicitation` | Khai thác/làm rõ yêu cầu, chuẩn bị phỏng vấn, MoSCoW |
| `acceptance-criteria` | Viết/rà soát điều kiện nghiệm thu, Gherkin, Definition of Done |
| `gap-analysis` | So sánh as-is/to-be, fit-gap ERP, build vs configure vs customize |

### Agents (ủy thác cho subagent tự hành qua công cụ Task)
| Agent | Vai trò |
|---|---|
| `requirements-analyst` | Trích xuất yêu cầu có cấu trúc từ tài liệu thô, phát hiện mâu thuẫn/mơ hồ/gap |
| `process-analyst` | Phân tích & tối ưu quy trình, đề xuất to-be |
| `data-dictionary-builder` | Dựng data dictionary + ERD từ yêu cầu |

### Hook (governance tự động)
- `PreToolUse` (gated theo đường dẫn artifact BA): khi ghi BRD/SRS/user story/RTM..., nhắc áp dụng truy vết, xử lý PII/tuân thủ, và tiêu chí kiểm thử được.
- Non-blocking, không gọi mạng. Tắt bằng `ENABLE_BA_GOVERNANCE=0`.

### MCP (tùy chọn)
- `.mcp.json.example` là template để kết nối công cụ quản lý yêu cầu/ticketing thực tế. Đổi tên thành `.mcp.json` và điền thông tin. Tham khảo `external_plugins/linear`, `external_plugins/asana`, `external_plugins/github`.

## Quy trình BA gợi ý (end-to-end)

```
1. /enterprise-ba-toolkit:stakeholder-map   → biết ai quyết định
2. (skill requirements-elicitation tự trợ giúp khi khai thác)
3. Ủy thác agent requirements-analyst trên tài liệu nguồn
4. /enterprise-ba-toolkit:brd                → chốt BRD
5. /enterprise-ba-toolkit:process-map        → as-is/to-be
6. /enterprise-ba-toolkit:user-story         → story + acceptance criteria
7. agent data-dictionary-builder             → mô hình dữ liệu
8. /enterprise-ba-toolkit:traceability       → RTM + đóng gap
```

## Ví dụ mẫu hoàn chỉnh (worked example)

Thư mục [`examples/phe-duyet-mua-hang/`](./examples/phe-duyet-mua-hang/) chứa một bộ artifact BA **hoàn chỉnh, truy vết chéo nhất quán** cho kịch bản số hóa quy trình phê duyệt mua hàng ERP — sinh ra đúng theo dòng chảy của plugin (stakeholder → BRD → process → user story → data dictionary → RTM). Dùng làm khuôn để sao chép và tùy biến cho dự án của bạn.

## Quy ước thư mục artifact

Plugin mặc định ghi vào (có thể đổi khi dùng):
```
docs/
├── requirements/        # BRD, SRS, FR/NFR, RTM, user-stories/
├── processes/           # process map as-is/to-be
└── stakeholders/        # phân tích stakeholder
```
Hook governance được gated theo đúng các đường dẫn này.

## License

MIT
