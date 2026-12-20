---
name: de-slop
description: >
  Khử "AI slop" trong giao diện: thay các mặc định thị giác (gradient tím, ba
  card đều nhau, Inter toàn trang, emoji làm icon, hero căn giữa kèm hai nút)
  bằng quyết định có lí do, truy được về nội dung thật của trang. Dùng khi tạo
  mới, sửa, thiết kế lại hoặc review phần GIAO DIỆN (landing page, dashboard,
  app, component, form, slide HTML), kể cả khi người dùng chỉ nói "làm đẹp lên",
  "nhìn generic quá", "cho đỡ giống AI", "redesign". Gồm quy trình 6 bước, script
  quét dấu hiệu và đo tương phản, sàn chất lượng không thương lượng (WCAG AA,
  bàn phím, reduced-motion, 375px). Phối hợp: dự án chưa có stack thì
  stack-autopilot chọn công nghệ trước, de-slop chỉ quyết phần thị giác; code
  logic thuộc lean-code. Không dùng cho bug logic, backend, API, email HTML hay
  câu hỏi không liên quan giao diện.
---

# Khử AI slop trong giao diện

Slop là giao diện không có ai quyết định. Gradient tím, ba card đều nhau, emoji làm icon lộ ra vì đó là thứ model nhặt lên khi không có lựa chọn nào được đưa ra. Cả nghìn trang sinh ra như vậy nên cả nghìn trang giống nhau.

Hai hệ quả:

- Không phong cách nào bị cấm. Brutalist, tối giản, glass, maximalist đều được, miễn là một quyết định có lí do.
- Chạy từ mặc định cũ sang mặc định mới (kem + serif + đất nung, nhãn HOA, đánh số 01/02/03) vẫn là slop. Khử slop là tự trả lời những câu mà mặc định đã trả lời hộ.

## Khi có xung đột, thứ tự thắng

1. Lời người dùng. Họ chỉ định rõ một màu, một font, một kiểu, kể cả kiểu nằm trong bảng dấu hiệu, thì làm đúng như vậy và không phản biện. Ngoại lệ duy nhất: lựa chọn phá sàn chất lượng (xem câu cuối file).
2. Quyết định đã có chủ trong project: design system, token, brand guideline, component library, logo. Dùng lại. Skill này chỉ quyết phần còn trống.
3. Sàn chất lượng ở cuối file.
4. Skill này.

## Phối hợp với skill khác

Khi nhiều skill cùng khớp một yêu cầu, thứ tự là: **stack-autopilot** (chọn công nghệ, chỉ khi dự án chưa có stack) → **de-slop** (thị giác của giao diện) → **lean-code** (code bên trong).

- de-slop chỉ quyết phần thị giác và nội dung giao diện. Không chọn framework, database hay kiến trúc. Chưa có stack mà yêu cầu nhỏ (một trang, một component) thì dùng công nghệ đơn giản nhất đáp ứng được, đừng chặn công việc.
- Logic bên trong component (xử lý dữ liệu, gọi API, validate) theo lean-code.
- Không skill nào lật ràng buộc không thương lượng của skill khác. Sàn chất lượng ở đây và "bốn thứ không cắt" của lean-code cùng được giữ. Phần accessibility trùng nhau thì giữ yêu cầu chặt hơn.

## Chọn mức chạy

| Việc | Chạy |
| --- | --- |
| Trang hoặc app mới, thiết kế lại | bước 0 đến 5 |
| Sửa một component hoặc một khu vực | bước 0, rồi 3 đến 5 trên phần đụng đến; giữ nguyên quyết định trục của trang. Thấy slop ngoài phần được nhờ thì ghi một dòng trong báo cáo, không tự sửa |
| Chỉ review | bước 0, 4, rồi trả báo cáo theo mẫu; không tự sửa nếu không được nhờ |

## Bước 0. Đọc cái đang có

Trước khi quyết gì, tìm những thứ đã có chủ: `tailwind.config`, biến CSS, theme, `package.json` (thư viện UI), font đang nạp, logo, README hoặc tài liệu brand. Ghi 3 đến 5 dòng "đã có chủ: ...". Có code giao diện sẵn thì chạy `python scripts/scan.py <thư-mục>` (thư mục `scripts/` cạnh file này) để lấy hiện trạng.

