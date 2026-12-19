# Bảng dấu hiệu AI slop

Bảng tra cứu cho bước "Soi bảng dấu hiệu" trong SKILL.md. Mỗi dấu hiệu gồm: nhận dạng (nhìn thấy gì), vì sao lộ (vì sao nó đọc là máy sinh), cách thoát (hướng đi thay thế — thường hơn một lối).

Xử lí theo nguyên tắc ở SKILL.md: lí do neo được vào nội dung riêng của trang thì giữ, không thì bỏ. Bảng này không phải checklist cấm — nó là bảng soi để phát hiện chỗ mình đang để mặc định quyết định thay mình. Và nhớ: giải pháp mà mười trang khác cũng giải được theo cùng một hướng thì hướng đó đang thành mặc định mới — đổi hướng.

7 nhóm: Màu · Chữ · Bố cục · Thành phần · Chuyển động · Hình ảnh · Văn bản.

## Nhóm màu

### Gradient tím

- **Nhận dạng**: `#6366f1 → #a855f7` hoặc tương tự trên nút, hero, glow; `from-indigo-500 to-purple-500`.
- **Vì sao lộ**: Màu mặc định của Tailwind demo và kho template. Không ai chọn nó — nó là trạng thái "chưa chọn gì".
- **Cách thoát**: Chọn một màu nhấn có nguồn gốc — màu thương hiệu, màu gợi ngành, màu chiết từ ảnh hero. Cần gradient thì gradient phải có hướng và mục đích, không phải decal "cho sang".

### Chữ gradient

- **Nhận dạng**: Tiêu đề lớn `background-clip: text` màu loang.
- **Vì sao lộ**: Đánh đổi độ đọc và tương phản lấy một hiệu ứng mà trang nào có AI cũng dán.
- **Cách thoát**: Hierarchy bằng cỡ, đậm, khoảng trắng. Muốn tiêu đề khác thường: chọn font có dáng, chơi tỉ lệ cỡ lớn, hoặc một từ đổi màu đặc — không phải sơn cả câu.

### Bảng màu "ấm áp thân thiện"

- **Nhận dạng**: amber/stone/orange trên nền be, mọi "sản phẩm con người" đều tông này.
- **Vì sao lộ**: Bản dịch lười nhất của "ấm áp": đổ caramel lên mọi thứ.
- **Cách thoát**: Sự ấm đến từ lời văn và nội dung. Nền trung tính + một màu ấm có chừng mực, hoặc lấy ấm từ chính chất liệu nội dung (ảnh, sản phẩm).

### Bảng semantic mặc định

- **Nhận dạng**: info xanh, tip vàng, success xanh lá, error đỏ — luôn là cặp `-50` nền + `-600` chữ của framework, bốn hộp pastel đều nhau xếp cạnh nhau.
- **Vì sao lộ**: Bốn màu kẹo không chỉnh tông theo bảng màu trang, mỗi hộp một màu róc rách, không ai trộn chúng ra theo brand.
- **Cách thoát**: Đỏ = lỗi, xanh = thành công là quy ước người dùng — giữ quy ước, nhưng chỉnh độ bão hòa, sắc độ cho khớp bảng màu của trang. Và không phải mọi note đều cần hộp màu riêng: nhiều thứ chỉ cần một dòng chữ.

### Nền gradient trang + glow

- **Nhận dạng**: Hero gradient tía/trắng dưới chân, ba bốn quả cầu mờ màu pastel lơ lửng.
- **Vì sao lộ**: Đây là "AI-look" thế hệ mới, tinh hơn thế hệ một nhưng vẫn là mặc định — mọi sản phẩm AI 2025 đều dáng này.
- **Cách thoát**: Nếu nền cần năng lượng, tạo nó bằng bố cục và chữ — không phải bằng ánh sáng giả. Hoặc chấp nhận nền phẳng và để nội dung gánh.

### Dark mode ba màu

