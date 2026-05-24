# 02 — Ứng dụng cho BA doanh nghiệp (hiện thực hóa)

Tài liệu này biến tri thức ở [tài liệu 01](./01-kien-truc-plugin-claude-code.md) thành công cụ làm việc thật cho vai trò **Agentic AI BA + IT BA**, thông qua plugin [`enterprise-ba-toolkit`](../plugins/enterprise-ba-toolkit/) đã được dựng sẵn trong repo.

---

## 1. Dịch chuyển tư duy: từ "viết tài liệu" sang "vận hành một hệ agent BA"

| | IT BA truyền thống | **Agentic AI BA (với repo này)** |
|---|---|---|
| Soạn BRD/SRS | Gõ tay từ template | `/brd` sinh khung + điền, đánh dấu `[CẦN LÀM RÕ]` |
| Phân tích tài liệu nguồn | Đọc thủ công | Ủy thác agent `requirements-analyst` (context riêng) |
| Đảm bảo chất lượng | Tự nhớ checklist | Hook governance tự nhắc đúng lúc |
| Tri thức phương pháp | Trong đầu / wiki | Skills tự xuất hiện đúng ngữ cảnh |
| Kết nối Jira/Confluence | Copy-paste | MCP (tool ngoài) |

Bạn không còn chỉ *viết*; bạn *điều phối* một đội agent + chính sách tự động. Đó là nghĩa của "Agentic".

---

## 2. Bảng ánh xạ cốt lõi: khái niệm repo → công việc BA

```mermaid
flowchart LR
    subgraph REPO["Nguyên thủy Claude Code"]
        C[Commands]
        S[Skills]
        A[Agents]
        H[Hooks]
        M[MCP]
    end
    subgraph BA["Công việc BA doanh nghiệp"]
        C --> D1["Deliverable theo yêu cầu<br/>BRD · User Story · RTM · Process Map · Stakeholder"]
        S --> D2["Phương pháp luận BA<br/>elicitation · acceptance criteria · gap analysis"]
        A --> D3["Phân tích chuyên sâu, độc lập<br/>yêu cầu · quy trình · dữ liệu"]
        H --> D4["Governance/Compliance<br/>truy vết · PII · tiêu chí kiểm thử"]
        M --> D5["Tích hợp công cụ<br/>Jira · Confluence · Linear · DB"]
    end
```

| Nguyên thủy | Thành phần trong `enterprise-ba-toolkit` | Giá trị BA |
|---|---|---|
| **Command** | `/brd`, `/user-story`, `/traceability`, `/process-map`, `/stakeholder-map` | Chuẩn hóa & tăng tốc các artifact lặp lại |
| **Skill** | `requirements-elicitation`, `acceptance-criteria`, `gap-analysis` | Bơm đúng phương pháp luận vào đúng thời điểm |
| **Agent** | `requirements-analyst`, `process-analyst`, `data-dictionary-builder` | Phân tích nặng mà không nhiễu context chính |
| **Hook** | `ba_governance_hook.py` (gated) | Cưỡng chế mềm các chuẩn quản trị |
| **MCP** | `.mcp.json.example` | Khung kết nối hệ thống quản lý yêu cầu thật |

---

## 3. Kiến trúc plugin `enterprise-ba-toolkit`

```mermaid
flowchart TD
    USER([BA]) -->|gõ lệnh| CMD
    subgraph PLUGIN["enterprise-ba-toolkit"]
        CMD["commands/<br/>brd · user-story · traceability<br/>process-map · stakeholder-map"]
        SK["skills/<br/>requirements-elicitation<br/>acceptance-criteria · gap-analysis"]
        AG["agents/<br/>requirements-analyst<br/>process-analyst<br/>data-dictionary-builder"]
        HK["hooks/<br/>ba_governance_hook (PreToolUse, gated)"]
        MC[".mcp.json.example<br/>(template tool ngoài)"]
    end
    CMD -.->|ủy thác việc nặng| AG
    SK -.->|tự bổ trợ| CMD
    CMD -->|ghi file| OUT[(docs/requirements<br/>docs/processes<br/>docs/stakeholders)]
    HK -. nhắc governance .-> OUT
    MC -. tùy chọn .-> EXT[(Jira/Linear/...)]
```

---

## 4. Cài đặt

```bash
# Cài từ chợ này (đã đăng ký trong marketplace.json):
/plugin install enterprise-ba-toolkit@claude-plugins-official

# Hoặc dùng trực tiếp khi phát triển:
claude --plugin-dir ./plugins/enterprise-ba-toolkit
```

Kiểm tra: gõ `/` sẽ thấy nhóm lệnh `enterprise-ba-toolkit:*`; gõ `/agents` sẽ thấy 3 agent.

---

## 5. Kịch bản thực chiến (worked example): *Số hóa quy trình phê duyệt mua hàng trên ERP*

Giả sử bạn được giao: "Phê duyệt mua hàng đang chậm và thiếu kiểm soát — hãy số hóa."

```mermaid
flowchart TD
    S1["B1 · /stakeholder-map<br/>Phê duyệt mua hàng ERP"] --> S2
    S2["B2 · Khai thác yêu cầu<br/>(skill requirements-elicitation tự trợ giúp)"] --> S3
    S3["B3 · Agent requirements-analyst<br/>đọc biên bản họp → trích yêu cầu"] --> S4
    S4["B4 · /brd<br/>chốt Business/Functional/NFR"] --> S5
    S5["B5 · /process-map<br/>vẽ as-is/to-be, tìm nghẽn"] --> S6
    S6["B6 · /user-story<br/>FR → story + Gherkin"] --> S7
    S7["B7 · Agent data-dictionary-builder<br/>thực thể PO, Approval, User..."] --> S8
    S8["B8 · /traceability<br/>RTM + đóng gap"]
```

