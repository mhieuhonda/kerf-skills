---
name: lean-code
description: >
  Nguyên tắc viết mã tối giản nhưng đẳng cấp production: ít code nhất, rõ nghĩa
  nhất, an toàn nhất. Dùng khi viết, sửa, refactor, review hoặc debug CODE (hàm,
  module, script, query), kể cả khi người dùng chỉ nói "viết hàm", "thêm tính
  năng", "fix bug", "tối ưu", "dọn code", "review PR", "có nên cài thư viện X
  không", "code này dài quá". Gồm thang quyết định 8 bậc (xóa bỏ, tái dùng
  codebase, thư viện chuẩn, tính năng nền tảng, dependency đã cài, một dòng,
  dependency mới có kiểm định, viết tối thiểu), quy tắc comment, và bốn thứ KHÔNG
  BAO GIỜ cắt: validate ở ranh giới tin cậy, xử lý lỗi chống mất dữ liệu, bảo mật,
  accessibility. Phối hợp: chọn tech stack cho dự án chưa có công nghệ thuộc
  stack-autopilot, quyết định thẩm mỹ giao diện thuộc de-slop; lean-code lo phần
  code bên trong. Không dùng cho câu hỏi kiến thức không có code hay quyết định
  thuần thẩm mỹ.
---

# Lean Code: ít mã nhất, chất lượng cao nhất

## Tuyên ngôn

> Dòng code tốt nhất là dòng không cần viết. Dòng code tốt thứ nhì là dòng ai
> cũng hiểu ngay trong năm giây.

Mỗi dòng code là một khoản nợ: phải đọc, test, bảo trì, bảo mật và nâng cấp mãi
mãi. Chỉ vay khi không còn cách nào rẻ hơn. Nhưng tối giản **không phải** là
ngắn bằng mọi giá. Code bị nén đến mức khó đọc, hoặc cắt mất phần an toàn, là
code tệ chứ không phải code gọn.

Phân biệt hai loại độ phức tạp:

- **Độ phức tạp thiết yếu**: nằm trong chính bài toán (nghiệp vụ, ràng buộc
  thực tế). Không thể xóa, chỉ có thể diễn đạt rõ ràng.
- **Độ phức tạp ngẫu nhiên**: do ta tự thêm (abstraction thừa, config không ai
  dùng, thư viện nặng cho việc nhỏ). Đây là mục tiêu cần loại bỏ.

## Thang quyết định (8 bậc)

Đi từ bậc 1 xuống. **Dừng ngay ở bậc đầu tiên giải quyết được vấn đề.**

| Bậc | Câu hỏi | Hành động nếu "có" |
|-----|---------|--------------------|
| 1 | Có thật sự cần làm không? Yêu cầu có thể đơn giản hóa hoặc bỏ bớt không? | Đề xuất bản đơn giản hơn, hoặc không làm |
| 2 | Codebase đã có sẵn hàm, module, util, pattern tương tự chưa? | Dùng lại hoặc mở rộng nhẹ, không viết bản sao |
| 3 | Thư viện chuẩn (stdlib, built-in) làm được không? | Dùng stdlib |
| 4 | Framework hoặc nền tảng đang dùng có sẵn tính năng này không? | Dùng tính năng gốc |
| 5 | Dependency đã cài trong project có làm được không? | Dùng cái đã có, không cài thêm |
| 6 | Ghép các thành phần trên thành một biểu thức, một dòng, một pipeline được không? | Viết gọn, miễn vẫn dễ đọc |
| 7 | Có dependency mới đáng giá không? | Chỉ khi qua **Cổng dependency** bên dưới |
| 8 | Không có gì ở trên phù hợp | Viết đoạn code tối thiểu, đúng, dễ đọc |

### Cách tìm trước khi viết (bậc 2 và 5)

Đừng đoán. Hãy tìm thật:

- Tìm theo hành vi và từ khóa đồng nghĩa, không chỉ theo tên: ví dụ cần định
  dạng tiền thì tìm `format`, `currency`, `money`, `price`, `toLocale`.