- **Nhận dạng**: Nền slate-950, chữ trắng, một accent xanh dương/tím, toàn trang chỉ ba màu.
- **Vì sao lộ**: Dark mode mặc định của mọi AI app. Nó không sai, chỉ là không có ai chọn nó.
- **Cách thoát**: Dark mode nghiêm túc cần palette riêng, không phải lật bảng màu sáng: màu chữ có tone (trắng ngà, xám ấm/lạnh theo chủ đích), nhiều hơn một bậc bề mặt. Hướng ấm hay lạnh là quyết định của nội dung.

### Đổi màu nền mỗi section

- **Nhận dạng**: Mỗi section một màu nền khác nhau (xám, trắng, xám, trắng) hoặc mỗi section một màu pastel khác nhau.
- **Vì sao lộ**: Cách tạo "nhịp điệu" duy nhất mà máy biết, không cần quyết định gì.
- **Cách thoát**: Nhịp bằng khoảng cách, đường kẻ, cỡ chữ. Nền đổi màu là một vũ khí hợp lệ khi nội dung thật sự đổi chủ đề — dùng cả trang chỉ để "cho có nhịp" là lạm dụng.

## Nhóm chữ

### Inter toàn trang

- **Nhận dạng**: Mọi dòng, mọi cỡ đều Inter hoặc system-ui, font mặc định của AI.
- **Vì sao lộ**: Không ai chọn Inter; mọi trang sinh ra đều có nó. Trông "an toàn" thực ra là vắng tên.
- **Cách thoát**: Chọn font như chọn giọng nói: display + body khác vai, hoặc một font xương sống nhưng có dáng riêng. Kèm fallback đúng. Nội dung tiếng Việt thì kiểm tra glyph tiếng Việt trước khi chọn.

### Inter ở cỡ display

- **Nhận dạng**: Inter/system-ui cho headline cỡ 6-8rem.
- **Vì sao lộ**: Inter sinh ra cho UI text nhỏ, phẳng và đều ở cỡ lớn — headline cần chữ có dáng, không phải chữ có chức năng.
- **Cách thoát**: Display font có cá tính, serif, hoặc font có cấu trúc đặc trưng. Nếu thân phận trang là "phẳng, đều, trung tính" thì cũng nên là một lựa chọn, không phải mặc định.

### Cỡ chữ đều nhau

- **Nhận dạng**: Cỡ chữ giữa các cấp quá gần nhau (16/17/18px), mọi thứ "cân đối nhẹ nhàng".
- **Vì sao lộ**: Bậc thang sinh ra từ nút mặc định của generator, không từ quyết định hierarchy.
- **Cách thoát**: Chọn ratio (1.2/1.25/1.333) theo độ "ồn ào" cần thiết, và giữa bậc phải đủ khác biệt để thấy ngay ai là chính.

### Chữ toàn đậm

- **Nhận dạng**: Tiêu đề đậm nhất có thể (font-black), body cũng đậm, toàn trang gào.
- **Vì sao lộ**: Model mặc định "đậm = quan trọng", áp cho mọi thứ.
- **Cách thoát**: Weight là công cụ hierarchy: một điểm đậm tối đa, những chỗ khác nhường. Cả trang đậm thì không còn gì nổi.

## Nhóm bố cục

### Hero căn giữa

- **Nhận dạng**: Badge nhỏ phía trên, headline lớn, sub một dòng, hai nút (chính + ghost), thường kèm "Không cần thẻ tín dụng".
- **Vì sao lộ**: Xương chuẩn của mọi AI landing page. Màu đổi, xương không đổi.
- **Cách thoát**: Chọn trục bố cục từ nội dung: sản phẩm camera-first thì ảnh lớn, tài liệu-first thì dẫn nhập văn bản kiểu editorial, tool-first thì mở màn bằng chính tool. Căn giữa chỉ khi có lí do thực sự.

### Ba card đều nhau