## Bước 1. Định hướng, viết trước khi mở file code

Viết 5 đến 8 dòng, gồm:

- Trang nói gì, cho ai, người xem cần làm hành động nào.
- Một chi tiết riêng của nội dung (một câu chữ, một con số, một bối cảnh dùng) để thiết kế bám vào.
- Một từ cho cảm giác cần tạo. Từ gắn được cho 100 trang khác (hiện đại, sạch, chuyên nghiệp) là từ rỗng, chọn lại.
- Một thứ đáng nhớ duy nhất. Dồn sự táo bạo vào đó, phần còn lại giữ yên và kỷ luật.
- Nội dung thật: tên, số, câu chữ thật. Thiếu thì tự viết nháp và đánh dấu rõ là nháp.

Chỉ hỏi người dùng khi câu trả lời nằm ở họ và đổi được kết quả (tên thương hiệu, ngành, đối tượng mà không suy ra được). Mọi thứ khác tự quyết.

## Bước 2. Quyết định từng trục, truy được về nội dung

| Trục | Phải trả lời được |
| --- | --- |
| Bố cục | Đối xứng hay lệch, dày hay thoáng, mấy cột, rộng bao nhiêu, căn trái hay giữa |
| Màu | Nền, chữ, một màu nhấn. Màu thứ hai cần lí do riêng |
| Chữ | Font nào giữ vai gì, thang cỡ (ratio), độ đậm ở đâu |
| Thành phần | Một ngôn ngữ hình học: bán kính, viền, bóng, theo một logic |
| Chuyển động | Có hay không, ở đâu, để dẫn mắt hay để phản hồi thao tác |
| Hình ảnh | Có hay không, ảnh hay vẽ, thật hay minh hoạ, hướng nghệ thuật nào |
| Văn bản | Giọng, cách xưng hô, tên gọi hành động, CTA nói đúng việc sẽ xảy ra |

Chốt thành token trước khi code: 4 đến 6 màu có tên kèm hex, vai của từng font, ratio thang cỡ, bán kính, viền và bóng, đơn vị khoảng cách cơ sở.

Mỗi quyết định qua ba phép thử:

1. Neo nội dung. Lí do chỉ tay vào một chi tiết cụ thể của trang này. "Vì đây là sản phẩm AI" không phải lí do. "Vì trang bán phụ tùng cũ, khách là thợ máy" mới là.
2. Đổi nội dung. Thay sản phẩm bằng một sản phẩm khác hẳn. Trục nào vẫn đứng nguyên thì trục đó chưa phục vụ nội dung.
3. Phân biệt quy ước. Link màu xanh, màu đỏ cho lỗi là quy ước người dùng đã quen, dùng được. Slop là thiếu quyết định, không phải theo quy ước.

Rồi soi cả kế hoạch: nhận một brief cùng loại nhưng khác tên, kế hoạch này có ra y hệt không? Ra y hệt thì sửa phần đó, và nói đã đổi gì, vì sao.

Không đưa được lí do thì dừng, đọc lại bước 1 hoặc hỏi. Chọn đại vì hết ý tưởng vẫn là chọn mặc định. Bắt chước một sản phẩm thật cùng loại nội dung thì được (có nguồn tham khảo). Nhặt theme theo cảm hứng thì không.

## Bước 3. Dựng

- Đưa token vào biến CSS hoặc theme config trước. Component chỉ tham chiếu token, không gõ cứng màu.
- Dựng thứ đáng nhớ trước, rồi mới đến phần xung quanh.
- Đưa nội dung thật vào ngay từ đầu. Copy là một phần của thiết kế: CTA nói đúng việc ("Lưu thay đổi", không phải "Gửi"), một hành động giữ một tên xuyên suốt luồng, lỗi nói chuyện gì xảy ra và cách sửa, không xin lỗi, không "Oops".
- Coi chừng specificity CSS: selector theo class và theo element dễ triệt tiêu nhau, nhất là padding và margin giữa các section. Giữ một nguồn duy nhất cho khoảng cách.
- Nội dung tiếng Việt: đọc nhóm VIE trong `references/tells.md` trước khi chốt font và line-height.

