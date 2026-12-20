# Bảng dấu hiệu AI slop

Bảng tra cho bước 4 trong `SKILL.md`. Mỗi dấu hiệu có mã, và ba dòng: **Nhận dạng** (nhìn thấy gì), **Vì sao lộ** (vì sao đọc là máy sinh), **Thoát** (hướng đi khác, thường có nhiều lối).

Đây là bảng soi, không phải danh sách cấm. Dấu hiệu chỉ là slop khi nó ở đó mà không ai chọn. Lí do neo được vào nội dung riêng của trang thì giữ. Và nhớ: cách thoát mà mười trang khác cũng làm theo được thì chính nó thành mặc định mới.

Mã có dấu `*` được `scripts/scan.py` dò (in ra đúng mã này). Phần còn lại chỉ phát hiện bằng mắt và bằng đọc nội dung.

## Chỉ mục nhóm

| Nhóm | Mã | Đọc khi |
| --- | --- | --- |
| Màu | COL | chọn hoặc sửa palette, nền, gradient, dark mode |
| Chữ | TYP | chọn font, thang cỡ, độ đậm |
| Bố cục | LAY | dựng trang, section, dashboard, nav, footer, bảng giá |
| Thành phần | CMP | làm card, nút, icon, badge, form |
| Chuyển động | MOT | thêm hover, transition, animation |
| Hình ảnh | IMG | chọn ảnh hero, minh hoạ, mockup |
| Văn bản | COP | viết hoặc sửa copy, CTA, thông báo |
| Mặc định thế hệ hai | GEN2 | sau khi đã bỏ slop cũ, kiểm tra không rơi vào slop mới |
| Tiếng Việt | VIE | mọi trang có nội dung tiếng Việt |

---

## Màu (COL)

### COL-01* Gradient tím
- **Nhận dạng**: `#6366f1 → #a855f7`, `#667eea → #764ba2`, `from-indigo-500 to-purple-500` trên nút, hero, viền, glow.
- **Vì sao lộ**: Màu mặc định của demo Tailwind và kho template. Không ai chọn nó, nó là trạng thái "chưa chọn gì".
- **Thoát**: Một màu nhấn có nguồn gốc: màu thương hiệu, màu gợi ngành, màu chiết từ ảnh chính của trang. Cần gradient thì gradient phải có hướng và có việc làm (chỉ chiều sâu, chỉ trạng thái), không phải decal cho sang.

### COL-02* Chữ gradient
- **Nhận dạng**: Headline lớn dùng `background-clip: text`, màu loang.
- **Vì sao lộ**: Đổi độ đọc và tương phản lấy một hiệu ứng mà trang AI nào cũng dán.
- **Thoát**: Hierarchy bằng cỡ, độ đậm, khoảng trắng. Muốn headline khác thường thì chọn font có dáng hoặc chơi tỉ lệ cỡ, đừng sơn cả câu.

### COL-03* Nền gradient và glow
- **Nhận dạng**: Hero gradient tía và trắng, ba bốn quả cầu mờ pastel lơ lửng (`blur-3xl`, `blur(80px)`).
- **Vì sao lộ**: Thế hệ hai của "AI look", tinh hơn thế hệ đầu nhưng vẫn là mặc định của mọi sản phẩm AI cùng thời.
- **Thoát**: Cần năng lượng thì lấy từ bố cục, cỡ chữ, ảnh thật. Hoặc nền phẳng và để nội dung gánh.

### COL-04* Dark mode ba màu (gợi ý)
- **Nhận dạng**: Nền `slate-950` hoặc `zinc-950`, chữ trắng, một accent xanh dương hoặc tím, cả trang đúng ba màu.
- **Vì sao lộ**: Dark mode mặc định của mọi AI app. Không sai, chỉ là chưa ai chọn.
- **Thoát**: Dark mode nghiêm túc có palette riêng, không phải lật bảng màu sáng: chữ có tông (trắng ngà, xám ấm hay lạnh theo chủ đích), từ hai bậc bề mặt trở lên, accent chỉnh lại độ sáng cho nền tối. Ấm hay lạnh do nội dung quyết.

