# Kerf

Bộ skills tiếng Việt cho AI agent, theo cấu trúc `<skill>/SKILL.md` chuẩn mà Claude Code, ZCode và các agent cùng chuẩn đều đọc được. Mỗi skill định hình một phần cách agent hành xử — từ cách giao tiếp với người dùng, quyết định kỹ thuật, đến cách viết code.

Tên bộ lấy từ *kerf* — vệt cắt mà lưỡi cưa để lại trên vật liệu: rộng đúng phần cần thiết, không ăn vào vật liệu thừa. Cả bộ theo đúng tinh thần đó: hỏi đúng một câu khi cần, viết đúng đoạn code phải có, không thêm gì ngoài mức tối thiểu để hoạt động tốt.

## Skills trong bộ

| Skill | Tác dụng | Dùng khi |
|-------|----------|----------|
| [stack-autopilot](skills/stack-autopilot/SKILL.md) | Agent tự quyết tech stack và kiến trúc cho người dùng không rành kỹ thuật — sau khi xin phép đúng một câu; tự tra phiên bản mới nhất khi tech stack được nêu mà không kèm phiên bản. | Khởi động dự án, người dùng nhờ chọn công nghệ giúp. |
| [lean-code](skills/lean-code/SKILL.md) | Viết code tối giản mà vẫn chất lượng: ưu tiên dùng lại codebase, thư viện chuẩn, tính năng gốc của nền tảng, dependency đã có; giữ nguyên validate ở ranh giới tin cậy, xử lý lỗi, bảo mật và accessibility. | Viết hoặc review code. |

## Cài đặt

Clone repo và sao chép skill cần dùng vào thư mục skills của agent:

```bash
git clone https://github.com/mhieuhonda/skills.git
cp -r skills/<ten-skill> <thu-muc-skills-cua-agent>
```

Vài vị trí thường gặp:

- **Claude Code** — `~/.claude/skills/` (mọi project) hoặc `<project>/.claude/skills/` (riêng project đó)
- **ZCode và agent cùng chuẩn** — thư mục `skills/` của project

Sau khi sao chép, agent tự nhận skill qua `description` trong frontmatter và kích hoạt khi tình huống khớp.

## Quy ước viết skill

- Thư mục `skills/<ten-skill>/SKILL.md`; tên skill tiếng Anh, viết thường, dùng gạch nối.
- Frontmatter YAML gồm `name` và `description`; `description` tiếng Việt, nêu rõ skill làm gì và khi nào agent nên kích hoạt.
- Nội dung tiếng Việt, đi thẳng vào hành vi agent cần thay đổi, không giải thích lại những gì agent vốn đã biết.
- Độ dài vừa phải — đủ để agent làm đúng, không hơn.

## Tác giả

[mhieuhonda](https://github.com/mhieuhonda)