- **Nhận dạng**: Hàng tính năng là 3 (hoặc 6) card bằng nhau, icon + tiêu đề + 2 dòng mô tả.
- **Vì sao lộ**: Grid đồng nhất không yêu cầu suy nghĩ về độ quan trọng.
- **Cách thoát**: Tính năng không ngang hàng thật — chọn 1-2 cái chính làm to/nổi, phần còn lại nén lại. Hoặc bỏ card: danh sách, bảng, prose — theo cấu trúc nội dung thật.

### Section đều tăm tắp

- **Nhận dạng**: Mỗi section: heading + sub + lưới card, lặp nguyên công thức tới hết trang.
- **Vì sao lộ**: Cấu trúc duy nhất mà model lặp lại được, nội dung không được phép phá dáng.
- **Cách thoát**: Mỗi section nên có cấu trúc riêng phục vụ chức năng riêng: dẫn nhập, bằng chứng, demo, giá. Dùng lại đúng một cấu trúc nhiều lần là dấu hiệu nội dung chưa được đọc.

### Dashboard 4 KPI card

- **Nhận dạng**: 4-5 ô số to đều nhau trên cùng một hàng, mọi dashboard đều mở màn như vậy.
- **Vì sao lộ**: Mặc định dashboard của AI, không ai hỏi số nào quan trọng với người dùng này.
- **Cách thoát**: Hỏi: ai dùng dashboard này, quyết định nào sẽ được đưa ra từ số nào. Số chính to hơn, đứng riêng; số phụ nhỏ hơn, gom lại. Không phải mọi số sinh ra đều bình đẳng.

### Blog dạng kho card

- **Nhận dạng**: Blog index là lưới card đều nhau, mỗi card có ảnh cover + tag + tiêu đề + thời gian đọc.
- **Vì sao lộ**: Không ai đọc vị nội dung từng bài, nên mọi bài ngang hàng trong lưới.
- **Cách thoát**: Bài mới nhất có thể to hơn, nổi hơn; list, bảng, hoặc dàn editorial — tùy tần suất và đặc điểm nội dung.

### Footer bốn cột

- **Nhận dạng**: Footer chuẩn 4 cột link + logo + dòng bản quyền.
- **Vì sao lộ**: Footer không ai nghĩ, chỉ điền vào.
- **Cách thoát**: Footer phục vụ điều hướng thật: vài link quan trọng nhất, social nếu thật, dòng chữ nhỏ. Có thể chỉ một hàng. Người dùng lăn tới footer là đang tìm gì?

### Nav bar "Log in / Get Started"

- **Nhận dạng**: Nav: logo trái, 4-5 link giữa, "Log in" + nút "Get Started" phải. Nút CTA luôn gradient.
- **Vì sao lộ**: Nav mặc định của SaaS template, không phản chiếu sản phẩm thật.
- **Cách thoát**: Xóa bớt thay vì thêm: link thật sự tồn tại, CTA đúng hành động thật. Trang 5 section thì không cần anchor link đủ 5.

## Nhóm thành phần

### Icon stroke mảnh tròn trịa

- **Nhận dạng**: Icon Lucide/Heroicons stroke mảnh trong vòng tròn pastel ở mọi tiêu đề phụ.
- **Vì sao lộ**: Mặc định "icon = Lucide trong chip màu", không ai hỏi icon có giúp hiểu không.
- **Cách thoát**: Icon chỉ khi thêm thông tin. Chỉ số, con số, hoặc không icon cũng được. Cùng một họ icon toàn trang.

### Emoji làm icon

- **Nhận dạng**: ✨🚀💡 trong nút, tiêu đề, card, toast.
- **Vì sao lộ**: Emoji là đường tắt của model khi thiếu ý tưởng hình ảnh, vẽ bằng glyph có sẵn của hệ điều hành, mỗi nền tảng mỗi kiểu.
- **Cách thoát**: Không dùng emoji làm UI — trừ khi glyph đó là ngôn ngữ thương hiệu thật. Nội dung mạng xã hội thì tùy nền tảng.