### COL-05* Bảng semantic mặc định (gợi ý)
- **Nhận dạng**: Info xanh, tip vàng, success xanh lá, error đỏ, luôn là cặp nền `-50` với chữ `-600` của framework, các hộp pastel xếp cạnh nhau.
- **Vì sao lộ**: Bốn màu kẹo không được chỉnh theo bảng màu của trang.
- **Thoát**: Đỏ là lỗi, xanh lá là thành công là quy ước người dùng đã quen, giữ. Chỉnh sắc độ và độ bão hoà cho khớp palette trang. Không phải ghi chú nào cũng cần một hộp màu, nhiều cái chỉ cần một dòng chữ.

### COL-06 Đổi nền mỗi section
- **Nhận dạng**: Trắng, xám, trắng, xám; hoặc mỗi section một màu pastel.
- **Vì sao lộ**: Cách tạo "nhịp" duy nhất mà máy biết, không đòi quyết định nào.
- **Thoát**: Nhịp bằng khoảng cách, đường kẻ, cỡ chữ. Đổi nền hợp lệ khi nội dung đổi chủ đề thật.

---

## Chữ (TYP)

### TYP-01* Inter toàn trang
- **Nhận dạng**: Mọi dòng, mọi cỡ đều Inter hoặc `system-ui`.
- **Vì sao lộ**: Không ai chọn Inter, mọi trang sinh ra đều có nó. Trông an toàn, thật ra là vắng tên.
- **Thoát**: Chọn font như chọn giọng nói: display và body khác vai, hoặc một font xương sống nhưng có dáng riêng. Fallback đúng. Nội dung tiếng Việt: xem VIE-01.

### TYP-02 Font trung tính ở cỡ display
- **Nhận dạng**: Inter hoặc `system-ui` cho headline 6 đến 8rem.
- **Vì sao lộ**: Inter sinh ra cho text UI nhỏ, phẳng và đều. Ở cỡ lớn, headline cần chữ có dáng.
- **Thoát**: Display font có cá tính, serif, hoặc font có cấu trúc đặc trưng. Trang cố ý phẳng và trung tính thì đó phải là lựa chọn có lí do.

### TYP-03 Thang cỡ quá sát
- **Nhận dạng**: 16, 17, 18px giữa các cấp, mọi thứ "cân đối nhẹ nhàng".
- **Vì sao lộ**: Bậc thang sinh ra từ mặc định của generator, không từ quyết định hierarchy.
- **Thoát**: Chọn ratio (1.2, 1.25, 1.333) theo độ ồn ào cần có, và để các bậc đủ khác nhau để thấy ngay cái gì chính.

### TYP-04* Chữ toàn đậm
- **Nhận dạng**: `font-black` hoặc `font-extrabold` ở headline, body cũng đậm.
- **Vì sao lộ**: Model coi đậm là quan trọng rồi áp cho mọi thứ.
- **Thoát**: Độ đậm là công cụ hierarchy, mỗi chỗ nhấn phải nhường chỗ khác. Cả trang đậm thì không còn gì nổi.

### TYP-05* Font mốt thay Inter
- **Nhận dạng**: Poppins, Montserrat, Space Grotesk, DM Sans, Plus Jakarta Sans, Outfit, Sora, Manrope (sans); Playfair Display, Instrument Serif, Fraunces (serif).
- **Vì sao lộ**: Đó là những cái tên đứng đầu danh sách phổ biến. Thay Inter bằng một tên khác lấy từ cùng danh sách thì vẫn chưa chọn gì.
- **Thoát**: Bắt đầu từ nội dung: giọng văn, ngành, độ dài chữ, chất liệu (in, màn hình, bảng điện, giấy). Duyệt theo phân loại thay vì theo độ phổ biến. Phải qua phép thử tiếng Việt (VIE-01). Font này đúng với nội dung thì giữ.

---

## Bố cục (LAY)

### LAY-01* Hero căn giữa (gợi ý)
- **Nhận dạng**: Badge nhỏ trên cùng, headline lớn, một dòng phụ, hai nút (chính và ghost), dòng "Không cần thẻ tín dụng". Tất cả căn giữa, kể cả đoạn văn.
- **Vì sao lộ**: Xương chuẩn của mọi AI landing page. Màu đổi, xương giữ nguyên.
- **Thoát**: Chọn trục từ nội dung: sản phẩm thiên ảnh thì ảnh lớn, thiên tài liệu thì mở bằng văn bản kiểu biên tập, thiên công cụ thì mở bằng chính công cụ. Căn giữa chỉ khi có lí do (một câu tuyên ngôn ngắn). Đoạn văn dài căn trái.

