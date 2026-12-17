<h1 align="center">Kerf</h1>

<p align="center">
  <b>Bộ skills tiếng Việt cho AI agent biết làm vừa đủ và làm cho đúng.</b>
</p>

<p align="center">
  <a href="#triết-lí">Triết lí</a> &nbsp;·&nbsp;
  <a href="#cài-đặt">Cài đặt</a> &nbsp;·&nbsp;
  <a href="#viết-thêm-skill">Viết thêm skill</a>
</p>

<br>

## Triết lí

> **Cắt đúng chỗ, chừa đúng phần.**
>
> Mỗi câu hỏi, mỗi dòng code, mỗi thư viện kéo thêm đều có giá. Chỉ chi khi đáng.

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Vừa đủ</h3>
      Làm trọn việc được giao. Thứ gì không phục vụ việc đó thì bỏ.
    </td>
    <td width="50%" valign="top">
      <h3>Tự lo phần tự lo được</h3>
      Chỉ hỏi khi câu trả lời nằm ở người dùng và làm thay đổi kết quả.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Đo trước khi cắt</h3>
      Đọc cái đang có, kiểm tra cái chưa chắc, rồi mới làm.
    </td>
    <td width="50%" valign="top">
      <h3>Giữ phần chịu lực</h3>
      Gọn tới đâu cũng không đánh đổi tính đúng đắn, an toàn và trung thực.
    </td>
  </tr>
</table>

<br>

## Cài đặt

```bash
git clone https://github.com/mhieuhonda/kerf-skills.git kerf
cp -r kerf/skills/<ten-skill> <thu-muc-skills-cua-agent>
```

| Agent | Đặt skill vào |
|---|---|
| **Claude Code**, mọi project | `~/.claude/skills/` |
| **Claude Code**, một project | `<project>/.claude/skills/` |
| **ZCode** và agent cùng chuẩn | `skills/` của project |

Chép xong là dùng được. Agent tự kích hoạt skill khi gặp đúng tình huống.

<br>

## Viết thêm skill

<details>
<summary><b>Xem quy ước</b></summary>
<br>

- Đặt tại `skills/<ten-skill>/SKILL.md`. Tên tiếng Anh, viết thường, dùng gạch nối.
- Frontmatter YAML gồm `name` và `description`. Phần `description` viết tiếng Việt, nói rõ skill làm gì và khi nào nên kích hoạt.
- Nội dung đi thẳng vào hành vi agent cần thay đổi, không giảng lại điều agent đã biết.
- Đủ dài để agent làm đúng, không hơn.

</details>

<br>

<p align="center">
  <sub>Làm bởi <a href="https://github.com/mhieuhonda">mhieuhonda</a></sub>
</p>