### Card kính mờ (glassmorphism)

- **Nhận dạng**: `backdrop-blur` + nền mờ + viền trắng mờ, mọi card đều "thủy tinh".
- **Vì sao lộ**: Hiệu ứng đẹp mắt dễ sinh, nhưng nền phía sau blur không kiểm soát nổi — độ đọc chữ phụ thuộc vào thứ chạy sau lưng kính, và mọi trang sinh năm nay đều có nó.
- **Cách thoát**: Che phủ mờ chỉ khi phân tầng thật (modal, popover trên nội dung). Card tĩnh trên nền tĩnh không cần kính.

### Glow nút CTA

- **Nhận dạng**: Nút chính có glow màu (shadow màu), thường gradient tím, kèm hiệu ứng "shine" chạy qua.
- **Vì sao lộ**: "Nút chính phải nổi" được dịch thành ánh sáng, không phải vị trí.
- **Cách thoát**: Nút nổi bằng contrast + vị trí + khoảng trắng. Màu nhấn duy nhất của trang thường đủ việc này.

### Badge trống nghĩa

- **Nhận dạng**: Badge "New", "Beta", "AI-Powered", "v2.0" lơ lửng trên hero.
- **Vì sao lộ**: Badge mặc định trong mọi template, không mang thông tin.
- **Cách thoát**: Chỉ giữ badge khi nó có nghĩa với người xem (giá, điều kiện, trạng thái thật).

## Nhóm chuyển động

### Đổ bóng + transition mọi thứ

- **Nhận dạng**: Mọi card `hover:shadow-lg` + `transition-all`, mọi thứ đều động.
- **Vì sao lộ**: Hover effect mặc định, tạo cảm giác "tương tác" mà không có tương tác thật.
- **Cách thoát**: Hover phải phản hồi có ý nghĩa: gợi ý bấm được, preview nội dung. `transition-all` đổi thành thuộc tính cụ thể.

### Animation vào trang

- **Nhận dạng**: Mọi section `fade-up` khi lăn tới, cùng tốc độ, cùng độ trễ.
- **Vì sao lộ**: Hiệu ứng chào sân mặc định — mọi thứ cùng trồi lên như nhau, không thứ tự, không trọng tâm.
- **Cách thoát**: Vào trang thì vào ngay, có thứ tự ưu tiên. Animation nên dẫn mắt, không phải trang trí. Tôn trọng reduced-motion.

### Mọi click đều búng lên

- **Nhận dạng**: Nút `active:scale-95`, card `hover:-translate-y-1`, mọi thứ chạm vào là nhún nhảy.
- **Vì sao lộ**: Phản hồi mặc định duy nhất mà model biết, rải đều cho mọi element.
- **Cách thoát**: Phản hồi chạm nên phân biệt được loại điều khiển: nút thì ép xuống, link thì đổi màu, card thì gợi mở. Chọn ít loại hơn, làm chúng đắt giá.

## Nhóm hình ảnh

### Vật thể 3D bay lơ lửng

- **Nhận dạng**: Hero có khối 3D bóng bẩy, quả cầu thuỷ tinh, vòng xoay gradient, chất "Apple product render" sinh hàng loạt.
- **Vì sao lộ**: Ảnh AI sinh theo cùng một phong cách render, hiện diện trong mọi landing page AI 2025; nó trang trí, không nói gì về sản phẩm.
- **Cách thoát**: Ảnh hero nên là chính sản phẩm, screenshot thật, ảnh chụp thật, hoặc không ảnh. Minh hoạ khái niệm thì chọn một hướng nghệ thuật riêng của trang.

### Ảnh stock biết ngay là stock