### LAY-02* Ba card đều nhau (gợi ý)
- **Nhận dạng**: Hàng 3 (hoặc 6) card bằng nhau, mỗi card icon, tiêu đề, hai dòng mô tả.
- **Vì sao lộ**: Lưới đồng nhất không buộc phải nghĩ cái nào quan trọng hơn.
- **Thoát**: Tính năng không ngang hàng thật thì cho một hai cái chính to hơn, nén phần còn lại. Hoặc bỏ card: danh sách, bảng, văn xuôi, theo cấu trúc nội dung.

### LAY-03 Công thức trang SaaS
- **Nhận dạng**: Hero, dải logo, ba tính năng, hàng chỉ số, testimonial, giá, FAQ, CTA lặp lại, footer. Mỗi section lặp: heading, dòng phụ, lưới.
- **Vì sao lộ**: Cấu trúc duy nhất model lặp lại được, nội dung không được phép phá dáng.
- **Thoát**: Mỗi section làm một việc riêng (dẫn nhập, bằng chứng, demo, giá) và có hình dạng riêng. Bỏ section nào chưa có nội dung thật để đặt vào. Một cấu trúc dùng cho nhiều section thường nghĩa là nội dung chưa được đọc.

### LAY-04 Dashboard bốn ô KPI
- **Nhận dạng**: Bốn năm ô số lớn bằng nhau ở đầu mọi dashboard.
- **Vì sao lộ**: Chưa ai hỏi số nào quan trọng với người dùng này.
- **Thoát**: Hỏi ai dùng, quyết định nào đến từ số nào. Số chính to, đứng riêng, kèm so sánh (so với gì); số phụ nhỏ hơn, gom lại. Không phải số nào cũng bình đẳng.

### LAY-05 Blog là kho card
- **Nhận dạng**: Lưới card đều: ảnh cover, tag, tiêu đề, thời gian đọc.
- **Vì sao lộ**: Không ai đọc từng bài nên bài nào cũng ngang hàng.
- **Thoát**: Bài chính hoặc bài mới nhất to hơn; danh sách chữ, bảng, dàn biên tập, tuỳ tần suất và loại bài. Ảnh cover chỉ khi mỗi bài có ảnh thật.

### LAY-06 Nav và footer mẫu
- **Nhận dạng**: Nav: logo trái, 4 đến 5 link giữa, "Log in" và nút "Get Started" phải. Footer: 4 cột link, logo, dòng bản quyền.
- **Vì sao lộ**: Nav và footer của template SaaS, không phản chiếu sản phẩm thật.
- **Thoát**: Bớt thay vì thêm: chỉ link nào thật sự tồn tại, CTA đúng hành động thật. Trang năm section không cần đủ năm anchor. Footer phục vụ người lăn xuống để tìm một thứ cụ thể, có thể chỉ một hàng.

### LAY-07 Bento không có trọng tâm
- **Nhận dạng**: Lưới bento nhiều ô khác cỡ, nhưng ô nào cũng icon, tiêu đề, hai dòng chữ, cùng một bo góc.
- **Vì sao lộ**: Khác cỡ để trông có thiết kế, nội dung không đòi cỡ nào.
- **Thoát**: Cỡ ô theo độ quan trọng và loại nội dung: ô lớn chứa demo hoặc ảnh thật, ô nhỏ chứa một con số hay một câu. Không đủ nội dung cho bento thì đừng bento.

### LAY-08* Bảng giá ba bậc, bậc giữa "Phổ biến nhất"
- **Nhận dạng**: Ba cột, cột giữa nổi bật kèm nhãn "Most Popular", danh sách dấu tích dài.
- **Vì sao lộ**: Công thức giá viết ra mà không cần biết sản phẩm bán thế nào.
- **Thoát**: Dựng giá theo cách người mua quyết định: một gói duy nhất, bảng so sánh, tính theo mức dùng, hay "liên hệ". Chỉ nhấn gói nào bạn thật sự khuyên dùng.