**Diễn giải từng bước:**

- **B1 — Stakeholder:** `/enterprise-ba-toolkit:stakeholder-map Phê duyệt mua hàng` → lưới Power/Interest + RACI. Bạn biết *Giám đốc tài chính* là "A", *phòng mua* là "R".
- **B2 — Elicitation:** khi bạn hỏi "cần làm rõ gì trước khi viết yêu cầu?", skill `requirements-elicitation` tự nạp bộ câu hỏi nền tảng (actor, dữ liệu, tích hợp, NFR, ràng buộc).
- **B3 — Trích xuất:** "Dùng agent requirements-analyst đọc `docs/meetings/2026-05-bien-ban.md` và trích yêu cầu." Agent chạy ở context riêng, trả về BR/FR/NFR + bảng mâu thuẫn/mơ hồ.
- **B4 — BRD:** `/enterprise-ba-toolkit:brd Phê duyệt mua hàng ERP` → khung BRD chuẩn, ghi `docs/requirements/BRD-phe-duyet-mua-hang.md`. → **Hook governance tự kích hoạt** (vì path khớp `docs/requirements/`), nhắc gắn mã truy vết, PII, tiêu chí kiểm thử được.
- **B5 — Process:** `/enterprise-ba-toolkit:process-map Quy trình phê duyệt mua hàng` → sơ đồ Mermaid as-is (3 cấp duyệt thủ công) + to-be (auto-approve dưới 10tr, tích hợp ERP).
- **B6 — User story:** `/enterprise-ba-toolkit:user-story FR-012` → story INVEST + Gherkin (gồm biên: vượt hạn mức, sai quyền, lỗi tích hợp).
- **B7 — Dữ liệu:** agent `data-dictionary-builder` → bảng thực thể `PurchaseOrder`, `Approval`, ERD, cảnh báo PII.
- **B8 — Truy vết:** `/enterprise-ba-toolkit:traceability` → RTM nối Business Need → BR → FR → US → TC, liệt kê gap (yêu cầu chưa có test).

Kết quả: một bộ artifact **nhất quán, truy vết được, kiểm thử được**, sinh trong vài giờ thay vì vài ngày.

---

## 6. Hook governance = tư duy quản trị của marketplace, áp vào BA

Nhớ ở [tài liệu 01 §7](./01-kien-truc-plugin-claude-code.md#7-quản-trị-niềm-tin-cổng-chất-lượng--bảo-mật-của-marketplace): marketplace yêu cầu hook phải **gated** (phạm vi hẹp). Plugin này áp dụng đúng nguyên tắc đó:

```
ba_governance_hook.py:
  • CHỈ kích hoạt khi file khớp đường dẫn artifact BA (docs/requirements, BRD-, US-...)
  • KHÔNG gọi mạng, KHÔNG đọc dữ liệu ngoài input
  • KHÔNG chặn (non-blocking) — chỉ chèn nhắc nhở
  • Tắt được: ENABLE_BA_GOVERNANCE=0
```

Đây là minh họa sống cho BA: **một control tốt là control có phạm vi tối thiểu, minh bạch, và có đường thoát** — đúng nguyên tắc bạn nên đặc tả cho mọi tính năng kiểm soát trong ứng dụng doanh nghiệp.

---

## 7. Mở rộng tiếp (roadmap gợi ý)

| Muốn gì | Làm gì | Tài liệu tham chiếu |
|---|---|---|
| Kết nối Jira/Linear để đẩy story | Đổi `.mcp.json.example` → `.mcp.json`, điền server | xem `external_plugins/linear`, `external_plugins/asana` |
| Thêm lệnh sinh test case từ AC | Tạo `commands/test-case.md` | [01 §3.1](./01-kien-truc-plugin-claude-code.md) |
| Chuẩn hóa thuật ngữ domain | Thêm skill `domain-glossary` | [01 §6 Progressive Disclosure](./01-kien-truc-plugin-claude-code.md) |
| Agent phân tích tác động thay đổi | Tạo `agents/impact-analyst.md` | [01 §3.3](./01-kien-truc-plugin-claude-code.md) |
| Chặn cứng nếu thiếu mã truy vết | Sửa hook → exit code 2 | [01 §3.4 bảng exit code](./01-kien-truc-plugin-claude-code.md) |

Để dựng plugin/component mới đúng chuẩn, dùng chính bộ công cụ của Anthropic trong repo: `/plugin-dev:create-plugin`.

---

## 8. Checklist áp dụng

- [ ] Đã đọc [tài liệu 01](./01-kien-truc-plugin-claude-code.md), hiểu 5 nguyên thủy + cây quyết định.
- [ ] Đã cài `enterprise-ba-toolkit` và thấy lệnh `/enterprise-ba-toolkit:*`.
- [ ] Chạy thử kịch bản §5 trên một nghiệp vụ thật của bạn.
- [ ] Tạo cây thư mục `docs/requirements`, `docs/processes`, `docs/stakeholders` để hook governance phát huy.
- [ ] Quyết định có kết nối MCP (Jira/Linear) hay không.
- [ ] Khi cần năng lực mới → mở rộng plugin theo §7 thay vì làm thủ công.

---

> **Kết:** Repo không chỉ là "danh sách plugin". Nó là *bản thiết kế cách mở rộng và quản trị một AI agent*. Với vai trò Agentic AI BA + IT BA, bạn vừa là **người dùng** (xài plugin để làm artifact), vừa là **kiến trúc sư** (đóng gói tri thức/quy trình BA của tổ chức thành plugin tái sử dụng). `enterprise-ba-toolkit` là điểm khởi đầu chạy được để bạn làm cả hai.