- **Nhận dạng**: Người cài đặt bàn làm việc cười tươi, bắt tay trong văn phòng, ai cũng mặc áo trắng.
- **Vì sao lộ**: Ảnh stock không dính dáng gì đến nội dung, chỉ để lấp ô "có ảnh".
- **Cách thoát**: Ảnh thật của sản phẩm/người/dự án, hoặc bỏ ảnh dùng typography + khoảng trắng. Một trang không ảnh mà chắc tay hơn một trang ảnh giấu.

### Minh hoạ đồng loạt

- **Nhận dạng**: Cả trang một kiểu minh hoạ isometric/clay/flat pastel, mọi section một tranh cùng công thức, nhân vật thì không có mặt.
- **Vì sao lộ**: Một phong cách minh hoạ được nhân bản để "có chất riêng", nhưng chính sự nhân bản làm nó thành mặc định.
- **Cách thoát**: Minh hoạ cũng là một quyết định nghệ thuật: một phong cách được chọn vì nội dung, vẽ cho trang này, dùng đúng chỗ cần — không phải decal rải khắp trang.

## Nhóm văn bản

### Copy giọng quảng cáo

- **Nhận dạng**: "Revolutionize", "Supercharge", "Trong kỷ nguyên số hóa", "Ra mắt phiên bản..." — từ ngữ to nhưng rỗng.
- **Vì sao lộ**: Prose mặc định khi không ai quyết định giọng nói.
- **Cách thoát**: Viết như nói với một người: cụ thể, có con số, có động từ hành động. Test: đọc to — ngượng miệng thì viết lại.

### CTA chung chung

- **Nhận dạng**: "Learn more", "Get started", "Explore", "Xem thêm", "Tìm hiểu thêm" — không nói sẽ làm gì.
- **Vì sao lộ**: Nhãn mặc định khi chưa nghĩ người dùng sẽ làm gì ở trang này.
- **Cách thoát**: CTA mô tả hành động thật: "Dựng trang trong 2 phút", "Xem bảng giá". Động từ cụ thể, kết quả cụ thể.

### Nội dung lorem/placeholder

- **Nhận dạng**: Lorem ipsum, "John Doe", "Feature One/Two/Three", ảnh placekitten/placeholder.
- **Vì sao lộ**: Vỏ không ruột — nội dung thật chưa được viết, giao diện không có gì để ôm.
- **Cách thoát**: Viết nội dung thật ngay từ đầu. Không có thì hỏi xin hoặc tự viết nháp đánh dấu rõ là nháp.

### Bằng chứng xã hội bịa

- **Nhận dạng**: 3 testimonial 5 sao, mỗi cái avatar tròn + tên hư cấu kiểu "Sarah (Founder)" + quote khen sáo rỗng; case study không số liệu.
- **Vì sao lộ**: Chứng cứ xã hội được sinh ra theo công thức, không phải thu thập; người đọc ngửi ra ngay.
- **Cách thoát**: Không bịa. Chưa có thì để trống có chủ đích hoặc thay bằng dạng bằng chứng khác — số liệu, logo khách hàng, demo dùng thử.

### Kiểu câu "It's not X. It's Y"

- **Nhận dạng**: "It's not a tool. It's a movement.", "Không chỉ là X — là Y."
- **Vì sao lộ**: Nhịp văn AI đặc trưng, đọc nhiều lần sẽ thấy máy.
- **Cách thoát**: Nói thẳng. Nếu so sánh có giá trị thì nói bằng giọng mình.

### Tagline lặp y nguyên mọi nơi

- **Nhận dạng**: Cùng một câu tagline xuất hiện y nguyên ở nav, hero, footer, meta description.
- **Vì sao lộ**: Một câu chữ được nhân bản để "đầy đặn", mỗi vị trí lẽ ra có việc riêng.
- **Cách thoát**: Mỗi vị trí viết đúng nhiệm vụ của nó: hero nói lời mở đầu, footer chốt hành động, meta description cho công cụ tìm kiếm. Câu nào không có việc riêng thì bỏ.