### LAY-09* Hàng chỉ số khoe
- **Nhận dạng**: Ba bốn số lớn nhãn nhỏ: "10K+ người dùng", "99.9% uptime", "24/7 hỗ trợ".
- **Vì sao lộ**: Số đẹp, không nguồn, không ngữ cảnh. Thường là bịa.
- **Thoát**: Chỉ dùng số thật, kèm điều nó chứng minh và nguồn. Không có số thật thì bỏ cả hàng.

---

## Thành phần (CMP)

### CMP-01* Icon stroke trong chip pastel
- **Nhận dạng**: Icon Lucide hoặc Heroicons nét mảnh trong vòng tròn hay ô bo nền pastel cạnh mọi tiêu đề phụ.
- **Vì sao lộ**: "Icon là Lucide trong chip màu" là phản xạ, không ai hỏi icon có giúp hiểu không.
- **Thoát**: Icon khi nó thêm thông tin (nhận diện nhanh, chỉ trạng thái). Con số, nhãn chữ hoặc không icon đều được. Một họ icon cho cả trang.

### CMP-02* Emoji làm icon
- **Nhận dạng**: ✨ 🚀 💡 trong nút, tiêu đề, card, toast.
- **Vì sao lộ**: Đường tắt của model khi thiếu ý tưởng hình ảnh. Glyph do hệ điều hành vẽ, mỗi nền tảng một kiểu.
- **Thoát**: Không dùng emoji làm UI, trừ khi chính glyph đó là ngôn ngữ thương hiệu hoặc nội dung mạng xã hội.

### CMP-03* Kính mờ (glassmorphism)
- **Nhận dạng**: `backdrop-blur`, nền mờ, viền trắng mờ trên mọi card.
- **Vì sao lộ**: Dễ sinh, đẹp nhanh, nhưng độ đọc chữ phụ thuộc thứ chạy sau lưng kính. Mọi trang sinh cùng năm đều có.
- **Thoát**: Che phủ mờ chỉ khi phân tầng thật (modal, popover trên nội dung). Card tĩnh trên nền tĩnh không cần kính.

### CMP-04* Glow quanh nút
- **Nhận dạng**: Nút chính có shadow màu (`shadow-indigo-500/30`), kèm hiệu ứng shine chạy qua.
- **Vì sao lộ**: "Nút chính phải nổi" được dịch thành ánh sáng, không thành vị trí.
- **Thoát**: Nút nổi bằng tương phản, vị trí, khoảng trắng. Màu nhấn duy nhất của trang thường đủ việc này.

### CMP-05 Badge và chấm trạng thái trống nghĩa
- **Nhận dạng**: Badge "New", "Beta", "AI-Powered", "v2.0" trên hero; chấm xanh nhấp nháy kèm "Now live".
- **Vì sao lộ**: Có sẵn trong mọi template, không mang thông tin.
- **Thoát**: Giữ khi nó có nghĩa với người xem (giá, điều kiện, trạng thái thật, có nguồn).

### CMP-06* Một bán kính, một bóng cho mọi thứ (gợi ý)
- **Nhận dạng**: `rounded-2xl` và `shadow-lg` ở khắp nơi, nút, input, card, ảnh cùng một độ bo; cùng một bóng xám nhạt dưới mọi card.
- **Vì sao lộ**: Một giá trị mặc định rải đều, bất kể phần tử to nhỏ hay quan trọng thế nào.
- **Thoát**: Một ngôn ngữ hình học có logic: bán kính theo cấp (control nhỏ, bề mặt lớn), bóng chỉ cho thứ nổi thật (menu, modal), còn lại dùng viền hoặc đổi nền.

### CMP-07* Bỏ focus ring (gợi ý)
- **Nhận dạng**: `outline: none` hoặc `outline-none` mà không có kiểu focus thay thế; input chỉ còn placeholder thay cho label.
- **Vì sao lộ**: Vòng focus mặc định bị coi là xấu rồi xoá đi. Người dùng bàn phím mất chỗ đứng.
- **Thoát**: Thiết kế kiểu focus thay thế rõ ràng (`:focus-visible`, tương phản 3:1). Mỗi input có label thật.

---

## Chuyển động (MOT)

