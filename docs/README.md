# Bộ tài liệu: Hiểu cốt lõi repo & Ứng dụng cho BA doanh nghiệp

Tài liệu này giúp bạn — với vai trò **Agentic AI BA + IT BA cho ứng dụng doanh nghiệp** — nắm trọn thông điệp cốt lõi mà tác giả repo này (Anthropic) muốn truyền tải, rồi hiện thực hóa nó vào công việc thực tế.

## Repo này thực chất là gì?

> Đây **không phải một ứng dụng**. Đây là một **MARKETPLACE (chợ) plugin chính thức được kiểm duyệt** cho Claude Code — một danh mục curated các phần mở rộng giúp Claude Code làm được nhiều việc hơn.

Thông điệp cốt lõi của tác giả gói trong 3 ý:

```
┌────────────────────────────────────────────────────────────────────┐
│ 1. CÁCH MỞ RỘNG AI AGENT                                            │
│    Claude Code được mở rộng bằng 5 "nguyên thủy" (primitives):      │
│    Commands · Skills · Agents · Hooks · MCP                         │
├────────────────────────────────────────────────────────────────────┤
│ 2. CÁCH ĐÓNG GÓI & PHÂN PHỐI                                        │
│    Gom các nguyên thủy thành "plugin" (có manifest), rồi liệt kê    │
│    trong một "marketplace" để cài bằng 1 lệnh.                      │
├────────────────────────────────────────────────────────────────────┤
│ 3. CÁCH QUẢN TRỊ NIỀM TIN                                           │
│    Một chợ curated phải có CỔNG CHẤT LƯỢNG & BẢO MẬT: validate CI,  │
│    security policy, SHA-pinning, phạm vi hook tối thiểu.            │
└────────────────────────────────────────────────────────────────────┘
```

## Nội dung bộ tài liệu

| Tài liệu | Nội dung | Dành cho |
|---|---|---|
| [01 — Kiến trúc Plugin Claude Code](./01-kien-truc-plugin-claude-code.md) | Giải phẫu plugin, 5 nguyên thủy, cây quyết định chọn loại, progressive disclosure, quản trị marketplace | Hiểu **cốt lõi** repo |
| [02 — Ứng dụng cho BA doanh nghiệp](./02-ung-dung-ba-doanh-nghiep.md) | Ánh xạ từng khái niệm sang công việc BA, giới thiệu & hướng dẫn dùng plugin `enterprise-ba-toolkit` đã được dựng sẵn | **Hiện thực hóa** vào dự án |

## Hiện thực hóa: plugin `enterprise-ba-toolkit`

Kèm theo bộ tài liệu, repo đã có một plugin **chạy được** tại
[`plugins/enterprise-ba-toolkit/`](../plugins/enterprise-ba-toolkit/) — minh họa cả 5 nguyên thủy áp dụng vào nghiệp vụ BA thật:

```
enterprise-ba-toolkit/
├── commands/   → /brd /user-story /traceability /process-map /stakeholder-map
├── skills/     → requirements-elicitation · acceptance-criteria · gap-analysis
├── agents/     → requirements-analyst · process-analyst · data-dictionary-builder
├── hooks/      → governance reminder (gated theo path artifact BA)
└── .mcp.json.example → template kết nối công cụ quản lý yêu cầu
```

Bắt đầu nhanh: đọc [tài liệu 01](./01-kien-truc-plugin-claude-code.md) để hiểu nền tảng, rồi sang [tài liệu 02](./02-ung-dung-ba-doanh-nghiep.md) để áp dụng.