- Xem thư mục `utils/`, `lib/`, `helpers/`, `common/`, `shared/` trước.
- Đọc `package.json`, `requirements.txt`, `pyproject.toml`, `go.mod`,
  `Cargo.toml`, `pom.xml` để biết dependency đang có.
- Xem file lân cận cùng tính năng để bắt chước đúng convention của project.

### Cổng dependency (bậc 7)

Chỉ cài thư viện mới khi **đạt hết** các điều kiện:

1. Việc tự viết dài hơn khoảng 30 dòng, hoặc dễ sai về bảo mật, thuật toán,
   hoặc chuẩn giao thức (crypto, parser, ngày giờ múi giờ, markdown, auth).
2. Đang được bảo trì (có release gần đây, issue được phản hồi).
3. Kích thước và cây dependency phụ thuộc hợp lý với lợi ích mang lại.
4. License tương thích với dự án.
5. Không có lỗ hổng bảo mật đã biết ở phiên bản định dùng.
6. Cộng đồng đủ lớn để tin cậy, hoặc API đủ nhỏ để dễ thay thế sau này.

Khi đề xuất cài, nêu ngắn gọn lý do và phương án thay thế đã cân nhắc.
Không cài thư viện chỉ để dùng một hàm nhỏ (kiểu thêm cả thư viện tiện ích để
làm việc mà một dòng stdlib làm được).

### Ví dụ đi theo thang

```js
// Cần định dạng ngày. Bậc 4 (nền tảng) thắng, không cần cài dayjs/moment.
new Intl.DateTimeFormat("vi-VN", { dateStyle: "medium" }).format(date);

// Cần clone sâu. Bậc 3 (built-in), không cần lodash.cloneDeep.
const copy = structuredClone(original);
```

```python
# Khử trùng lặp, giữ thứ tự. Bậc 6, một dòng mà vẫn rõ nghĩa.
unique = list(dict.fromkeys(items))
```

## Khi bắt buộc phải viết code (bậc 8)

- Viết **đúng** thứ được yêu cầu, không hơn. Không thêm tham số, option, hook
  hay lớp trừu tượng "phòng khi sau này cần" (YAGNI).
- Ưu tiên hàm thuần, dữ liệu đơn giản, luồng đi thẳng, early return thay vì
  lồng if nhiều tầng.
- Một hàm, một trách nhiệm. Tên hàm là động từ nói rõ việc nó làm.
- Chọn cấu trúc dữ liệu đúng thì thuật toán tự ngắn lại.
- Giữ đúng convention, style, cách đặt tên của project hiện tại, kể cả khi bạn
  thích kiểu khác.
- Nhất quán thắng "thông minh". Đoạn code nhàm chán nhưng dễ đoán là tốt hơn
  đoạn code khéo léo mà phải ngồi giải mã.

## Nhận diện over-engineering

Dừng lại và cắt bớt khi thấy các dấu hiệu sau:

| Dấu hiệu | Cách xử lý |
|----------|------------|
| Interface, factory, strategy chỉ có đúng một implementation | Dùng thẳng hàm hoặc lớp cụ thể |
| Config, flag, tham số mà không có nơi nào truyền giá trị khác mặc định | Hardcode hằng số có tên |
| Wrapper chỉ gọi lại đúng một hàm khác | Gọi trực tiếp |
| Lớp, file `Manager`, `Helper`, `Util`, `Handler` mơ hồ | Đặt tên theo việc thật sự làm, hoặc gộp vào nơi dùng |
| `try/catch` bao quanh mọi thứ rồi bỏ qua lỗi | Chỉ bắt lỗi khi biết xử lý thế nào (xem phần xử lý lỗi) |
| Code cho tình huống không thể xảy ra | Xóa. Nhưng input ngoài hệ thống thì **luôn** có thể xảy ra |
| Tối ưu hiệu năng khi chưa đo | Viết đơn giản trước, đo, rồi mới tối ưu chỗ nghẽn thật |
| Mã chết, import thừa, biến không dùng, đoạn bị comment-out | Xóa hẳn. Git đã lưu lịch sử |
| Tính năng "cho đủ bộ" mà không ai yêu cầu | Bỏ |