### MOT-01* Bóng và transition cho mọi thứ
- **Nhận dạng**: Mọi card `hover:shadow-lg` kèm `transition-all`.
- **Vì sao lộ**: Hover mặc định, tạo cảm giác "tương tác" khi chưa có tương tác thật.
- **Thoát**: Hover phản hồi có nghĩa: gợi ý bấm được, xem trước nội dung. Thay `transition-all` bằng thuộc tính cụ thể.

### MOT-02* Animation vào trang đồng loạt
- **Nhận dạng**: Mọi section `fade-up` khi lăn tới, cùng tốc độ, cùng độ trễ (`data-aos`, `whileInView`).
- **Vì sao lộ**: Mọi thứ cùng trồi lên như nhau, không thứ tự, không trọng tâm.
- **Thoát**: Nội dung vào ngay. Animation chỉ dẫn mắt tới thứ đáng chú ý, hoặc phản hồi một thao tác (mở, đóng, xác nhận). Tôn trọng `prefers-reduced-motion`.

### MOT-03* Mọi chạm đều búng
- **Nhận dạng**: Nút `active:scale-95`, card `hover:-translate-y-1`, thứ gì chạm vào cũng nhún.
- **Vì sao lộ**: Phản hồi duy nhất model biết, rải đều cho mọi element.
- **Thoát**: Phản hồi phân theo loại điều khiển: nút ép xuống, link đổi màu, card gợi mở. Ít loại hơn, mỗi loại làm cho đáng.

### MOT-04* Chuyển động tự chạy
- **Nhận dạng**: `animate-pulse`, `animate-bounce`, quả cầu trôi, shimmer, gradient chạy vô tận, marquee logo.
- **Vì sao lộ**: Chuyển động không ai kích hoạt, chỉ để trang "sống". Nó giành mắt với nội dung.
- **Thoát**: Chỉ giữ chuyển động mang trạng thái thật (đang tải, đang ghi). Phần còn lại tĩnh. Bắt buộc có nhánh `prefers-reduced-motion`.

---

## Hình ảnh (IMG)

### IMG-01 Vật thể 3D lơ lửng
- **Nhận dạng**: Hero có khối 3D bóng bẩy, quả cầu thuỷ tinh, vòng xoay gradient, chất "render sản phẩm" hàng loạt.
- **Vì sao lộ**: Ảnh AI sinh theo cùng một phong cách render. Nó trang trí, không nói gì về sản phẩm.
- **Thoát**: Ảnh hero là chính sản phẩm, ảnh chụp thật, hoặc không ảnh. Cần minh hoạ khái niệm thì chọn một hướng nghệ thuật riêng cho trang.

### IMG-02* Ảnh stock biết ngay là stock
- **Nhận dạng**: Người cười tươi bên laptop, bắt tay trong văn phòng, ai cũng áo trắng; ảnh kéo từ Unsplash, Pexels, `pravatar`, `picsum`.
- **Vì sao lộ**: Không dính gì đến nội dung, chỉ lấp ô "có ảnh".
- **Thoát**: Ảnh thật của sản phẩm, người, dự án. Hoặc bỏ ảnh, dùng chữ và khoảng trắng. Một trang không ảnh mà chắc tay hơn một trang ảnh giấu.

### IMG-03 Minh hoạ đồng loạt
- **Nhận dạng**: Cả trang một kiểu isometric, clay hoặc flat pastel, mỗi section một tranh cùng công thức, nhân vật không mặt.
- **Vì sao lộ**: Một phong cách được nhân bản để "có chất riêng", mà chính sự nhân bản làm nó thành mặc định.
- **Thoát**: Minh hoạ là một quyết định nghệ thuật: phong cách chọn vì nội dung, vẽ cho trang này, dùng đúng chỗ cần chứ không rải khắp trang.

### IMG-04 Mockup giả
- **Nhận dạng**: Khung cửa sổ máy tính với ba chấm đỏ vàng xanh, bên trong là biểu đồ đường mượt đi lên và dữ liệu bịa.
- **Vì sao lộ**: "Ảnh sản phẩm" dựng từ trí tưởng tượng, không phải từ sản phẩm.
- **Thoát**: Ảnh chụp màn hình thật của sản phẩm (có dữ liệu thật hoặc dữ liệu mẫu hợp lí cho đúng ngành). Chưa có sản phẩm thì dùng bố cục chữ, hoặc nói thẳng là bản mô phỏng.