## Bước 4. Soi bảng dấu hiệu

Chạy `scripts/scan.py` để lấy các dấu hiệu máy móc (mã, file, dòng). Rồi đọc `references/tells.md` theo nhóm liên quan; bảng chỉ mục ở đầu file cho biết nhóm nào ứng với việc gì. Tạo mới quét đủ nhóm, sửa cục bộ chỉ nhóm liên quan. Scan sạch chưa có nghĩa là sạch: hero, nhịp section, giọng copy chỉ nhìn bằng mắt mới thấy.

Xử lí từng dấu hiệu:

- Lí do neo được vào nội dung riêng của trang (đem sang trang khác thì hết đúng): giữ.
- Không có lí do, hoặc lí do không cần biết nội dung vẫn nối được: bỏ, thay bằng quyết định từ bước 2.

Cột "Thoát" là hướng gợi ý, không phải công thức. Cách thoát mà mười trang khác cũng làm được thì chính nó là mặc định mới.

## Bước 5. Kiểm trước khi giao

- Truy nguồn: với mỗi element hỏi "vì sao ở đây, vì sao thế này". Câu trả lời "vì trang nào cũng có" là slop.
- Bỏ bớt một món: tìm một thứ trang trí không phục vụ gì và cắt đi.
- Nhìn bằng mắt nếu render được: chụp ở 375px và 1280px, xem tổng thể. Đọc code không thấy nhịp lệch, nhìn trang thấy ngay.
- Đo tương phản bằng `python scripts/contrast.py '<chữ>' '<nền>' ['<nền khác>'...]` cho **từng cặp** chữ và nền đã chốt ở bước 2. Liệt kê đủ bảng cặp, kể cả cặp phụ (caption, nhãn nhỏ, placeholder, chữ trên ảnh, viền focus), không chỉ cặp chính. Gradient thì đưa vào từng điểm dừng. Cặp nào trượt thì sửa token rồi đo lại, không chỉ ghi chú. Trên shell phải bọc mã màu bằng nháy đơn vì dấu `#` mở comment. Không chạy được script thì tính tay bằng công thức luminance của WCAG và nói rõ là tính tay.
- Đối chiếu sàn chất lượng bên dưới.

## Mẫu báo cáo khi review

Mở bằng hai câu: trang đang quyết định những gì, và đang để mặc định ở đâu. Rồi tối đa 10 mục, nặng nhất trước:

```
MÃ | vị trí (file:dòng hoặc vùng trên trang) | vì sao ở trang này là mặc định | đề xuất cụ thể, một hướng
```

Kết bằng mục "Giữ nguyên": những chỗ đã là quyết định tốt, để không bị sửa nhầm.

## Sàn chất lượng, không thương lượng

Sự tự do ở trên không được mua bằng những thứ này:

1. Tương phản WCAG AA: chữ thường 4.5:1, chữ lớn (từ 24px, hoặc 18.66px đậm) và thành phần UI 3:1. Tính từ mã hex lúc chọn màu bằng `scripts/contrast.py`, kể cả trên gradient (đo điểm tệ nhất), không đo bằng mắt.
2. HTML ngữ nghĩa (đúng thẻ `nav`, `main`, `button`, `a`, `label`), dùng được bằng bàn phím, `:focus-visible` nhìn thấy rõ. Bỏ outline thì phải có kiểu focus thay thế.
3. Có animation tự chạy thì tôn trọng `prefers-reduced-motion`.
4. Dùng tốt ở 375px, không cuộn ngang. Đích chạm tối thiểu 24×24px, nút chính trên cảm ứng nên 44px.
5. Nội dung thật, hoặc placeholder được đánh dấu rõ là placeholder.

Xung đột với phong cách thì đổi phong cách, không đổi sàn. Riêng khi người dùng chỉ định rõ một lựa chọn phá sàn (ví dụ màu chữ không đủ tương phản): làm đúng yêu cầu, nêu đúng một câu về vấn đề, đưa một biến thể đạt chuẩn gần nhất, rồi theo quyết định cuối của họ. Không phản biện lần hai.
