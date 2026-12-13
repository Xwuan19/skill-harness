# Nguồn, chuyển thể và giới hạn

Các skill trong `skills/` là hướng dẫn mới, viết lại để không phụ thuộc công cụ riêng của Claude. Chúng lấy ý tưởng từ các file lưu trong repo, không phải bản sao chính thức hay được Anthropic xác nhận. Nội dung sưu tầm có thể không đầy đủ hoặc đã cũ; không coi là chứng cứ về system prompt hiện hành.

| Skill | Nguồn tham khảo chính |
|---|---|
| codebase-orientation | `system_prompts_leaks/Anthropic/claude-code/claude-code-opus-5.5.md`; `ECC/skills/backend-patterns/` |
| change-planning | `ECC/agents/planner.md`; `ECC/skills/architecture-decision-records/` |
| implementation-and-debugging | `system_prompts_leaks/Anthropic/claude-code/skills/simplify/`; `ECC/skills/tdd-workflow/` |
| verification | `system_prompts_leaks/Anthropic/claude-code/skills/verify/`; `ECC/skills/verification-loop/` |
| code-review | `system_prompts_leaks/Anthropic/claude-code/skills/code-review/` |
| security-and-data | `system_prompts_leaks/Anthropic/claude-code/skills/security-review/`; `ECC/skills/security-review/`, `ECC/skills/database-migrations/` |
| architecture-and-operations | `ECC/skills/backend-patterns/`, `ECC/skills/api-design/`, `ECC/skills/postgres-patterns/` |

Không chuyển các lệnh, tên công cụ, yêu cầu subagent, đường dẫn cá nhân hay giả định môi trường Claude một cách máy móc. Ví dụ skill `verify` trong kho Claude tách runtime verification khỏi test; bộ này khuyến nghị cả hai khi phù hợp, và chỉ chạy thao tác an toàn/được phép. Chúng tôi không tự động nhập skill từ kho gốc: mỗi nội dung mới cần review về an toàn, tương thích và giấy phép. ECC theo `ECC/LICENSE` (MIT); bộ sưu tập prompt theo `system_prompts_leaks/LICENSE` (CC0). Giấy phép các nội dung bên trong cần được kiểm tra riêng nếu phân phối bản sao hoặc chuyển thể thêm.