---

## Văn bản (COP)

### COP-01* Giọng quảng cáo
- **Nhận dạng**: "Revolutionize", "Supercharge", "seamless", "Nâng tầm trải nghiệm", "giải pháp toàn diện", "kiến tạo", "đột phá", "đồng hành cùng bạn", "kỷ nguyên số". To tiếng nhưng rỗng.
- **Vì sao lộ**: Văn mặc định khi không ai quyết định giọng nói.
- **Thoát**: Viết như nói với một người: cụ thể, có con số, có động từ hành động. Đọc to lên, ngượng miệng thì viết lại.

### COP-02* CTA chung chung
- **Nhận dạng**: "Learn more", "Get started", "Explore", "Xem thêm", "Tìm hiểu thêm", "Bắt đầu ngay", "Khám phá ngay".
- **Vì sao lộ**: Nhãn mặc định khi chưa nghĩ người dùng sẽ làm gì ở đây.
- **Thoát**: CTA mô tả hành động thật và kết quả: "Dựng trang trong 2 phút", "Xem bảng giá". Một hành động giữ một tên xuyên suốt luồng.

### COP-03* Nội dung placeholder
- **Nhận dạng**: Lorem ipsum, "John Doe", "Feature One", "Acme", "Your company here".
- **Vì sao lộ**: Vỏ không ruột: nội dung thật chưa được viết nên giao diện không có gì để ôm.
- **Thoát**: Viết nội dung thật ngay từ đầu. Không có thì hỏi xin, hoặc tự viết nháp và đánh dấu rõ là nháp.

### COP-04* Bằng chứng xã hội bịa (gợi ý)
- **Nhận dạng**: Ba testimonial năm sao, mỗi cái avatar tròn, tên hư cấu kiểu "Sarah, Founder", lời khen sáo; dải "Được tin dùng bởi" logo giả; case study không số liệu.
- **Vì sao lộ**: Bằng chứng sinh theo công thức, không phải thu thập. Người đọc ngửi ra.
- **Thoát**: Không bịa. Chưa có thì để trống có chủ đích, hoặc dùng loại bằng chứng khác: số liệu thật có nguồn, logo khách hàng thật, demo dùng thử.

### COP-05* "Không phải X, mà là Y" (gợi ý)
- **Nhận dạng**: "It's not a tool. It's a movement.", "Không chỉ là X, mà là Y."
- **Vì sao lộ**: Nhịp văn AI đặc trưng. Đọc vài lần là thấy máy.
- **Thoát**: Nói thẳng Y là gì. Cần so sánh thì so bằng giọng của mình, với chi tiết thật.

### COP-06 Tagline lặp y nguyên
- **Nhận dạng**: Cùng một câu tagline ở nav, hero, footer, meta description.
- **Vì sao lộ**: Một câu được nhân bản cho "đầy đặn", trong khi mỗi vị trí đáng ra có việc riêng.
- **Thoát**: Mỗi vị trí viết đúng nhiệm vụ: hero mở đầu, footer chốt hành động, meta description cho công cụ tìm kiếm. Câu nào không có việc riêng thì bỏ.

### COP-07 Bộ ba khẩu hiệu
- **Nhận dạng**: "Nhanh. Gọn. Mạnh.", "Simple. Fast. Secure.", ba tính từ cộng ba biểu tượng.
- **Vì sao lộ**: Nhịp ba được dùng như khuôn, tính từ nào cũng lắp được vào.
- **Thoát**: Một ý có bằng chứng ("Dựng xong trong 40 giây, đo trên máy 2019") mạnh hơn ba tính từ.

### COP-08* Dấu gạch dài rải khắp copy (gợi ý)
- **Nhận dạng**: Dấu `—` nối vế trong tiêu đề, mô tả, nút, thông báo.
- **Vì sao lộ**: Dấu câu ưa thích của model, dày đặc đến mức thành chữ ký.
- **Thoát**: Dùng dấu phẩy, dấu hai chấm, hoặc tách câu. Giữ gạch dài khi có lí do ngữ pháp thật.

