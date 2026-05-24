#!/usr/bin/env python3
"""
Enterprise BA Toolkit - Governance reminder hook (PreToolUse).

Mục đích: khi BA/Claude ghi một artifact yêu cầu (BRD, SRS, user story, RTM,
process map, stakeholder...), nhắc áp dụng các thực hành governance:
truy vết (traceability ID), xử lý PII/tuân thủ, và tiêu chí kiểm thử được.

Đặc tính an toàn (tuân thủ Anthropic Software Directory Policy):
- GATED: chỉ kích hoạt khi đường dẫn file khớp artifact BA -> không quan sát
  hoạt động ngoài phạm vi plugin.
- KHÔNG gọi mạng. KHÔNG đọc dữ liệu ngoài tool_input được truyền vào.
- KHÔNG chặn (non-blocking): luôn exit 0; chỉ chèn additionalContext nhắc nhở.
- Có thể tắt bằng biến môi trường ENABLE_BA_GOVERNANCE=0.
"""

import json
import os
import re
import sys

# Các mẫu đường dẫn được coi là "artifact yêu cầu của BA".
# Hook chỉ kích hoạt khi file khớp một trong các mẫu này (gated scope).
BA_PATH_PATTERNS = [
    r"/requirements/",
    r"/processes/",
    r"/stakeholders/",
    r"(^|/)BRD[-_]",
    r"(^|/)SRS[-_]",
    r"(^|/)RTM(\.|-|_)",
    r"(^|/)US[-_]\d",
    r"\.brd\.md$",
    r"\.srs\.md$",
    r"user-stories?/",
]

REMINDER = (
    "[Enterprise BA Toolkit - Governance] Bạn đang viết một artifact yêu cầu. "
    "Hãy đảm bảo: "
    "(1) Mỗi yêu cầu có mã định danh truy vết (BR-/FR-/NFR-/US-) và liên kết "
    "ngược về nhu cầu nghiệp vụ; "
    "(2) Đánh dấu và bảo vệ dữ liệu nhạy cảm/PII, ghi rõ ràng buộc tuân thủ; "
    "(3) Tiêu chí chấp nhận phải kiểm thử được (tránh từ mơ hồ, lượng hóa khi "
    "có thể); "
    "(4) Ghi nhận giả định/ràng buộc và đánh dấu [CẦN LÀM RÕ] thay vì bịa."
)


def matches_ba_artifact(file_path: str) -> bool:
    normalized = file_path.replace("\\", "/")
    for pattern in BA_PATH_PATTERNS:
        if re.search(pattern, normalized):
            return True
    return False


def main() -> None:
    # Cho phép người dùng tắt hook.
    if os.environ.get("ENABLE_BA_GOVERNANCE", "1") == "0":
        sys.exit(0)

    try:
        input_data = json.loads(sys.stdin.read())
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)  # Không parse được -> cho qua, không làm phiền.

    tool_name = input_data.get("tool_name", "")
    if tool_name not in ("Write", "Edit", "MultiEdit"):
        sys.exit(0)

    tool_input = input_data.get("tool_input", {})
    file_path = tool_input.get("file_path", "")
    if not file_path or not matches_ba_artifact(file_path):
        sys.exit(0)  # Ngoài phạm vi artifact BA -> không kích hoạt.

    # Non-blocking: chèn nhắc nhở vào ngữ cảnh của Claude, cho phép tool chạy.
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "additionalContext": REMINDER,
        }
    }
    print(json.dumps(output))
    sys.exit(0)


if __name__ == "__main__":
    main()
