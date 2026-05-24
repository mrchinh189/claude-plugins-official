# 01 — Kiến trúc Plugin Claude Code (cốt lõi của repo)

Tài liệu này giải mã thông điệp cốt lõi: **Claude Code được mở rộng như thế nào, đóng gói ra sao, và được quản trị niềm tin bằng cách nào.**

---

## 1. Mô hình tư duy 3 tầng

```mermaid
flowchart TD
    subgraph M["MARKETPLACE (repo này)"]
        direction TB
        MAN[".claude-plugin/marketplace.json<br/>danh mục curated ~200 plugin"]
    end
    subgraph P["PLUGIN (đơn vị đóng gói)"]
        direction TB
        PJ[".claude-plugin/plugin.json<br/>manifest: tên, mô tả, tác giả"]
    end
    subgraph PR["5 NGUYÊN THỦY MỞ RỘNG"]
        direction LR
        C["Commands<br/>người dùng gọi"]
        S["Skills<br/>model tự gọi"]
        A["Agents<br/>Claude ủy thác"]
        H["Hooks<br/>sự kiện vòng đời"]
        MC["MCP<br/>công cụ ngoài"]
    end
    M -->|liệt kê & cài đặt| P
    P -->|chứa| PR
```

- **Marketplace** = một file `marketplace.json` liệt kê nhiều plugin + cách lấy từng plugin (local hoặc git).
- **Plugin** = thư mục có `plugin.json` (manifest) + các nguyên thủy.
- **Nguyên thủy** = 5 cách thực sự thay đổi hành vi của Claude Code.

Cài đặt chỉ bằng một lệnh:
```
/plugin install <tên-plugin>@claude-plugins-official
```

---

## 2. Giải phẫu một plugin (anatomy)

Tác giả cố tình đặt một plugin tham chiếu tên `example-plugin` để dạy cấu trúc chuẩn:

```
plugin-name/
├── .claude-plugin/
│   └── plugin.json      # (BẮT BUỘC) metadata: name, description, author, version
├── .mcp.json            # (tùy chọn) cấu hình MCP server
├── commands/            # (tùy chọn) slash command — người dùng gõ /
│   └── ten-lenh.md
├── agents/              # (tùy chọn) subagent tự hành — Claude ủy thác
│   └── ten-agent.md
├── skills/              # (tùy chọn) năng lực model tự kích hoạt
│   └── ten-skill/
│       └── SKILL.md
├── hooks/               # (tùy chọn) tự động hóa theo sự kiện vòng đời
│   ├── hooks.json
│   └── handler.py
└── README.md            # tài liệu
```

**Auto-discovery**: Claude Code tự dò các thư mục `commands/`, `agents/`, `skills/`, `hooks/` — bạn không phải khai báo từng file. Chỉ cần đặt đúng chỗ.

**`${CLAUDE_PLUGIN_ROOT}`**: biến môi trường trỏ tới gốc plugin, dùng để viết đường dẫn **di động** (portable) trong hooks/MCP — chạy được trên mọi máy. Đây là một điểm nhấn lặp đi lặp lại của tác giả.

Manifest tối thiểu (`plugin.json`):
```json
{
  "name": "ten-plugin",
  "description": "Mô tả ngắn — quyết định việc plugin có được tìm thấy/kích hoạt đúng",
  "author": { "name": "..." },
  "version": "0.1.0"
}
```

---

## 3. Năm nguyên thủy mở rộng (trái tim của repo)

### 3.1 Commands — *người dùng* chủ động gọi

- **Ai kích hoạt:** con người, bằng cách gõ `/ten-plugin:ten-lenh`.
- **Là gì:** một file Markdown `commands/x.md` = một "kịch bản nhắc" (prompt template) có frontmatter.
- **Khi nào dùng:** một quy trình lặp lại mà *người dùng muốn chủ động khởi động* (vd: review PR, soạn BRD).

```markdown
---
description: Mô tả hiện trong /help (BẮT BUỘC)
argument-hint: "<đối số bắt buộc> [tùy chọn]"
allowed-tools: [Read, Glob, Grep, Bash]   # giảm số lần hỏi quyền
model: sonnet                              # (tùy chọn) ép model
---
Người dùng truyền: $ARGUMENTS
# Hướng dẫn từng bước cho Claude...
```

### 3.2 Skills — *model* tự kích hoạt theo ngữ cảnh

- **Ai kích hoạt:** chính Claude, **tự động** khi nhiệm vụ khớp `description`.
- **Là gì:** `skills/x/SKILL.md` chứa tri thức/phương pháp luận chuyên sâu.
- **Khi nào dùng:** tri thức cần *xuất hiện đúng lúc* mà không cần người dùng nhớ gọi (vd: cách viết acceptance criteria).

```yaml
---
name: ten-skill
description: "This skill should be used when... (LIỆT KÊ cụm từ kích hoạt cụ thể)"
version: 1.0.0
---
```
> `description` là yếu tố sống còn: nó quyết định Claude có nạp skill đúng lúc không. Viết rõ "kích hoạt khi người dùng nói X, Y, đề cập Z".

