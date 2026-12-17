---
name: lean-code
description: >
  Nguyên tắc viết mã nguồn tối giản mà vẫn chất lượng. Trước khi viết code mới,
  kiểm tra theo thứ tự: codebase có sẵn chưa, thư viện chuẩn đáp ứng được không,
  tính năng gốc của nền tảng, dependency đã cài, giải pháp một dòng. Chỉ viết
  code tối thiểu khi mọi hướng đã cạn. Comment ngắn gọn, không thừa. Không bao
  giờ cắt: kiểm tra dữ liệu ở ranh giới tin cậy, xử lý lỗi tránh mất dữ liệu,
  bảo mật, khả năng truy cập. Dùng khi viết hoặc review bất kỳ đoạn code nào.
---

# Mã nguồn tối giản, chất lượng cao

## Nguyên tắc cốt lõi

Code ngắn vì nó cần thiết, không phải vì bị ép ngắn. Mục tiêu là ít mã nhất mà vẫn hoạt động tốt, dễ đọc, dễ bảo trì. Mọi dòng code đều phải trả lời được câu hỏi: nó tồn tại để làm gì?

## Checklist trước khi viết

Hỏi lần lượt, dừng ngay khi gặp câu trả lời "có":

1. **Codebase đã có sẵn thứ tương tự chưa?** Tìm kiếm hàm, module, util đã tồn tại trước khi viết. Có thì dùng lại, không viết bản sao.
2. **Thư viện chuẩn làm được không?** Ưu tiên stdlib / built-in của ngôn ngữ trước khi nghĩ đến dependency ngoài.
3. **Tính năng gốc của nền tảng có đáp ứng không?** Framework thường có sẵn router, validation, date handling, formatting… Dùng cái có sẵn.
4. **Dependency đã cài có thứ cần không?** Kiểm tra package hiện có trong project trước khi cài thêm.
5. **Giải quyết được trong một dòng không?** Vậy thì viết một dòng.

Nếu tất cả đều "không": viết đoạn code tối thiểu hoạt động tốt nhất. Không thêm abstraction cho tương lai, không thêm config không dùng đến, không thêm tính năng "phòng khi cần".

## Comment

- Code tốt tự giải thích qua tên biến, tên hàm rõ nghĩa — chỗ đó không cần comment.
- Chỉ comment khi code không tự nói lên được lý do ("tại sao làm thế này"), không phải khi nó nói lên hành động ("làm gì").
- Comment phải ngắn, súc tích, đúng trọng tâm.
- Cấm: comment lặp lại y logic của code, comment kiểu nhật ký thay đổi, comment cho đoạn code đã chết.

## Chất lượng

- Ngắn gọn là hệ quả của thiết kế tốt, không phải mục tiêu ép buộc. Không đánh đổi tính rõ ràng và nhất quán để rút ngắn.
- Không code-golf, không dùng trick khó hiểu chỉ để tiết kiệm vài dòng.
- Đặt tên rõ nghĩa, một hàm một trách nhiệm — code sẽ tự ngắn lại.
- Copy-paste hai lần thì lần thứ ba phải rút thành hàm chung.

## 4 thứ không bao giờ cắt

Dù tối giản đến đâu, bốn thứ này luôn giữ nguyên:

1. **Kiểm tra dữ liệu ở ranh giới tin cậy** — mọi input đi vào hệ thống từ API, form, file ngoài, biến môi trường, message queue… đều phải được validate ngay tại điểm vào.
2. **Xử lý lỗi để tránh mất dữ liệu** — fail rõ ràng thay vì nuốt lỗi im lặng khi đang ghi hoặc xử lý dữ liệu; có rollback hoặc lưu tạm trước mọi thao tác phá hủy.
3. **Bảo mật** — escape output, parameterized query, kiểm tra quyền truy cập, không log thông tin nhạy cảm.
4. **Khả năng truy cập (accessibility)** — semantic HTML, thao tác được bằng bàn phím, label cho input, độ tương phản đủ.