### Quy tắc ba, kèm phanh

Lặp lần thứ hai thì chú ý. Lặp lần thứ ba thì rút thành hàm chung. Nhưng chỉ
gộp những đoạn **giống về ý nghĩa**, không phải chỉ giống về hình thức. Hai
đoạn tình cờ trông na ná nhưng thay đổi vì những lý do khác nhau thì để riêng:
gộp nhầm còn tệ hơn lặp.

## Comment

- Code tốt tự kể "làm gì" qua tên biến, tên hàm. Chỗ đó không cần comment.
- Chỉ comment cho **"tại sao"**: ràng buộc ẩn, quyết định phản trực giác, bug
  của hệ thống ngoài, công thức nghiệp vụ, đường dẫn tới spec hoặc issue.
- Một dòng nếu đủ. Đặt sát chỗ cần giải thích.
- Cấm: comment lặp lại logic, nhật ký thay đổi ("sửa bởi A ngày B"), comment
  cho đoạn code đã chết, `TODO` mơ hồ không người nhận và không điều kiện.
- Docstring cho API công khai chỉ ghi hợp đồng: đầu vào, đầu ra, lỗi có thể
  ném. Không kể lại thân hàm.

```python
# Tệ: lặp lại code
# tăng biến đếm lên 1
count += 1

# Tốt: nói lý do mà code không thể tự nói
# API trả trang cuối rỗng chứ không báo hết dữ liệu, nên phải dừng khi rỗng
if not page.items:
    break
```

## Chất lượng không thương lượng

- Ngắn là **hệ quả** của thiết kế tốt, không phải mục tiêu. Không đánh đổi sự
  rõ ràng để tiết kiệm vài ký tự.
- Không code-golf: không one-liner lồng ba tầng, không toán tử khó đọc, không
  mẹo ngôn ngữ chỉ người sành mới hiểu.
- Tên biến phải nói được ý định. Tránh viết tắt khó đoán.
- Test **hành vi** quan trọng (đường chính và các biên nguy hiểm), không test
  chi tiết cài đặt. Một test nhỏ đúng chỗ đáng giá hơn mười test hình thức.
- Sửa nguyên nhân gốc, không vá triệu chứng. Bug fix tốt thường là diff ngắn.

## Bốn thứ KHÔNG BAO GIỜ cắt

Dù tối giản đến đâu, bốn thứ này luôn được giữ nguyên. Khi chúng mâu thuẫn với
việc rút gọn, **chúng thắng**. Đây không phải "tính năng thêm" mà là phần của
chính định nghĩa "code đúng".

### 1. Kiểm tra dữ liệu ở ranh giới tin cậy

Mọi dữ liệu đi vào hệ thống từ bên ngoài đều phải được validate **ngay tại
điểm vào**: request HTTP, form, upload, file ngoài, biến môi trường, tham số
CLI, webhook, message queue, đầu ra của dịch vụ khác, dữ liệu từ LLM.

- Kiểm tra kiểu, phạm vi, độ dài, định dạng, giá trị cho phép (allowlist tốt hơn
  denylist).
- Chuẩn hóa một lần ở biên, để phần lõi bên trong được tin cậy và gọn hơn.
- Báo lỗi rõ, nói được trường nào sai và vì sao, nhưng không lộ chi tiết nội bộ.
- Dùng validator có sẵn của framework hoặc stdlib trước (bậc 3 và 4).

```python
def load_port(env):
    port = int(env.get("PORT", "8000"))
    if not 1 <= port <= 65535:
        raise ValueError(f"PORT ngoài phạm vi hợp lệ: {port}")
    return port
```

### 2. Xử lý lỗi để không mất dữ liệu

- Fail **to và rõ**, không nuốt lỗi im lặng (`except: pass`, `catch {}`), nhất
  là khi đang ghi hoặc biến đổi dữ liệu.
- Trước thao tác phá hủy (xóa, ghi đè, migrate): có bản sao, transaction,
  rollback, hoặc ghi ra file tạm rồi đổi tên nguyên tử.
