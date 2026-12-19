---
name: de-slop
description: >
  Khử dấu hiệu AI slop trong giao diện (UI) web/app. Nhận diện các mặc định
  visuals mà AI hay sinh ra khi thiết kế — gradient tím, ba card đều nhau,
  emoji làm icon, hero căn giữa, Inter toàn trang — rồi thay bằng quyết định
  thiết kế suy ra từ nội dung và mục đích trang. Không áp một phong cách cố
  định: tối giản hay maximalist, sáng hay tối đều hợp lệ, miễn là lựa chọn có
  lí do và khớp nội dung. Dùng khi tạo mới, chỉnh sửa, thiết kế lại hoặc
  review giao diện — landing page, web, dashboard, app, component, CSS.
  Không dùng cho việc sửa logic hay bug không đụng đến phần trình bày.
---

# Khử AI slop trong giao diện

## Triết lí

AI slop không phải là một phong cách xấu — nó là vắng mặt của lựa chọn. Gradient tím, ba card đều nhau, emoji icon không lộ vì "AI hay dùng"; chúng lộ vì chúng là thứ model nhặt lên khi không ai quyết định gì. Cả nghìn trang sinh ra mà không ai chọn màu, chọn chữ, chọn bố cục — nên chúng giống nhau.

Vì vậy skill này không cấm phong cách nào, và không cấp bộ theme để thay mặc định. Brutalist, tối giản, glassmorphism, maximalist — đều được, miễn là một quyết định, không phải một mặc định. Khử slop = tự trả lời những câu hỏi mà default đã trả lời hộ.

## Quy trình

Quy mô quyết định chạy bao xa. Tạo trang/app mới: đủ 4 bước. Sửa một component nhỏ: bỏ bước 1–2, chạy bước 3–4 trên phần đụng đến, giữ nguyên quyết định trục của trang. Chỉ review giao diện có sẵn: chạy bước 3–4.

### 1. Nội dung đi trước, khung theo sau

Trước khi mở file, viết ra 3–5 câu định hướng:

- Trang này nói cái gì, cho ai xem, người xem cần làm hành động gì?
- Nội dung có chất gì riêng — tông giọng, ngành, bối cảnh sử dụng?
- Một từ cho cảm giác cần tạo khi mở trang. Từ nào gắn được cho 100 trang khác cũng là từ rỗng — chọn từ khác.

Viết luôn nội dung thật vào bản định hướng: tên thật, con số thật, câu chữ thật. Cấu trúc mọc từ nội dung; không có nội dung thì không có gì để khung ôm. Thiếu nội dung thật, hỏi người dùng xin, hoặc tự viết nháp và đánh dấu rõ là nháp.

Project đã có design system, brand guideline, token màu, component library? Đó là những quyết định đã có chủ — dùng lại. Skill này chỉ quyết phần còn trống, không ghi đè brand sẵn có.

### 2. Quyết định từng trục, truy về được nội dung

Với mỗi trục, chọn một hướng và đưa được lí do:

- **Bố cục** — đối xứng hay lệch, dày hay thoáng, mấy cột, container rộng bao nhiêu.
- **Màu** — nền, chữ, một màu nhấn. Cần màu thứ hai thì phải có lí do riêng.
- **Chữ** — cặp font display + body khác vai, tỉ lệ cỡ, đậm nhạt.
- **Thành phần** — card, viền, bo góc, đổ bóng theo một ngôn ngữ hình học duy nhất.
- **Chuyển động** — có hay không, ở đâu, nhanh chậm bao nhiêu.
- **Hình ảnh** — có hay không, ảnh hay minh hoạ, chụp hay vẽ, hướng gì.
- **Văn bản** — giọng thật, tên thật, số thật, CTA nói đúng hành động.

Ba phép thử cho lí do:

1. **Neo nội dung** — lí do chỉ tay vào một chi tiết cụ thể của trang này (một câu chữ, một con số, một bối cảnh dùng). "Vì nội dung là sản phẩm AI" không phải lí do; "vì trang bán phụ tùng cũ, khách là thợ máy" mới là.
2. **Đổi nội dung** — tưởng tượng thay sản phẩm bằng một sản phẩm khác hẳn. Trục nào vẫn đứng nguyên thì trục đó chưa phục vụ nội dung.
3. **Phân biệt quy ước** — link xanh, đỏ = lỗi là quy ước người dùng đã quen, là lí do hợp lệ. Slop là thiếu quyết định, không phải theo quy ước.

Không đưa được lí do nào thì dừng tay, đừng chọn bừa — đọc lại định hướng bước 1 hoặc hỏi người dùng. Chọn mặc định vì hết ý tưởng vẫn là chọn mặc định.

Bắt chước một sản phẩm thật vì nội dung cùng loại thì được — đó là tham khảo có nguồn. Nhặt theme theo cảm hứng của máy thì không — đó là mặc định đội lốt.

### 3. Soi bảng dấu hiệu

Khi đã có code giao diện (vừa sinh ra hoặc đang có), mở `references/tells.md` (thư mục `references/` cạnh file này), quét theo từng nhóm: màu, chữ, bố cục, thành phần, chuyển động, hình ảnh, văn bản. Trang mới quét đủ các nhóm; sửa cục bộ chỉ tra nhóm liên quan.

Nguyên tắc xử lí từng dấu hiệu:

- Lí do neo được vào nội dung riêng của trang (đem sang trang khác thì hết đúng) → giữ.
- Không có lí do, hoặc lí do không cần biết nội dung vẫn nối được → bỏ, thay bằng quyết định từ bước 2.

Cột "Cách thoát" trong bảng là hướng gợi ý, không phải công thức. Giải pháp mà mười trang khác cũng giải được theo cùng một hướng thì hướng đó đang thành mặc định mới — đổi hướng.

### 4. Tự vấn trước khi giao

- **Truy nguồn gốc** — với mỗi element, hỏi "tại sao ở đây, tại sao thế này". Câu trả lời là "thì mọi trang đều có" thì đó là slop.
- **Soi lại bằng mắt** — render hoặc chụp screenshot nếu làm được, nhìn tổng thể trang thay vì chỉ đọc code. Đọc code không thấy lệch nhịp, nhìn trang thấy ngay.

## Sàn không thương lượng

Sự tự do phía trên không được mua bằng năm thứ này:

1. Độ tương phản WCAG AA — chữ 4.5:1, thành phần UI 3:1; tính từ mã hex lúc chọn màu, kể cả trên nền gradient, không đo bằng mắt.
2. HTML ngữ nghĩa, thao tác được bằng bàn phím, focus nhìn thấy được.
3. Tôn trọng `prefers-reduced-motion` nếu có animation.
4. Dùng tốt ở màn hình 375px; đích chạm tối thiểu 24×24px.
5. Nội dung thật, hoặc placeholder được đánh dấu rõ là placeholder.

Không phong cách nào đáng đánh đổi năm thứ này. Xung đột thì đổi phong cách, không đổi sàn.
