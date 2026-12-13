# Skill Harness — bộ kỹ năng code cho từng dự án

Bộ skill chuyển thể các phương pháp làm việc của Claude Code cho OpenCode và Antigravity, phục vụ các codebase lớn. Chỉ cài vào **project được chọn**, không sửa cấu hình hoặc skill global. Đây không phải Claude Code và không thay đổi model.

## Dùng trên Windows

1. Mở project đích trong OpenCode app hoặc Antigravity app. Clone repo này vào một thư mục riêng, **không clone đè lên project**.
2. Yêu cầu agent: “Đọc `AGENTS.md` trong repo skill, khảo sát project hiện tại, đề xuất skill và đích cài local, rồi chờ tôi duyệt trước khi ghi.” Cung cấp đường dẫn repo skill nếu cần.
3. Xem kế hoạch và duyệt. Công cụ cần Python 3.9+ (`py -3` trên Windows); không cần cài thư viện ngoài. Ví dụ từ PowerShell:

```powershell
py -3 C:\duong-dan\skill-harness\install.py --project C:\duong-dan\project --harness opencode
# Sau khi kiểm tra kế hoạch:
py -3 C:\duong-dan\skill-harness\install.py --project C:\duong-dan\project --harness opencode --apply
```

Dùng `--harness antigravity` hoặc `--harness both` nếu cần. Mặc định cài toàn bộ 7 skill chung; dùng `--skills codebase-orientation,code-review` để chọn. Cài lại không ghi đè bất kỳ skill đã tồn tại: công cụ báo xung đột và không ghi gì. Muốn cập nhật, hãy so sánh và xử lý thủ công sau khi sao lưu. Không đặt project đích bên trong repo skill.

OpenCode: `.opencode/skills/<name>/SKILL.md`. Antigravity: `.agents/skills/<name>/SKILL.md` (theo [hướng dẫn adapter ECC](ECC/docs/ANTIGRAVITY-GUIDE.md)). Hai bản cài độc lập nếu chọn `both`. Sau khi cài, mở phiên mới, kiểm tra danh sách skill trong app và thử yêu cầu dùng một skill. Việc tự kích hoạt tùy phiên bản/harness/model; nếu không nhận diện, kiểm tra tài liệu phiên bản đang dùng thay vì cài vào global.

Skill là hướng dẫn theo ngữ cảnh, không phải system prompt và không đảm bảo luôn được nạp. Hãy giữ quy tắc project trong file hướng dẫn sẵn có của project; không ghi đè `AGENTS.md`. Để có hiệu lực xuyên phiên, sau khi kiểm tra cơ chế của harness, bổ sung thủ công một chỉ dẫn ngắn vào file hướng dẫn project hiện có, ví dụ: “Với tác vụ lập trình, tìm và dùng skill local phù hợp; tuân thủ quy tắc project và xác minh thay đổi.”

## Nguồn và phạm vi

Xem [SOURCES.md](SOURCES.md) để biết xuất xứ, giới hạn và lựa chọn chuyển thể. Các thư mục `ECC/` và `system_prompts_leaks/` là tài liệu nguồn, **không tự động được cài**. Không chạy lệnh trong tài liệu nguồn một cách máy móc. Xem nội dung skill trước khi dùng, đặc biệt nếu làm việc với dữ liệu thật hoặc dịch vụ production.

Kiểm thử công cụ: `py -3 -m unittest discover -s tests` (hoặc `python3` trên Unix).