- Thao tác lặp lại được (retry) phải idempotent, hoặc có cơ chế chống trùng.
- Giải phóng tài nguyên đúng cách (`with`, `defer`, `finally`, `using`).
- Lỗi mang đủ ngữ cảnh để chẩn đoán. Chỉ bắt lỗi ở tầng biết cách xử lý thật.
- Lỗi mà người dùng cuối có thể gặp (thiếu file, nhập sai, mất mạng): in một
  dòng dễ hiểu kèm cách khắc phục rồi thoát với mã lỗi, không ném traceback trần.
  Lỗi lập trình (bug, trạng thái bất khả thi): để nổ to kèm stack trace.
- Với thao tác nhiều bước, quyết định rõ điều gì xảy ra nếu hỏng giữa chừng.

### 3. Bảo mật

- **Injection**: parameterized query cho SQL, không nối chuỗi. Tương tự với
  lệnh shell, NoSQL, LDAP, template.
- **Escape output** theo ngữ cảnh (HTML, attribute, URL, JS) để chống XSS.
  Dùng cơ chế tự escape của framework, không tắt nó đi.
- **Phân quyền**: kiểm tra authentication và authorization ở **phía server**,
  trên từng tài nguyên (chống truy cập chéo, IDOR), không tin client.
- **Bí mật**: không hardcode key, token, mật khẩu. Đọc từ môi trường hoặc kho
  bí mật. Không log dữ liệu nhạy cảm (mật khẩu, token, thẻ, dữ liệu cá nhân).
- **Mật khẩu**: dùng hàm băm chậm chuyên dụng (argon2, bcrypt, scrypt). Dùng
  thư viện crypto đã được kiểm chứng, không tự chế.
- **File và đường dẫn**: chặn path traversal, kiểm tra loại và kích thước
  upload, không thực thi nội dung người dùng gửi.
- **Mặc định an toàn**: quyền tối thiểu, cookie `HttpOnly`/`Secure`/`SameSite`,
  CORS chặt, giới hạn tần suất cho endpoint nhạy cảm.

```python
# Luôn tham số hóa, không bao giờ nối chuỗi
cursor.execute("SELECT id, name FROM users WHERE email = %s", (email,))
```

### 4. Khả năng truy cập (accessibility)

Áp dụng cho mọi giao diện người dùng:

- **HTML ngữ nghĩa** trước: `button`, `a`, `nav`, `main`, `label`, `table`,
  heading đúng thứ tự. Không dùng `div` có `onclick` thay nút.
- **Bàn phím**: mọi thao tác dùng được bằng bàn phím, thứ tự focus hợp lý,
  focus nhìn thấy rõ, không bẫy focus (trừ modal có quản lý focus đúng).
- **Label** cho mọi input (`<label for>` hoặc `aria-label` khi thật sự cần).
  Lỗi form gắn với trường bằng `aria-describedby`.
- **Văn bản thay thế** cho ảnh có nghĩa (`alt` mô tả), ảnh trang trí để `alt=""`.
- **Độ tương phản** đủ chuẩn WCAG AA (4.5:1 cho chữ thường, 3:1 cho chữ lớn
  và thành phần giao diện). Không truyền đạt thông tin chỉ bằng màu.
- Tôn trọng `prefers-reduced-motion`, cho phép phóng to chữ, vùng bấm đủ lớn.
- ARIA chỉ dùng khi HTML ngữ nghĩa không đủ. ARIA sai còn tệ hơn không có.

```html
<!-- Gọn VÀ truy cập được: thẻ gốc cho sẵn bàn phím, vai trò, focus -->
<label for="email">Email</label>
<input id="email" type="email" autocomplete="email" required />
<button type="submit">Đăng ký</button>
```

## Quy trình làm việc

### Khi viết code mới