### COP-09* Lỗi và trạng thái trống bằng giọng đáng yêu
- **Nhận dạng**: "Oops!", "Ối!", "Có gì đó không ổn", hình minh hoạ mặt buồn, "Chưa có gì ở đây... yet".
- **Vì sao lộ**: Giả giọng thân thiện thay cho việc nói rõ chuyện gì xảy ra.
- **Thoát**: Lỗi nói chuyện gì xảy ra và cách sửa, không xin lỗi, không mô tả cảm xúc. Trạng thái trống là lời mời hành động: nói việc đầu tiên nên làm.

---

## Mặc định thế hệ hai (GEN2)

Đây là những thứ xuất hiện khi AI được dặn "đừng giống AI". Mỗi cái đều hợp lệ khi bám vào nội dung. Chúng là dấu hiệu khi xuất hiện đồng loạt, bất kể trang nói về cái gì.

### GEN2-01* Kem, serif tương phản cao, đất nung
- **Nhận dạng**: Nền kem (khoảng `#F4F1EA`), serif display tương phản cao, màu nhấn đất nung (khoảng `#D97757`); hoặc caramel amber và stone.
- **Vì sao lộ**: Bản dịch lười nhất của "ấm áp, con người, thủ công". Giờ là mặc định của đám "không giống AI".
- **Thoát**: Ấm lấy từ lời văn, ảnh, chất liệu của nội dung. Nền trung tính hoặc màu có nguồn gốc, màu nhấn chọn từ chính sản phẩm.

### GEN2-02* Đen pha sắc và một accent chói
- **Nhận dạng**: Nền gần đen (`#0B0B0B`, `#111`, `neutral-950`) cùng một accent axit xanh lá hoặc đỏ cam, chữ mono nhỏ.
- **Vì sao lộ**: Cặp "ngầu, kĩ thuật" mà mọi sản phẩm cho dev đều chọn.
- **Thoát**: Đen có chủ đích (ngả ấm hay ngả xanh theo nội dung), palette có nhiều hơn một accent được kỷ luật, hoặc bỏ đen: nền sáng cũng ngầu.

### GEN2-03* Nhãn HOA tracking rộng trên mọi heading
- **Nhận dạng**: Dòng nhỏ `uppercase tracking-widest` nằm trên mỗi heading ("TÍNH NĂNG", "CÁCH HOẠT ĐỘNG").
- **Vì sao lộ**: Chrome của template biên tập, thêm vào bất kể có cần phân loại hay không.
- **Thoát**: Một nhãn chỉ có mặt khi nó mang thông tin (loại, trạng thái, chuyên mục thật). Heading rõ thì không cần nhãn phía trên.

### GEN2-04* Đánh số 01 / 02 / 03 cho thứ không phải trình tự
- **Nhận dạng**: Số `01`, `02`, `03` trước các tính năng, giá trị, nhóm nội dung ngang hàng.
- **Vì sao lộ**: Số thứ tự đóng vai trang trí, trong khi nó khẳng định thứ tự.
- **Thoát**: Đánh số chỉ khi nội dung thật sự là một chuỗi (bước, mốc thời gian).

### GEN2-05 Nhấn một từ trong headline
- **Nhận dạng**: Một từ trong tiêu đề in nghiêng hoặc đổi màu cho "có điểm nhấn".
- **Vì sao lộ**: Thủ pháp nhấn mặc định, cùng một chỗ trên mọi tiêu đề.
- **Thoát**: Nhấn bằng cấu trúc câu, cỡ chữ, ngắt dòng. Có nhấn từ thì từ đó phải là từ mang nghĩa chính của câu.

### GEN2-06* Chrome nhỏ lặp lại (gợi ý)
- **Nhận dạng**: Chuỗi meta nối bằng chấm giữa `A · B · C`; nhãn dạng "TỪ — mảnh"; mũi tên `→` cuối mọi link và nút; mono cho nhãn dữ liệu nhỏ.
- **Vì sao lộ**: Bộ đồ nghề "trông có thiết kế" gắn vào bất kể chủ đề.
- **Thoát**: Mỗi chi tiết nhỏ phải mang thông tin hoặc chỉ hướng. Mũi tên chỉ khi link đi đến nơi khác trang, mono chỉ khi nội dung là mã hoặc dữ liệu.