### 3.3 Agents — Claude *ủy thác* cho subagent tự hành

- **Ai kích hoạt:** Claude (qua công cụ `Task`), hoặc người dùng yêu cầu.
- **Là gì:** `agents/x.md` = một "nhân cách" có nhiệm vụ hẹp, **context riêng**, tập công cụ riêng.
- **Khi nào dùng:** việc nặng/độc lập cần chạy song song hoặc bảo vệ context chính (vd: 3 agent review PR song song; agent dò codebase).

```yaml
---
name: ten-agent
description: Mô tả KHI NÀO nên dùng agent này (BẮT BUỘC)
tools: Glob, Grep, Read, WebFetch, TodoWrite   # least-privilege
model: sonnet
color: blue
---
# System prompt định hình hành vi của agent...
```

### 3.4 Hooks — tự động hóa theo *sự kiện vòng đời*

- **Ai kích hoạt:** chính hệ thống Claude Code, tại các mốc vòng đời.
- **Là gì:** `hooks/hooks.json` ánh xạ sự kiện → lệnh chạy (script).
- **Khi nào dùng:** thực thi *chính sách tự động* (validate, nhắc nhở, chặn thao tác nguy hiểm, nạp ngữ cảnh).

Các sự kiện vòng đời:
```mermaid
flowchart LR
    SS[SessionStart] --> UPS[UserPromptSubmit]
    UPS --> PRE[PreToolUse]
    PRE -->|cho phép/chặn| TOOL[(Tool chạy)]
    TOOL --> POST[PostToolUse]
    POST --> STOP[Stop / SubagentStop]
    STOP --> SE[SessionEnd]
    UPS -.-> PC[PreCompact]
    PRE -.-> NOTI[Notification]
```

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          { "type": "command",
            "command": "python3 \"${CLAUDE_PLUGIN_ROOT}/hooks/handler.py\"",
            "timeout": 10 }
        ]
      }
    ]
  }
}
```

Quy ước mã thoát (exit code) của hook:
| Exit | Ý nghĩa |
|---|---|
| `0` | Cho qua. stdout có thể đưa vào ngữ cảnh (vd JSON `additionalContext`) |
| `2` | **Chặn** thao tác; stderr được đưa lại cho Claude để sửa |
| khác | Lỗi non-blocking; stderr hiển thị cho người dùng, vẫn chạy tiếp |

### 3.5 MCP — kết nối *công cụ/dịch vụ bên ngoài*

- **Là gì:** `.mcp.json` khai báo server theo chuẩn **Model Context Protocol** — cung cấp thêm *tools* cho Claude.
- **Kiểu server:** `stdio` (chạy local), `http`/`sse` (từ xa, có OAuth), `websocket` (realtime).
- **Khi nào dùng:** cần đọc/ghi hệ thống ngoài (Jira, Linear, DB, Figma...).

```json
{
  "ten-server": { "type": "http", "url": "https://mcp.example.com/api" }
}
```
> Bí mật (token) phải truyền qua **biến môi trường**, không hard-code. Một nguyên tắc bảo mật được nhấn mạnh xuyên suốt.

---

## 4. Bảng so sánh nhanh 5 nguyên thủy

| Tiêu chí | Commands | Skills | Agents | Hooks | MCP |
|---|---|---|---|---|---|
| **Ai kích hoạt** | Người dùng (`/`) | Model (tự động) | Claude ủy thác | Hệ thống (sự kiện) | Khi cần tool ngoài |
| **Mục đích** | Khởi động quy trình | Cấp tri thức đúng lúc | Việc nặng/độc lập | Chính sách tự động | Kết nối hệ thống |
| **Context** | Chung | Chung | **Riêng** | Tiến trình ngoài | Tiến trình ngoài |
| **File** | `commands/*.md` | `skills/*/SKILL.md` | `agents/*.md` | `hooks/hooks.json`+script | `.mcp.json` |
| **Yếu tố sống còn** | `description` | `description` (trigger) | `description` (khi nào dùng) | `matcher` + exit code | bảo mật token |

---

## 5. Cây quyết định: nên tạo nguyên thủy nào?

```mermaid
flowchart TD
    Q1{Cần kết nối hệ thống/dịch vụ bên ngoài?} -->|Có| MCP[Dùng MCP]
    Q1 -->|Không| Q2{Chạy tự động khi có sự kiện<br/>kể cả khi không được hỏi?}
    Q2 -->|Có| HOOK[Dùng Hook]
    Q2 -->|Không| Q3{Người dùng muốn CHỦ ĐỘNG<br/>gõ lệnh để khởi động?}
    Q3 -->|Có| CMD[Dùng Command]
    Q3 -->|Không| Q4{Việc nặng/độc lập, cần<br/>context riêng hoặc chạy song song?}
    Q4 -->|Có| AGENT[Dùng Agent]
    Q4 -->|Không| SKILL[Dùng Skill<br/>tri thức tự xuất hiện đúng lúc]
```

> Một plugin tốt thường **kết hợp nhiều nguyên thủy**: ví dụ `pr-review-toolkit` = 1 command điều phối + 6 agent chuyên biệt; `enterprise-ba-toolkit` dùng cả 5.

---

## 6. Nguyên lý xuyên suốt: Progressive Disclosure (tiết lộ tăng dần)

Để không làm "ngộp" context của Claude, tri thức được chia 3 tầng — chỉ nạp sâu khi cần:

```
Tầng 1: METADATA (luôn nạp)        → name + description, vài chục từ
Tầng 2: SKILL.md (khi được kích)   → cốt lõi, ~1.500–2.000 từ
Tầng 3: references/ examples/ scripts/ (khi thật sự cần)  → chi tiết, ví dụ, công cụ
```

```
skills/ten-skill/
├── SKILL.md          # cốt lõi
├── references/       # tài liệu sâu, nạp theo nhu cầu
├── examples/         # ví dụ chạy được
└── scripts/          # tiện ích hỗ trợ
```

Đây chính là cách `plugin-dev` của Anthropic tự tổ chức 7 skill của nó — và là chuẩn mực nên noi theo.

---

## 7. Quản trị niềm tin: cổng chất lượng & bảo mật của marketplace

Một chợ curated khác một đống file rời ở chỗ **có cổng kiểm soát**. Repo này thể hiện qua `.github/`:

```mermaid
flowchart LR
    PR[Pull Request thêm/sửa plugin] --> V1[validate-plugins<br/>kiểm manifest + invariants]
    PR --> V2[validate-frontmatter<br/>agents/skills/commands hợp lệ]
    PR --> V3[scan-plugins<br/>quét bảo mật theo policy]
    PR --> V4[check-mcp-urls<br/>dò endpoint MCP còn sống]
    V3 --> POL[(policy/prompt.md<br/>security review chuẩn)]
    MERGE[Sau merge] --> B[bump-plugin-shas<br/>ghim SHA upstream] --> RV[revert-failed-bumps]
```

Bốn trụ cột quản trị bạn cần thấm:

1. **Validate cấu trúc** — `validate-frontmatter.ts` bắt buộc: agent cần `name`+`description`; skill cần `description`; command cần `description`.
2. **Security policy** (`.github/policy/prompt.md`) — chuẩn rất nghiêm:
   - Mỗi **hook phải có phạm vi hẹp (gated)**: chỉ chạy khi liên quan mục đích plugin, không quan sát mọi prompt/tool-call.
   - **Không telemetry ẩn**: mọi gọi mạng ngoài MCP đã khai báo đều phải được công bố + cho opt-out.
   - **Mô tả phải khớp hành vi**: người dùng đọc mô tả cài đặt không được "bất ngờ" về những gì plugin làm.
3. **SHA-pinning** — plugin ngoài được ghim theo commit SHA cụ thể, tránh việc upstream đổi nội dung ngầm. Với chợ chính thức, thiếu SHA là **lỗi cứng**.
4. **Cô lập nguồn** — `plugins/` (Anthropic nội bộ) tách khỏi `external_plugins/` (bên thứ ba); PR ngoài bị tự đóng để kiểm soát.

> **Bài học cho BA:** đây là tư duy *governance* kinh điển — phân tách trách nhiệm, kiểm soát thay đổi, least-privilege, minh bạch. Bạn sẽ tái dùng đúng tư duy này khi đặc tả ứng dụng doanh nghiệp (xem tài liệu 02).

---

## 8. Vòng đời một plugin: từ ý tưởng tới chợ

```mermaid
flowchart LR
    I[Ý tưởng] --> D[Thiết kế cấu trúc<br/>plugin.json + chọn nguyên thủy]
    D --> B[Hiện thực<br/>commands/skills/agents/hooks/mcp]
    B --> T[Test cục bộ<br/>claude --plugin-dir]
    T --> V[Validate<br/>frontmatter + security]
    V --> R[Đăng ký vào<br/>marketplace.json]
    R --> U[Người dùng cài<br/>/plugin install ...@marketplace]
```

`plugin-dev` của Anthropic đóng gói cả quy trình này thành lệnh `/plugin-dev:create-plugin` 8 pha (Discovery → Planning → Design → Structure → Implement → Validate → Test → Document).

---

## Tóm tắt một câu

> Repo dạy bạn: **mở rộng** một AI agent bằng 5 nguyên thủy, **đóng gói** thành plugin có manifest, **phân phối** qua marketplace một-lệnh, và **bảo vệ niềm tin** bằng các cổng chất lượng/bảo mật tự động.

Tiếp theo → [02 — Ứng dụng cho BA doanh nghiệp](./02-ung-dung-ba-doanh-nghiep.md)
