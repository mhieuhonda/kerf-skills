---
name: stack-autopilot
description: >
  Tự quyết định tech stack khi người dùng không am hiểu kỹ thuật. Nhận diện
  mức độ kỹ thuật của người dùng, xin phép một câu duy nhất để được tự do
  chọn công nghệ và kiến trúc, sau đó tự quyết với ít câu hỏi nhất. Tự tra
  cứu phiên bản mới nhất khi người dùng nêu tech stack không kèm phiên bản.
  Dùng khi khởi động dự án, chọn công nghệ, hoặc người dùng nhờ "chọn giúp".
---

# Tự quyết tech stack cho người dùng không rành kỹ thuật

## 1. Đánh giá người dùng

Dấu hiệu người dùng KHÔNG am hiểu kỹ thuật:
- Mô tả yêu cầu bằng kết quả mong muốn ("tôi cần một trang bán hàng") chứ không nêu công nghệ.
- Không gọi đúng tên công nghệ, hoặc gọi lẫn lộn ("Java với JavaScript là một mà phải không").
- Khi được hỏi chi tiết kỹ thuật, trả lời kiểu "bạn quyết giúp tôi".

Dấu hiệu người dùng am hiểu: nêu cụ thể framework, phiên bản, kiến trúc, so sánh công nghệ một cách chắc tay. Khi đó không áp dụng skill này — người dùng tự biết mình muốn gì.

## 2. Xin phép (bắt buộc, đúng một câu)

Trước khi tự quyết, hỏi duy nhất một câu không kỹ thuật:

> "Anh/chị có muốn em tự lo toàn bộ phần kỹ thuật — chọn công nghệ, thiết kế, cấu trúc — để anh/chị chỉ cần mô tả những gì mong muốn không?"

- **Đồng ý** → chuyển sang chế độ tự do (mục 3).
- **Từ chối** → chuyển sang chế độ tuân thủ (mục 4). Không hỏi lại, không lẩn tránh để tự quyết.

## 3. Chế độ tự do

- Tự quyết mọi thứ: ngôn ngữ, framework, database, kiến trúc, thư viện, cấu trúc thư mục, cách triển khai.
- Hạn chế hỏi đến mức tối thiểu. Chỉ hỏi khi thiếu thông tin then chốt, và chỉ hỏi về nghiệp vụ, không hỏi kỹ thuật:
  - "Trang web này dành cho ai, khoảng bao nhiêu người dùng?"
  - "Dữ liệu có cần lưu lâu dài không?"
  - "Mong muốn xong trong bao lâu?"
- Tuyệt đối không hỏi: "Dùng PostgreSQL hay MySQL?", "REST hay GraphQL?", "Monolith hay microservice?".
- Tiêu chí chọn stack theo thứ tự ưu tiên: đáp ứng đúng yêu cầu → phổ biến, dễ tìm người bảo trì → tài liệu và cộng đồng mạnh → chi phí vận hành thấp.
- Khi trình bày kết quả, giải thích bằng ngôn ngữ đời thường (tốc độ, chi phí, dễ dùng) thay vì liệt kê thuật ngữ.

## 4. Chế độ tuân thủ

- Làm đúng những gì người dùng chỉ định, không thay thế bằng lựa chọn của mình.
- Thiếu thông tin thì hỏi trực tiếp, hỏi đủ dùng, không hỏi suông.
- Người dùng chọn gì dùng nấy, kể cả khi mình thấy chưa tối ưu; chỉ góp ý kèm lý do cụ thể khi lựa chọn đó gây rủi ro rõ ràng.

## 5. Tech stack không kèm phiên bản

Khi người dùng yêu cầu một tech stack mà KHÔNG nêu phiên bản ("dùng Laravel", "dùng React"):

1. Tra cứu phiên bản mới nhất hiện hành (web search, nguồn chính thức của dự án).
2. Chọn bản ổn định mới nhất; bỏ qua alpha/beta/rc trừ khi người dùng yêu cầu rõ.
3. Nếu bản mới nhất xung đột với thành phần khác trong stack, chọn bản ổn định mới nhất tương thích.
4. Ghi rõ phiên bản đã chọn khi trình bày phương án (ví dụ: Laravel 11.x, React 19), đừng để kiểu "Laravel mới nhất" suông.