### GEN2-07 Chất terminal cho sản phẩm không dành cho dev
- **Nhận dạng**: Hero có dòng lệnh `$ npm install`, khung mã, ký tự ASCII, ở trang bán cho người không viết code.
- **Vì sao lộ**: Mượn thẩm mỹ của dev để trông "kĩ thuật".
- **Thoát**: Mượn chất liệu từ chính ngành của người dùng (sổ sách, bản vẽ, thực đơn, lịch).

---

## Tiếng Việt (VIE)

### VIE-01 Font thiếu glyph tiếng Việt
- **Nhận dạng**: Dấu hoặc chữ có dấu rơi sang font khác giữa từ, nét chữ nhảy, đậm nhạt lệch.
- **Vì sao lộ**: Font display đẹp nhưng không hỗ trợ đủ bộ ký tự Việt, trình duyệt thay từng ký tự bằng fallback.
- **Thoát**: Thử mọi font và độ đậm sẽ dùng với chuỗi `Ẩ ễ ỵ ộ Ữ ẳ Ằ ố Ệ` trước khi chốt. Đặt `<html lang="vi">`. Kiểm tra bộ ký tự Việt trong tài liệu của font.

### VIE-02* Line-height thấp, dấu bị cắt (gợi ý)
- **Nhận dạng**: Headline `leading-none` hoặc `line-height` dưới khoảng 1.2; vùng `overflow: hidden` hoặc `background-clip: text` ôm sát chữ; dấu chồng (`Ệ`, `Ẫ`, `Ẩ`) chạm dòng trên.
- **Vì sao lộ**: Thiết kế khuôn theo chữ Latin không dấu. Tiếng Việt cao hơn.
- **Thoát**: Headline từ 1.2 trở lên, thêm padding dọc cho vùng cắt, kiểm tra bằng chuỗi `ỆẪẨ`.

### VIE-03* Tracking âm và HOA dài (gợi ý)
- **Nhận dạng**: `tracking-tighter` hoặc `letter-spacing` âm ở chữ có dấu; `uppercase` cho cả câu.
- **Vì sao lộ**: Chữ khít làm dấu dính vào ký tự bên cạnh, chữ HOA có dấu chồng khó đọc.
- **Thoát**: Tracking bằng 0 hoặc hơi dương cho chữ có dấu. Chữ HOA chỉ cho nhãn ngắn.

### VIE-04 Bố cục đo bằng tiếng Anh
- **Nhận dạng**: Nút, tab, nav, badge, tiêu đề cột bảng vỡ dòng hoặc tràn khi đổi sang tiếng Việt.
- **Vì sao lộ**: Chuỗi Việt thường dài hơn 15 đến 30% so với chuỗi Anh tương đương.
- **Thoát**: Dựng bằng nội dung Việt thật, không bằng lorem tiếng Anh. Dùng `min-width` thay `width` cố định cho nút; kiểm tra ở 375px.

### VIE-05* Xưng hô lẫn lộn, giọng dịch máy (gợi ý)
- **Nhận dạng**: "Quý khách", "bạn", "anh/chị" xuất hiện cùng một trang; câu kiểu "Nhận ưu đãi của bạn", "Bắt đầu ngay bây giờ".
- **Vì sao lộ**: Copy dịch từ khung tiếng Anh, không viết từ giọng tiếng Việt.
- **Thoát**: Chọn một cách xưng hô theo đối tượng và giữ xuyên suốt. Viết tiếng Việt từ đầu, động từ rõ, câu chủ động.

### VIE-06 Định dạng kiểu Mỹ
- **Nhận dạng**: Ngày `12/20/2026`, số `1,234.56`, tiền `$`; đơn vị không hợp với người dùng ở Việt Nam.
- **Vì sao lộ**: Định dạng mặc định của thư viện và dữ liệu mẫu tiếng Anh.
- **Thoát**: Ngày `20/12/2026`, số `1.234.567,89`, tiền `1.200.000 ₫` (ký hiệu sau số). Dùng `Intl.NumberFormat('vi-VN')` và `Intl.DateTimeFormat('vi-VN')` thay vì tự ghép chuỗi.