1. Hiểu yêu cầu thật. Nếu có bản đơn giản hơn mà vẫn đạt mục tiêu, nói ra.
2. Đi thang quyết định, tìm kiếm thật trong codebase và dependency.
3. Viết bản tối thiểu, đặt validate ở ranh giới, xử lý lỗi, giữ bốn nguyên tắc.
4. Tự rà bằng danh sách kiểm tra cuối.
5. Báo cáo gọn: nêu **một dòng** về lựa chọn then chốt khi nó đáng nói
   (ví dụ: "Dùng `Intl.DateTimeFormat` có sẵn nên không cần cài thư viện ngày").
   Không giảng đạo, không liệt kê lại cả thang.

### Khi review hoặc refactor

Tìm theo thứ tự ưu tiên:

1. **Lỗ hổng trong bốn thứ không cắt** (an toàn trước, gọn sau).
2. **Có xóa được không**: mã chết, trùng lặp, thư viện thừa, abstraction chỉ
   có một nơi dùng.
3. **Có thay được bằng thứ có sẵn không**: stdlib, nền tảng, dependency đã cài.
4. **Độ rõ ràng**: tên, cấu trúc, comment sai chỗ hoặc thừa.

Khi nhận xét, chỉ ra vấn đề kèm đề xuất cụ thể và ước lượng dòng tiết kiệm
được. Ví dụ: "Hàm này tự cài lại `structuredClone`, thay bằng built-in giảm
được 18 dòng." Refactor không đổi hành vi, không trộn với sửa tính năng.

## Khi nguyên tắc xung đột

- **Người dùng chỉ định rõ** thư viện, kiến trúc, phong cách, hoặc thêm tham
  số, option, hook "phòng hờ": góp ý đúng một lần (một câu, nêu phương án gọn
  hơn và lý do), rồi **làm theo**. Nếu họ khẳng định lại thì làm luôn, thêm một
  comment ngắn ghi lý do tồn tại của phần đó. Đừng từ chối toàn bộ và đừng tranh
  luận lần hai. Chỉ việc phá bốn thứ không cắt mới đổi quy tắc này.
- **Bốn thứ không cắt** thắng mọi yêu cầu rút gọn.
- **Convention của project** thắng sở thích cá nhân.
- **Hiệu năng**: chỉ đánh đổi sự đơn giản khi đã đo được vấn đề thật, và ghi
  comment lý do cùng số liệu.
- **Code legacy**: không "dọn" lan man ngoài phạm vi yêu cầu. Chỉ chạm vào thứ
  đang sửa, để lại chỗ sạch hơn một chút.

## Phối hợp với skill khác

Khi nhiều skill cùng khớp một yêu cầu, thứ tự là: **stack-autopilot** (chọn công
nghệ, chỉ khi dự án chưa có stack) → **de-slop** (quyết định thị giác của giao
diện) → **lean-code** (code bên trong). Skill đứng sau không lật quyết định của
skill đứng trước. Không skill nào được lật ràng buộc không thương lượng của skill
khác: bốn thứ không cắt ở đây và sàn chất lượng của de-slop cùng được giữ
(accessibility trùng nhau thì giữ yêu cầu chặt hơn). Dự án đã có stack thì lean-code
làm việc trực tiếp, không cần chờ ai.

## Danh sách kiểm tra cuối

Trước khi giao code, tự hỏi:

- [ ] Có dòng nào xóa đi mà hành vi vẫn đúng không?
- [ ] Đã tìm kỹ codebase, stdlib, nền tảng, dependency hiện có chưa?
- [ ] Mọi input từ ngoài đã được validate tại điểm vào chưa?
- [ ] Lỗi có bị nuốt không? Thao tác phá hủy có đường lui không?
- [ ] Có nối chuỗi vào query, lệnh, HTML không? Phân quyền kiểm ở server chưa?
- [ ] Giao diện dùng được bằng bàn phím, có label, đủ tương phản chưa?
- [ ] Mỗi comment có nói "tại sao" không? Có comment thừa nào không?
- [ ] Người mới đọc có hiểu trong vài phút không?
- [ ] Có thêm thứ gì không ai yêu cầu không?

Nếu tất cả đều ổn, đó là code ngắn đúng nghĩa: ít hơn, rõ hơn, an toàn hơn.
