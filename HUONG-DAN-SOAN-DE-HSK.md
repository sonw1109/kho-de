# Hướng dẫn soạn đề tiếng Trung (HSK) bằng ChatGPT (hoặc AI bất kỳ) và đăng lên kho

Ai cũng soạn được đề HSK cho mọi người cùng làm — **không cần key AI, không cần tài khoản GitHub, không cần biết code**.
Đề tiếng Anh xem trang: **[HUONG-DAN-SOAN-DE.md](HUONG-DAN-SOAN-DE.md)**.

**Mục lục**
1. [Tổng quan: 5 bước](#1-tổng-quan-5-bước)
2. [Bậc HSK](#2-bậc-hsk)
3. [Câu lệnh mẫu (copy là dùng)](#3-câu-lệnh-mẫu-copy-là-dùng)
4. [Soát và sửa đề bằng AI](#4-soát-và-sửa-đề-bằng-ai)
5. [Lưu đề thành file](#5-lưu-đề-thành-file-md--txt)
6. [Đăng lên kho từ app](#6-đăng-lên-kho-từ-app)
7. [Quy tắc định dạng](#7-quy-tắc-định-dạng-tự-sửa-tay)
8. [Lỗi thường gặp](#8-lỗi-thường-gặp)
9. [Hỏi đáp](#9-hỏi-đáp)

---

## 1. Tổng quan: 5 bước

| Bước | Làm gì | Ở đâu |
|---|---|---|
| 1 | Chọn **câu lệnh mẫu** ở mục 3 theo bậc HSK, sửa phần `[ngoặc vuông]` | trang này |
| 2 | Dán vào **ChatGPT** (chatgpt.com hoặc app). Gemini, Claude, **DeepSeek**, **Kimi**, **Qwen** (AI Trung Quốc, viết tiếng Trung rất tốt) đều được | AI |
| 3 | Dán **câu lệnh soát đề** (mục 4) để AI kiểm tra đáp án và độ khó theo bậc HSK | AI |
| 4 | **Lưu đề thành file** `.md` / `.txt`, mã hoá **UTF-8** (mục 5) | máy của bạn |
| 5 | App Project X → **Làm đề** → chọn **Tiếng Trung** → **02 · Đăng đề lên kho** → **Chọn file đề** → **Làm thử** → **Đăng lên kho chung** | app |

Sau khi đăng, **khoảng 15–30 phút** đề lên kho. Mọi người bấm **Lấy đề** là có; đề nằm ở phía **Tiếng Trung**,
mục **Đề đã lưu**, tự xếp theo **HSK 1 → HSK 6, HSK 7–9**.

> **Bắt buộc** có dòng `ngôn ngữ: Trung` và `trình độ: HSK …` — thiếu thì app đoán ngôn ngữ theo chữ Hán và
> xếp đề vào nhóm "Độ khó khác".
> Cần tài khoản trong app để đăng. Mỗi người tối đa **5 đề mỗi ngày**; đề cần **ít nhất 3 câu trắc nghiệm**.

---

## 2. Bậc HSK

App dùng thang **HSK 3.0** (9 bậc, bậc 7–9 gộp một nhóm):

| Bậc | Mức | Từ vựng cần biết | Gợi ý độ dài bài đọc | Ví dụ chủ đề |
|---|---|---|---|---|
| HSK 1 | Nhập môn | ~500 | 30–50 chữ | chào hỏi, số đếm, gia đình |
| HSK 2 | Sơ cấp | ~1.270 | 50–80 chữ | mua sắm, thời tiết, gọi món |
| HSK 3 | Tiền trung cấp | ~2.250 | 100–150 chữ | hẹn bạn, du lịch, học tập |
| HSK 4 | Trung cấp | ~3.250 | 150–200 chữ | công việc, sức khoẻ, phỏng vấn |
| HSK 5 | Trung cao cấp | ~4.300 | 250–350 chữ | xã hội, môi trường, công nghệ |
| HSK 6 | Cao cấp | ~5.450 | 350–450 chữ | kinh tế, văn hoá, nghị luận |
| HSK 7–9 | Thành thạo | ~11.000 | 450+ chữ | học thuật, chuyên ngành |

---

## 3. Câu lệnh mẫu (copy là dùng)

Copy **toàn bộ** khung (kể cả "ĐỊNH DẠNG MẪU" ở cuối), sửa phần `[ngoặc vuông]`, dán vào AI.

### 3.1 HSK 1–2 (người mới học)

```text
Bạn là giáo viên tiếng Trung cho người Việt mới học. Hãy viết MỘT đề luyện HSK sơ cấp theo ĐÚNG định dạng mẫu ở cuối.

YÊU CẦU ĐỀ:
- Bậc: [HSK 2]   (HSK 1 hoặc HSK 2)
- Chủ đề: [đi mua sắm / gia đình / thời tiết / gọi món / hỏi đường]
- Thời gian: 12 phút.
- ## Nghe: hội thoại 5–6 lượt, câu ngắn (≤ 12 chữ), 3 câu hỏi.
- ## Đọc: đoạn văn 50–80 chữ Hán, 3 câu hỏi.
- ## Từ & ngữ pháp: 5 câu (nghĩa của từ, lượng từ 个/本/件/杯…, 吗/呢, 太……了, 还是/或者, 比).
- ## Viết: viết 2–3 câu đơn giản. ## Nói: nói 20–30 giây.
- Giải thích tiếng Việt có kèm pinyin cho từ khoá.
- Chỉ dùng từ vựng và ngữ pháp trong phạm vi bậc đã chọn (có thể dùng ít từ của bậc ngay dưới).
- Phương án sai phải hợp lý; đáp án đúng nằm ở vị trí khác nhau giữa các câu.
- Kiểm tra lại TỪNG đáp án đúng trước khi trả lời.

QUY TẮC ĐỊNH DẠNG (bắt buộc làm đúng):
- Dòng đầu: "# Tên đề tiếng Việt (tên tiếng Trung)". Ngay sau đó các dòng:
  "ngôn ngữ: Trung", "trình độ: HSK 3" (HSK 1…HSK 9), "thời gian: 18" (phút), "chủ đề: shopping",
  "mô tả: một câu tiếng Việt".
- Mỗi phần bắt đầu bằng dòng "## " và tên phần bắt đầu bằng Nghe / Đọc / Từ & ngữ pháp / Viết / Nói.
- Phần Nghe: mỗi lời thoại MỘT dòng dạng "Tên：câu nói" (chữ Hán giản thể, không pinyin).
- Phần ĐẦU TIÊN là "## Nghe: Nhìn tranh" (giống HSK phần nghe nhìn tranh): dòng "Vẽ ảnh: <mô tả bằng TIẾNG ANH,
  1–2 câu, một bức ảnh đơn giản: người / đồ vật / hành động>", rồi 1 dòng "旁白：<một câu tiếng Trung ngắn>",
  rồi câu hỏi "? 这句话和图片一致吗？" với 2 phương án "对" và "错" (câu nói khớp ảnh thì "对" đúng).
  Có thể lặp lại 2–3 nhóm như vậy, mỗi nhóm một "## Nghe: Nhìn tranh" riêng.
- Câu hỏi: dòng bắt đầu bằng "? ", ngay dưới là 4 phương án, mỗi dòng bắt đầu bằng "- " (sai) hoặc "+ " (đúng),
  ĐÚNG MỘT dấu "+" mỗi câu, rồi dòng "= " giải thích bằng tiếng Việt (có thể kèm pinyin).
- Phần Viết / Nói: các dòng "Đề:" (tiếng Việt), "Mẫu:" (chữ Hán), "Gợi ý:" (cụm từ, cách nhau bằng dấu |).
- Câu hỏi, phương án, bài nghe, bài đọc: chữ Hán GIẢN THỂ. Tên đề, mô tả, đề bài Viết/Nói, giải thích: tiếng Việt.
- Không in đậm (**), không đánh số câu, không bảng, không emoji, không pinyin trong bài nghe / bài đọc.
- CHỈ trả về nội dung đề (bắt đầu bằng dòng "# "), không lời chào, không giải thích, không bọc trong ```.

ĐỊNH DẠNG MẪU (một đề HSK 2):
# Đi mua sắm (买东西)
ngôn ngữ: Trung
trình độ: HSK 2
thời gian: 15
chủ đề: shopping
mô tả: Hỏi giá, mặc cả và trả tiền khi đi mua quần áo.

## Nghe: Nhìn tranh
Vẽ ảnh: A young man is drinking a cup of tea at a small table.
旁白：他在喝茶。

? 这句话和图片一致吗？
+ 对
- 错
= Ảnh: một chàng trai đang uống trà → "他在喝茶" (anh ấy đang uống trà) khớp.

## Nghe: Ở cửa hàng quần áo
售货员：你好，你想买什么？
小明：我想买一件衣服。这件红色的多少钱？
售货员：这件两百块。
小明：太贵了，便宜一点儿吧。
售货员：一百八十块，怎么样？
小明：好，我买了。可以刷卡吗？
售货员：可以。

? 小明想买什么？
- 鞋
+ 衣服
- 书
- 水果
= Tiểu Minh nói "我想买一件衣服" (Tôi muốn mua một bộ quần áo).

? 这件衣服最后多少钱？
- 两百块
+ 一百八十块
- 一百块
- 八十块
= Người bán giảm giá: "一百八十块，怎么样？" và Tiểu Minh đồng ý mua.

? 小明怎么付钱？
+ 刷卡
- 用现金
- 用手机
- 没有买
= "可以刷卡吗？" — "可以。" → trả bằng thẻ.

## Đọc: Ngày thứ Bảy
今天是星期六，天气很好。我和妈妈去商店买东西。妈妈买了很多水果，我买了一本书和一支笔。我们中午在饭馆吃饭，下午三点回家。

? 今天星期几？
+ 星期六
- 星期天
- 星期一
- 星期五
= Câu đầu: "今天是星期六".

? "我"买了什么？
- 很多水果
+ 一本书和一支笔
- 一件衣服
- 一个手机
= "我买了一本书和一支笔" — hoa quả là mẹ mua.

? 他们几点回家？
- 中午
- 下午两点
+ 下午三点
- 晚上
= "下午三点回家".

## Từ & ngữ pháp
? 这件衣服____贵了！
+ 太
- 很
- 非常
- 真
= Cấu trúc "太……了" (quá…): 太贵了 = đắt quá.

? 你喝茶____喝咖啡？
+ 还是
- 或者
- 和
- 也
= Câu hỏi lựa chọn dùng "还是"; "或者" dùng trong câu trần thuật.

? 他比我____三岁。
+ 大
- 多
- 高
- 长
= So sánh tuổi: A 比 B 大 + số tuổi (anh ấy hơn tôi ba tuổi).

? "便宜" nghĩa là gì?
+ rẻ
- đắt
- đẹp
- mới
= 便宜 (piányi) = rẻ; 贵 (guì) = đắt.

? 我____从越南来的。
+ 是
- 在
- 有
- 去
= Cấu trúc "是……的" nhấn mạnh nơi chốn/thời gian: 我是从越南来的.

## Viết: Kể chuyện đi mua sắm
Đề: Viết 3–4 câu bằng chữ Hán kể cuối tuần trước bạn đã mua gì, giá bao nhiêu, bạn có thích không.
Mẫu: 上个周末我去商店买东西了。我买了一件蓝色的衣服，一百块。这件衣服很漂亮，我很喜欢。
Gợi ý: 我买了…… | ……多少钱？ | 太贵了 | 便宜一点儿 | 我很喜欢

## Nói: Mặc cả ở cửa hàng
Đề: Bạn đang ở cửa hàng: hỏi giá một món đồ, mặc cả rồi mua (khoảng 30 giây).
Mẫu: 你好，这个多少钱？……太贵了，可以便宜一点儿吗？……好，我买两个。可以刷卡吗？
Gợi ý: 这个多少钱？ | 便宜一点儿吧 | 我要这个 | 可以刷卡吗？
```

### 3.2 HSK 3–4 (trung cấp, khuyên dùng)

```text
Bạn là giáo viên luyện thi HSK. Hãy viết MỘT đề luyện HSK trung cấp theo ĐÚNG định dạng mẫu ở cuối.

YÊU CẦU ĐỀ:
- Bậc: [HSK 3]   (HSK 3 hoặc HSK 4)
- Chủ đề: [thuê nhà / đi khám bệnh / du lịch / công việc văn phòng / học tập]
- Thời gian: 20 phút.
- ## Nghe: hội thoại 6–8 lượt, 3 câu hỏi.
- ## Đọc: đoạn văn 120–200 chữ Hán, 3 câu hỏi (ý chính, chi tiết, suy luận).
- ## Từ & ngữ pháp: 5 câu điền vào chỗ trống "____" (把/被, 得/的/地, bổ ngữ kết quả/xu hướng,
  cặp từ nối 虽然……但是/因为……所以/只要……就/不仅……而且, phó từ 已经/还/就/才).
- ## Viết: viết 5–8 câu (HSK 3) hoặc 80–100 chữ (HSK 4). ## Nói: nói 45–60 giây.
- Chỉ dùng từ vựng và ngữ pháp trong phạm vi bậc đã chọn (có thể dùng ít từ của bậc ngay dưới).
- Phương án sai phải hợp lý; đáp án đúng nằm ở vị trí khác nhau giữa các câu.
- Kiểm tra lại TỪNG đáp án đúng trước khi trả lời.

QUY TẮC ĐỊNH DẠNG (bắt buộc làm đúng):
- Dòng đầu: "# Tên đề tiếng Việt (tên tiếng Trung)". Ngay sau đó các dòng:
  "ngôn ngữ: Trung", "trình độ: HSK 3" (HSK 1…HSK 9), "thời gian: 18" (phút), "chủ đề: shopping",
  "mô tả: một câu tiếng Việt".
- Mỗi phần bắt đầu bằng dòng "## " và tên phần bắt đầu bằng Nghe / Đọc / Từ & ngữ pháp / Viết / Nói.
- Phần Nghe: mỗi lời thoại MỘT dòng dạng "Tên：câu nói" (chữ Hán giản thể, không pinyin).
- Phần ĐẦU TIÊN là "## Nghe: Nhìn tranh" (giống HSK phần nghe nhìn tranh): dòng "Vẽ ảnh: <mô tả bằng TIẾNG ANH,
  1–2 câu, một bức ảnh đơn giản: người / đồ vật / hành động>", rồi 1 dòng "旁白：<một câu tiếng Trung ngắn>",
  rồi câu hỏi "? 这句话和图片一致吗？" với 2 phương án "对" và "错" (câu nói khớp ảnh thì "对" đúng).
  Có thể lặp lại 2–3 nhóm như vậy, mỗi nhóm một "## Nghe: Nhìn tranh" riêng.
- Câu hỏi: dòng bắt đầu bằng "? ", ngay dưới là 4 phương án, mỗi dòng bắt đầu bằng "- " (sai) hoặc "+ " (đúng),
  ĐÚNG MỘT dấu "+" mỗi câu, rồi dòng "= " giải thích bằng tiếng Việt (có thể kèm pinyin).
- Phần Viết / Nói: các dòng "Đề:" (tiếng Việt), "Mẫu:" (chữ Hán), "Gợi ý:" (cụm từ, cách nhau bằng dấu |).
- Câu hỏi, phương án, bài nghe, bài đọc: chữ Hán GIẢN THỂ. Tên đề, mô tả, đề bài Viết/Nói, giải thích: tiếng Việt.
- Không in đậm (**), không đánh số câu, không bảng, không emoji, không pinyin trong bài nghe / bài đọc.
- CHỈ trả về nội dung đề (bắt đầu bằng dòng "# "), không lời chào, không giải thích, không bọc trong ```.

ĐỊNH DẠNG MẪU (một đề HSK 2):
# Đi mua sắm (买东西)
ngôn ngữ: Trung
trình độ: HSK 2
thời gian: 15
chủ đề: shopping
mô tả: Hỏi giá, mặc cả và trả tiền khi đi mua quần áo.

## Nghe: Nhìn tranh
Vẽ ảnh: A young man is drinking a cup of tea at a small table.
旁白：他在喝茶。

? 这句话和图片一致吗？
+ 对
- 错
= Ảnh: một chàng trai đang uống trà → "他在喝茶" (anh ấy đang uống trà) khớp.

## Nghe: Ở cửa hàng quần áo
售货员：你好，你想买什么？
小明：我想买一件衣服。这件红色的多少钱？
售货员：这件两百块。
小明：太贵了，便宜一点儿吧。
售货员：一百八十块，怎么样？
小明：好，我买了。可以刷卡吗？
售货员：可以。

? 小明想买什么？
- 鞋
+ 衣服
- 书
- 水果
= Tiểu Minh nói "我想买一件衣服" (Tôi muốn mua một bộ quần áo).

? 这件衣服最后多少钱？
- 两百块
+ 一百八十块
- 一百块
- 八十块
= Người bán giảm giá: "一百八十块，怎么样？" và Tiểu Minh đồng ý mua.

? 小明怎么付钱？
+ 刷卡
- 用现金
- 用手机
- 没有买
= "可以刷卡吗？" — "可以。" → trả bằng thẻ.

## Đọc: Ngày thứ Bảy
今天是星期六，天气很好。我和妈妈去商店买东西。妈妈买了很多水果，我买了一本书和一支笔。我们中午在饭馆吃饭，下午三点回家。

? 今天星期几？
+ 星期六
- 星期天
- 星期一
- 星期五
= Câu đầu: "今天是星期六".

? "我"买了什么？
- 很多水果
+ 一本书和一支笔
- 一件衣服
- 一个手机
= "我买了一本书和一支笔" — hoa quả là mẹ mua.

? 他们几点回家？
- 中午
- 下午两点
+ 下午三点
- 晚上
= "下午三点回家".

## Từ & ngữ pháp
? 这件衣服____贵了！
+ 太
- 很
- 非常
- 真
= Cấu trúc "太……了" (quá…): 太贵了 = đắt quá.

? 你喝茶____喝咖啡？
+ 还是
- 或者
- 和
- 也
= Câu hỏi lựa chọn dùng "还是"; "或者" dùng trong câu trần thuật.

? 他比我____三岁。
+ 大
- 多
- 高
- 长
= So sánh tuổi: A 比 B 大 + số tuổi (anh ấy hơn tôi ba tuổi).

? "便宜" nghĩa là gì?
+ rẻ
- đắt
- đẹp
- mới
= 便宜 (piányi) = rẻ; 贵 (guì) = đắt.

? 我____从越南来的。
+ 是
- 在
- 有
- 去
= Cấu trúc "是……的" nhấn mạnh nơi chốn/thời gian: 我是从越南来的.

## Viết: Kể chuyện đi mua sắm
Đề: Viết 3–4 câu bằng chữ Hán kể cuối tuần trước bạn đã mua gì, giá bao nhiêu, bạn có thích không.
Mẫu: 上个周末我去商店买东西了。我买了一件蓝色的衣服，一百块。这件衣服很漂亮，我很喜欢。
Gợi ý: 我买了…… | ……多少钱？ | 太贵了 | 便宜一点儿 | 我很喜欢

## Nói: Mặc cả ở cửa hàng
Đề: Bạn đang ở cửa hàng: hỏi giá một món đồ, mặc cả rồi mua (khoảng 30 giây).
Mẫu: 你好，这个多少钱？……太贵了，可以便宜一点儿吗？……好，我买两个。可以刷卡吗？
Gợi ý: 这个多少钱？ | 便宜一点儿吧 | 我要这个 | 可以刷卡吗？
```

### 3.3 HSK 5–6 và 7–9 (cao cấp)

```text
Bạn là giáo viên luyện thi HSK cao cấp. Hãy viết MỘT đề luyện theo ĐÚNG định dạng mẫu ở cuối.

YÊU CẦU ĐỀ:
- Bậc: [HSK 5]   (HSK 5, HSK 6 hoặc HSK 7–9)
- Chủ đề: [môi trường / công nghệ / văn hoá truyền thống / kinh tế / giáo dục]
- Thời gian: 30 phút.
- ## Nghe: đoạn phỏng vấn hoặc bài nói 8–10 lượt, 3 câu hỏi.
- ## Đọc: bài đọc 300–450 chữ Hán (nghị luận / tin tức), 4–5 câu hỏi.
- ## Từ & ngữ pháp: 6 câu (thành ngữ 成语, từ gần nghĩa, cấu trúc văn viết 之所以……是因为, 与其……不如…).
- ## Viết: viết bài 200–300 chữ nêu quan điểm (Mẫu: bài mẫu đầy đủ). ## Nói: trình bày 1–2 phút.
- Chỉ dùng từ vựng và ngữ pháp trong phạm vi bậc đã chọn (có thể dùng ít từ của bậc ngay dưới).
- Phương án sai phải hợp lý; đáp án đúng nằm ở vị trí khác nhau giữa các câu.
- Kiểm tra lại TỪNG đáp án đúng trước khi trả lời.

QUY TẮC ĐỊNH DẠNG (bắt buộc làm đúng):
- Dòng đầu: "# Tên đề tiếng Việt (tên tiếng Trung)". Ngay sau đó các dòng:
  "ngôn ngữ: Trung", "trình độ: HSK 3" (HSK 1…HSK 9), "thời gian: 18" (phút), "chủ đề: shopping",
  "mô tả: một câu tiếng Việt".
- Mỗi phần bắt đầu bằng dòng "## " và tên phần bắt đầu bằng Nghe / Đọc / Từ & ngữ pháp / Viết / Nói.
- Phần Nghe: mỗi lời thoại MỘT dòng dạng "Tên：câu nói" (chữ Hán giản thể, không pinyin).
- Phần ĐẦU TIÊN là "## Nghe: Nhìn tranh" (giống HSK phần nghe nhìn tranh): dòng "Vẽ ảnh: <mô tả bằng TIẾNG ANH,
  1–2 câu, một bức ảnh đơn giản: người / đồ vật / hành động>", rồi 1 dòng "旁白：<một câu tiếng Trung ngắn>",
  rồi câu hỏi "? 这句话和图片一致吗？" với 2 phương án "对" và "错" (câu nói khớp ảnh thì "对" đúng).
  Có thể lặp lại 2–3 nhóm như vậy, mỗi nhóm một "## Nghe: Nhìn tranh" riêng.
- Câu hỏi: dòng bắt đầu bằng "? ", ngay dưới là 4 phương án, mỗi dòng bắt đầu bằng "- " (sai) hoặc "+ " (đúng),
  ĐÚNG MỘT dấu "+" mỗi câu, rồi dòng "= " giải thích bằng tiếng Việt (có thể kèm pinyin).
- Phần Viết / Nói: các dòng "Đề:" (tiếng Việt), "Mẫu:" (chữ Hán), "Gợi ý:" (cụm từ, cách nhau bằng dấu |).
- Câu hỏi, phương án, bài nghe, bài đọc: chữ Hán GIẢN THỂ. Tên đề, mô tả, đề bài Viết/Nói, giải thích: tiếng Việt.
- Không in đậm (**), không đánh số câu, không bảng, không emoji, không pinyin trong bài nghe / bài đọc.
- CHỈ trả về nội dung đề (bắt đầu bằng dòng "# "), không lời chào, không giải thích, không bọc trong ```.

ĐỊNH DẠNG MẪU (một đề HSK 2):
# Đi mua sắm (买东西)
ngôn ngữ: Trung
trình độ: HSK 2
thời gian: 15
chủ đề: shopping
mô tả: Hỏi giá, mặc cả và trả tiền khi đi mua quần áo.

## Nghe: Nhìn tranh
Vẽ ảnh: A young man is drinking a cup of tea at a small table.
旁白：他在喝茶。

? 这句话和图片一致吗？
+ 对
- 错
= Ảnh: một chàng trai đang uống trà → "他在喝茶" (anh ấy đang uống trà) khớp.

## Nghe: Ở cửa hàng quần áo
售货员：你好，你想买什么？
小明：我想买一件衣服。这件红色的多少钱？
售货员：这件两百块。
小明：太贵了，便宜一点儿吧。
售货员：一百八十块，怎么样？
小明：好，我买了。可以刷卡吗？
售货员：可以。

? 小明想买什么？
- 鞋
+ 衣服
- 书
- 水果
= Tiểu Minh nói "我想买一件衣服" (Tôi muốn mua một bộ quần áo).

? 这件衣服最后多少钱？
- 两百块
+ 一百八十块
- 一百块
- 八十块
= Người bán giảm giá: "一百八十块，怎么样？" và Tiểu Minh đồng ý mua.

? 小明怎么付钱？
+ 刷卡
- 用现金
- 用手机
- 没有买
= "可以刷卡吗？" — "可以。" → trả bằng thẻ.

## Đọc: Ngày thứ Bảy
今天是星期六，天气很好。我和妈妈去商店买东西。妈妈买了很多水果，我买了一本书和一支笔。我们中午在饭馆吃饭，下午三点回家。

? 今天星期几？
+ 星期六
- 星期天
- 星期一
- 星期五
= Câu đầu: "今天是星期六".

? "我"买了什么？
- 很多水果
+ 一本书和一支笔
- 一件衣服
- 一个手机
= "我买了一本书和一支笔" — hoa quả là mẹ mua.

? 他们几点回家？
- 中午
- 下午两点
+ 下午三点
- 晚上
= "下午三点回家".

## Từ & ngữ pháp
? 这件衣服____贵了！
+ 太
- 很
- 非常
- 真
= Cấu trúc "太……了" (quá…): 太贵了 = đắt quá.

? 你喝茶____喝咖啡？
+ 还是
- 或者
- 和
- 也
= Câu hỏi lựa chọn dùng "还是"; "或者" dùng trong câu trần thuật.

? 他比我____三岁。
+ 大
- 多
- 高
- 长
= So sánh tuổi: A 比 B 大 + số tuổi (anh ấy hơn tôi ba tuổi).

? "便宜" nghĩa là gì?
+ rẻ
- đắt
- đẹp
- mới
= 便宜 (piányi) = rẻ; 贵 (guì) = đắt.

? 我____从越南来的。
+ 是
- 在
- 有
- 去
= Cấu trúc "是……的" nhấn mạnh nơi chốn/thời gian: 我是从越南来的.

## Viết: Kể chuyện đi mua sắm
Đề: Viết 3–4 câu bằng chữ Hán kể cuối tuần trước bạn đã mua gì, giá bao nhiêu, bạn có thích không.
Mẫu: 上个周末我去商店买东西了。我买了一件蓝色的衣服，一百块。这件衣服很漂亮，我很喜欢。
Gợi ý: 我买了…… | ……多少钱？ | 太贵了 | 便宜一点儿 | 我很喜欢

## Nói: Mặc cả ở cửa hàng
Đề: Bạn đang ở cửa hàng: hỏi giá một món đồ, mặc cả rồi mua (khoảng 30 giây).
Mẫu: 你好，这个多少钱？……太贵了，可以便宜一点儿吗？……好，我买两个。可以刷卡吗？
Gợi ý: 这个多少钱？ | 便宜一点儿吧 | 我要这个 | 可以刷卡吗？
```

### 3.4 Tiếng Trung công sở / thương mại

```text
Bạn là giáo viên tiếng Trung thương mại. Hãy viết MỘT đề luyện tiếng Trung công sở theo ĐÚNG định dạng mẫu ở cuối.

YÊU CẦU ĐỀ:
- Bậc: [HSK 4]
- Chủ đề: [đàm phán giá với khách Trung Quốc / họp với đối tác / viết email công việc / phỏng vấn]
- Thời gian: 20 phút, "chủ đề: work".
- ## Nghe: hội thoại công việc 6–8 lượt, 3 câu hỏi.
- ## Đọc: email / thông báo công ty 120–180 chữ Hán, 3 câu hỏi.
- ## Từ & ngữ pháp: 5 câu về từ vựng công sở (合同, 报价, 发货, 会议, 负责…) và cách nói lịch sự (麻烦您, 请问, 贵公司).
- ## Viết: viết email công việc 80–120 chữ. ## Nói: tình huống công việc 45–60 giây.
- Chỉ dùng từ vựng và ngữ pháp trong phạm vi bậc đã chọn (có thể dùng ít từ của bậc ngay dưới).
- Phương án sai phải hợp lý; đáp án đúng nằm ở vị trí khác nhau giữa các câu.
- Kiểm tra lại TỪNG đáp án đúng trước khi trả lời.

QUY TẮC ĐỊNH DẠNG (bắt buộc làm đúng):
- Dòng đầu: "# Tên đề tiếng Việt (tên tiếng Trung)". Ngay sau đó các dòng:
  "ngôn ngữ: Trung", "trình độ: HSK 3" (HSK 1…HSK 9), "thời gian: 18" (phút), "chủ đề: shopping",
  "mô tả: một câu tiếng Việt".
- Mỗi phần bắt đầu bằng dòng "## " và tên phần bắt đầu bằng Nghe / Đọc / Từ & ngữ pháp / Viết / Nói.
- Phần Nghe: mỗi lời thoại MỘT dòng dạng "Tên：câu nói" (chữ Hán giản thể, không pinyin).
- Phần ĐẦU TIÊN là "## Nghe: Nhìn tranh" (giống HSK phần nghe nhìn tranh): dòng "Vẽ ảnh: <mô tả bằng TIẾNG ANH,
  1–2 câu, một bức ảnh đơn giản: người / đồ vật / hành động>", rồi 1 dòng "旁白：<một câu tiếng Trung ngắn>",
  rồi câu hỏi "? 这句话和图片一致吗？" với 2 phương án "对" và "错" (câu nói khớp ảnh thì "对" đúng).
  Có thể lặp lại 2–3 nhóm như vậy, mỗi nhóm một "## Nghe: Nhìn tranh" riêng.
- Câu hỏi: dòng bắt đầu bằng "? ", ngay dưới là 4 phương án, mỗi dòng bắt đầu bằng "- " (sai) hoặc "+ " (đúng),
  ĐÚNG MỘT dấu "+" mỗi câu, rồi dòng "= " giải thích bằng tiếng Việt (có thể kèm pinyin).
- Phần Viết / Nói: các dòng "Đề:" (tiếng Việt), "Mẫu:" (chữ Hán), "Gợi ý:" (cụm từ, cách nhau bằng dấu |).
- Câu hỏi, phương án, bài nghe, bài đọc: chữ Hán GIẢN THỂ. Tên đề, mô tả, đề bài Viết/Nói, giải thích: tiếng Việt.
- Không in đậm (**), không đánh số câu, không bảng, không emoji, không pinyin trong bài nghe / bài đọc.
- CHỈ trả về nội dung đề (bắt đầu bằng dòng "# "), không lời chào, không giải thích, không bọc trong ```.

ĐỊNH DẠNG MẪU (một đề HSK 2):
# Đi mua sắm (买东西)
ngôn ngữ: Trung
trình độ: HSK 2
thời gian: 15
chủ đề: shopping
mô tả: Hỏi giá, mặc cả và trả tiền khi đi mua quần áo.

## Nghe: Nhìn tranh
Vẽ ảnh: A young man is drinking a cup of tea at a small table.
旁白：他在喝茶。

? 这句话和图片一致吗？
+ 对
- 错
= Ảnh: một chàng trai đang uống trà → "他在喝茶" (anh ấy đang uống trà) khớp.

## Nghe: Ở cửa hàng quần áo
售货员：你好，你想买什么？
小明：我想买一件衣服。这件红色的多少钱？
售货员：这件两百块。
小明：太贵了，便宜一点儿吧。
售货员：一百八十块，怎么样？
小明：好，我买了。可以刷卡吗？
售货员：可以。

? 小明想买什么？
- 鞋
+ 衣服
- 书
- 水果
= Tiểu Minh nói "我想买一件衣服" (Tôi muốn mua một bộ quần áo).

? 这件衣服最后多少钱？
- 两百块
+ 一百八十块
- 一百块
- 八十块
= Người bán giảm giá: "一百八十块，怎么样？" và Tiểu Minh đồng ý mua.

? 小明怎么付钱？
+ 刷卡
- 用现金
- 用手机
- 没有买
= "可以刷卡吗？" — "可以。" → trả bằng thẻ.

## Đọc: Ngày thứ Bảy
今天是星期六，天气很好。我和妈妈去商店买东西。妈妈买了很多水果，我买了一本书和一支笔。我们中午在饭馆吃饭，下午三点回家。

? 今天星期几？
+ 星期六
- 星期天
- 星期一
- 星期五
= Câu đầu: "今天是星期六".

? "我"买了什么？
- 很多水果
+ 一本书和一支笔
- 一件衣服
- 一个手机
= "我买了一本书和一支笔" — hoa quả là mẹ mua.

? 他们几点回家？
- 中午
- 下午两点
+ 下午三点
- 晚上
= "下午三点回家".

## Từ & ngữ pháp
? 这件衣服____贵了！
+ 太
- 很
- 非常
- 真
= Cấu trúc "太……了" (quá…): 太贵了 = đắt quá.

? 你喝茶____喝咖啡？
+ 还是
- 或者
- 和
- 也
= Câu hỏi lựa chọn dùng "还是"; "或者" dùng trong câu trần thuật.

? 他比我____三岁。
+ 大
- 多
- 高
- 长
= So sánh tuổi: A 比 B 大 + số tuổi (anh ấy hơn tôi ba tuổi).

? "便宜" nghĩa là gì?
+ rẻ
- đắt
- đẹp
- mới
= 便宜 (piányi) = rẻ; 贵 (guì) = đắt.

? 我____从越南来的。
+ 是
- 在
- 有
- 去
= Cấu trúc "是……的" nhấn mạnh nơi chốn/thời gian: 我是从越南来的.

## Viết: Kể chuyện đi mua sắm
Đề: Viết 3–4 câu bằng chữ Hán kể cuối tuần trước bạn đã mua gì, giá bao nhiêu, bạn có thích không.
Mẫu: 上个周末我去商店买东西了。我买了一件蓝色的衣服，一百块。这件衣服很漂亮，我很喜欢。
Gợi ý: 我买了…… | ……多少钱？ | 太贵了 | 便宜一点儿 | 我很喜欢

## Nói: Mặc cả ở cửa hàng
Đề: Bạn đang ở cửa hàng: hỏi giá một món đồ, mặc cả rồi mua (khoảng 30 giây).
Mẫu: 你好，这个多少钱？……太贵了，可以便宜一点儿吗？……好，我买两个。可以刷卡吗？
Gợi ý: 这个多少钱？ | 便宜一点儿吧 | 我要这个 | 可以刷卡吗？
```

### 3.5 Luyện nói (HSKK)

```text
Bạn là giáo viên luyện HSKK (thi nói HSK). Hãy viết MỘT đề luyện nghe – nói theo ĐÚNG định dạng mẫu ở cuối.

YÊU CẦU ĐỀ:
- Bậc: [HSK 3]
- Chủ đề: [giới thiệu bản thân / sở thích / kỳ nghỉ đáng nhớ]
- Thời gian: 15 phút.
- ## Nghe: hội thoại mẫu 6–8 lượt (cách nói tự nhiên), 3 câu hỏi.
- ## Từ & ngữ pháp: 4 câu về cách nói tự nhiên (vd chọn câu đáp phù hợp).
- Ba phần Nói riêng: ## Nói: Nhắc lại câu (đọc theo 3–4 câu ngắn), ## Nói: Trả lời câu hỏi, ## Nói: Trình bày theo chủ đề (60 giây).
  Mỗi phần có Đề / Mẫu / Gợi ý.
- Không cần phần Đọc / Viết.
- Chỉ dùng từ vựng và ngữ pháp trong phạm vi bậc đã chọn (có thể dùng ít từ của bậc ngay dưới).
- Phương án sai phải hợp lý; đáp án đúng nằm ở vị trí khác nhau giữa các câu.
- Kiểm tra lại TỪNG đáp án đúng trước khi trả lời.

QUY TẮC ĐỊNH DẠNG (bắt buộc làm đúng):
- Dòng đầu: "# Tên đề tiếng Việt (tên tiếng Trung)". Ngay sau đó các dòng:
  "ngôn ngữ: Trung", "trình độ: HSK 3" (HSK 1…HSK 9), "thời gian: 18" (phút), "chủ đề: shopping",
  "mô tả: một câu tiếng Việt".
- Mỗi phần bắt đầu bằng dòng "## " và tên phần bắt đầu bằng Nghe / Đọc / Từ & ngữ pháp / Viết / Nói.
- Phần Nghe: mỗi lời thoại MỘT dòng dạng "Tên：câu nói" (chữ Hán giản thể, không pinyin).
- Phần ĐẦU TIÊN là "## Nghe: Nhìn tranh" (giống HSK phần nghe nhìn tranh): dòng "Vẽ ảnh: <mô tả bằng TIẾNG ANH,
  1–2 câu, một bức ảnh đơn giản: người / đồ vật / hành động>", rồi 1 dòng "旁白：<một câu tiếng Trung ngắn>",
  rồi câu hỏi "? 这句话和图片一致吗？" với 2 phương án "对" và "错" (câu nói khớp ảnh thì "对" đúng).
  Có thể lặp lại 2–3 nhóm như vậy, mỗi nhóm một "## Nghe: Nhìn tranh" riêng.
- Câu hỏi: dòng bắt đầu bằng "? ", ngay dưới là 4 phương án, mỗi dòng bắt đầu bằng "- " (sai) hoặc "+ " (đúng),
  ĐÚNG MỘT dấu "+" mỗi câu, rồi dòng "= " giải thích bằng tiếng Việt (có thể kèm pinyin).
- Phần Viết / Nói: các dòng "Đề:" (tiếng Việt), "Mẫu:" (chữ Hán), "Gợi ý:" (cụm từ, cách nhau bằng dấu |).
- Câu hỏi, phương án, bài nghe, bài đọc: chữ Hán GIẢN THỂ. Tên đề, mô tả, đề bài Viết/Nói, giải thích: tiếng Việt.
- Không in đậm (**), không đánh số câu, không bảng, không emoji, không pinyin trong bài nghe / bài đọc.
- CHỈ trả về nội dung đề (bắt đầu bằng dòng "# "), không lời chào, không giải thích, không bọc trong ```.

ĐỊNH DẠNG MẪU (một đề HSK 2):
# Đi mua sắm (买东西)
ngôn ngữ: Trung
trình độ: HSK 2
thời gian: 15
chủ đề: shopping
mô tả: Hỏi giá, mặc cả và trả tiền khi đi mua quần áo.

## Nghe: Nhìn tranh
Vẽ ảnh: A young man is drinking a cup of tea at a small table.
旁白：他在喝茶。

? 这句话和图片一致吗？
+ 对
- 错
= Ảnh: một chàng trai đang uống trà → "他在喝茶" (anh ấy đang uống trà) khớp.

## Nghe: Ở cửa hàng quần áo
售货员：你好，你想买什么？
小明：我想买一件衣服。这件红色的多少钱？
售货员：这件两百块。
小明：太贵了，便宜一点儿吧。
售货员：一百八十块，怎么样？
小明：好，我买了。可以刷卡吗？
售货员：可以。

? 小明想买什么？
- 鞋
+ 衣服
- 书
- 水果
= Tiểu Minh nói "我想买一件衣服" (Tôi muốn mua một bộ quần áo).

? 这件衣服最后多少钱？
- 两百块
+ 一百八十块
- 一百块
- 八十块
= Người bán giảm giá: "一百八十块，怎么样？" và Tiểu Minh đồng ý mua.

? 小明怎么付钱？
+ 刷卡
- 用现金
- 用手机
- 没有买
= "可以刷卡吗？" — "可以。" → trả bằng thẻ.

## Đọc: Ngày thứ Bảy
今天是星期六，天气很好。我和妈妈去商店买东西。妈妈买了很多水果，我买了一本书和一支笔。我们中午在饭馆吃饭，下午三点回家。

? 今天星期几？
+ 星期六
- 星期天
- 星期一
- 星期五
= Câu đầu: "今天是星期六".

? "我"买了什么？
- 很多水果
+ 一本书和一支笔
- 一件衣服
- 一个手机
= "我买了一本书和一支笔" — hoa quả là mẹ mua.

? 他们几点回家？
- 中午
- 下午两点
+ 下午三点
- 晚上
= "下午三点回家".

## Từ & ngữ pháp
? 这件衣服____贵了！
+ 太
- 很
- 非常
- 真
= Cấu trúc "太……了" (quá…): 太贵了 = đắt quá.

? 你喝茶____喝咖啡？
+ 还是
- 或者
- 和
- 也
= Câu hỏi lựa chọn dùng "还是"; "或者" dùng trong câu trần thuật.

? 他比我____三岁。
+ 大
- 多
- 高
- 长
= So sánh tuổi: A 比 B 大 + số tuổi (anh ấy hơn tôi ba tuổi).

? "便宜" nghĩa là gì?
+ rẻ
- đắt
- đẹp
- mới
= 便宜 (piányi) = rẻ; 贵 (guì) = đắt.

? 我____从越南来的。
+ 是
- 在
- 有
- 去
= Cấu trúc "是……的" nhấn mạnh nơi chốn/thời gian: 我是从越南来的.

## Viết: Kể chuyện đi mua sắm
Đề: Viết 3–4 câu bằng chữ Hán kể cuối tuần trước bạn đã mua gì, giá bao nhiêu, bạn có thích không.
Mẫu: 上个周末我去商店买东西了。我买了一件蓝色的衣服，一百块。这件衣服很漂亮，我很喜欢。
Gợi ý: 我买了…… | ……多少钱？ | 太贵了 | 便宜一点儿 | 我很喜欢

## Nói: Mặc cả ở cửa hàng
Đề: Bạn đang ở cửa hàng: hỏi giá một món đồ, mặc cả rồi mua (khoảng 30 giây).
Mẫu: 你好，这个多少钱？……太贵了，可以便宜一点儿吗？……好，我买两个。可以刷卡吗？
Gợi ý: 这个多少钱？ | 便宜一点儿吧 | 我要这个 | 可以刷卡吗？
```

---

## 4. Soát và sửa đề bằng AI

Sau khi AI viết xong đề, **dán tiếp** câu lệnh soát đề:

```text
Đóng vai giám khảo HSK khó tính. Soát lại đề vừa viết:
1) Từng câu hỏi: đáp án "+" có đúng duy nhất không? Có câu nào 2 đáp án đều đúng / không đáp án nào đúng không?
2) Câu hỏi có trả lời được từ bài nghe / bài đọc không?
3) Từ vựng và ngữ pháp có vượt quá bậc HSK đã ghi không? Thay từ khó bằng từ đúng bậc.
4) Có sai chữ Hán, lẫn chữ phồn thể, sai lượng từ, sai ngữ pháp không?
Sửa mọi lỗi rồi trả về TOÀN BỘ đề đã sửa theo đúng định dạng cũ, không giải thích.
```

App báo **"Đề chưa đúng định dạng: Dòng N: …"** → dán câu lệnh sửa (thay phần ngoặc vuông bằng câu báo lỗi):

```text
Đề bạn vừa viết bị app báo lỗi:
[DÁN NGUYÊN CÂU BÁO LỖI, ví dụ: Dòng 15: câu "小明想买什么？" chưa có dấu + (đáp án đúng)]

Hãy sửa đúng chỗ đó và kiểm tra cả đề theo các quy tắc: có dòng "ngôn ngữ: Trung"; mỗi câu hỏi bắt đầu bằng "? ",
có 2–4 phương án "- " / "+ ", đúng 1 dấu "+"; lời thoại phần Nghe dạng "Tên：câu nói";
mỗi phần bắt đầu bằng "## Nghe/Đọc/Từ/Viết/Nói". Trả về TOÀN BỘ đề đã sửa, không giải thích.
```

---

## 5. Lưu đề thành file (.md / .txt)

App nhận file **`.md`** hoặc **`.txt`**, mã hoá **UTF-8** (quan trọng với chữ Hán — sai mã hoá chữ sẽ thành `???`).
App tự bỏ lời chào và khung ``` của AI. Đặt tên **không dấu**, ví dụ `hsk3-thue-nha.md`.

### Cách nhanh nhất: nhờ ChatGPT tạo file

```text
Hãy tạo cho tôi một file văn bản tên "[ten-de].md" (mã hoá UTF-8) chứa CHÍNH XÁC toàn bộ nội dung đề ở trên
(bắt đầu bằng dòng "# "), không thêm gì khác, và cho tôi link tải file.
```

### Hoặc tự lưu

Bấm **Copy** dưới câu trả lời của AI, rồi:

| Máy | Cách lưu |
|---|---|
| **Android** | App **Markor** / **QuickEdit** (miễn phí, CH Play) → file mới → dán → lưu `ten-de.md` (mặc định UTF-8). Hoặc **Google Docs** → dán → Tệp → Tải xuống → **Văn bản thuần (.txt)**. |
| **iPhone / iPad** | **Google Docs** → dán → Chia sẻ & xuất → Gửi bản sao → **Văn bản thuần (.txt)** → Lưu vào Tệp. Hoặc app **Textastic** / **Runestone**. |
| **Windows** | **Notepad** → dán → Tệp → Lưu thành → *Lưu dạng:* **Tất cả tệp** → tên `ten-de.md` → *Mã hoá:* **UTF-8** → Lưu. |
| **macOS** | **TextEdit** → Định dạng → **Tạo văn bản thuần** (⇧⌘T) → dán → Lưu → tên `ten-de.md` → *Mã hoá:* **Unicode (UTF-8)**. |

---

## 6. Đăng lên kho từ app

1. Mở app → tab **Làm đề** → nút **Tiếng Trung** ở đầu trang (đầu trang chuyển sang màu đỏ – vàng).
2. Mục **02 · Đăng đề lên kho** → **Chọn file đề (.md / .txt)**.
3. App kiểm tra ngay:
   - **Đúng** (khung xanh): hiện "Tiếng Trung · HSK … · số câu", các phần của đề.
   - **Sai** (khung đỏ): báo đúng dòng lỗi → dùng câu lệnh sửa ở mục 4 → chọn lại file.
4. **Làm thử** để kiểm tra: bài nghe đọc bằng giọng Trung, chạm chữ Hán để tra nghĩa.
5. **Đăng lên kho chung** (lần đầu app hỏi đăng nhập).
6. Theo dõi ở **"Đề bạn đã gửi"**: ⏳ đang chờ · ✅ đã lên kho · ❌ bị từ chối (kèm lý do).

**Chủ kho** thêm đề trực tiếp trên GitHub: thư mục `exams/` → **Add file → Create new file** → `ten-de.md` → dán →
**Commit changes**. Gỡ đề: mở file → thùng rác → Commit (app mọi người tự bỏ đề đó ở lần Lấy đề sau).

---

## 7. Quy tắc định dạng (tự sửa tay)

```
# Đi mua sắm (买东西)           ← bắt buộc, dòng bắt đầu bằng "# "
ngôn ngữ: Trung                 ← bắt buộc với đề tiếng Trung
trình độ: HSK 2                 ← HSK 1 … HSK 9 (app xếp nhóm theo đây)
thời gian: 15                   ← phút
chủ đề: shopping                ← shopping, travel, health, food, study, work, interview, smalltalk…
mô tả: Một câu mô tả.

## Nghe: Nhìn tranh
Vẽ ảnh: A young man is drinking a cup of tea at a small table.
旁白：他在喝茶。

? 这句话和图片一致吗？
+ 对
- 错
= Ảnh: một chàng trai đang uống trà → "他在喝茶" (anh ấy đang uống trà) khớp.

## Nghe: Ở cửa hàng
售货员：你好，你想买什么？        ← "Tên：câu nói" (dấu ： kiểu Trung hoặc ": " kiểu Anh đều được)
小明：我想买一件衣服。

? 小明想买什么？                 ← "? " (hoặc "？") mở đầu câu hỏi
- 鞋                             ← "- " = sai
+ 衣服                           ← "+ " = đúng (đúng 1 dấu + mỗi câu)
- 书
= Giải thích tiếng Việt (kèm pinyin nếu muốn).

## Đọc: Tên bài đọc
Đoạn văn chữ Hán, nhiều dòng được.
? …

## Từ & ngữ pháp
? 这件衣服____贵了！
+ 太
- 很

## Viết: Việc cần viết
Đề: Mô tả bằng tiếng Việt.
Mẫu: 中文范文……
Gợi ý: 我买了…… | ……多少钱？

## Nói: Tình huống
Đề: …
Mẫu: …
Gợi ý: …
```

- Không cần đủ 5 phần; thứ tự tuỳ ý; được lặp loại phần (vd 3 phần Nói cho đề HSKK).
- Dùng chữ **giản thể**. File bắt đầu bằng `_` bị bỏ qua (lưu đề soạn dở).

---

### Ảnh trong đề

Có 3 cách đưa ảnh vào đề. Viết dòng ảnh ở **đầu một phần** (ngay dưới dòng `## …`, trước lời thoại / bài đọc):

| Dòng | Ý nghĩa |
|---|---|
| `Vẽ ảnh: <mô tả tiếng Anh>` | **Khuyên dùng khi nhờ ChatGPT soạn.** Khi đề lên kho, robot của kho nhờ Gemini vẽ ảnh theo mô tả rồi lưu vào `exams/img/`. Lúc làm thử trong app (trước khi đăng) chỉ thấy lời mô tả. |
| `Ảnh: img/ten-anh.webp` | Ảnh có sẵn trong kho (tải ảnh lên thư mục `exams/img/` trên GitHub), hoặc một link ảnh `https://…`. Nhiều ảnh (tranh A, B, C… để chọn / nối): `Ảnh: img/a.webp \| img/b.webp \| img/c.webp` |
| `Tranh: 👩‍💼💻☕ \| mô tả` | Không cần ảnh: ghép emoji thành "bức ảnh", sau dấu `\|` là lời mô tả (người làm bấm "Xem mô tả ảnh" mới thấy). |

- App tải ảnh về máy một lần, sau đó mất mạng vẫn xem được. Chạm vào ảnh để phóng to.
- Mô tả để vẽ nên cụ thể: ai, đang làm gì, đồ vật gì, ở đâu. Các câu đáp án chỉ được nhắc tới những gì có trong mô tả.
- Robot vẽ tối đa 6 ảnh mỗi đề. Không vẽ được (Gemini hết lượt…) thì đề vẫn lên kho, ảnh được thay bằng lời mô tả.
- Câu hỏi có 4 phương án `A`, `B`, `C`, `D` (hoặc `TRUE` / `FALSE` / `NOT GIVEN`) thì app xếp thành một hàng nút gọn.

## 8. Lỗi thường gặp

| App báo | Nguyên nhân | Cách sửa |
|---|---|---|
| Đề nằm bên **Tiếng Anh** | Thiếu `ngôn ngữ: Trung`, đề có nhiều chữ Latin | Thêm dòng `ngôn ngữ: Trung` |
| Đề vào nhóm **"Độ khó khác"** | `trình độ:` không có chữ HSK (vd `trung cấp`) | Ghi `trình độ: HSK 3` |
| `Thiếu tên đề (dòng bắt đầu bằng "# ")` | Thiếu dòng `# …` hoặc thiếu dấu cách sau `#` | Thêm `# Tên đề` |
| `phần "…" phải bắt đầu bằng Nghe/Đọc/Từ/Viết/Nói` | Tên phần viết tiếng Trung, vd `## 听力` | Đổi thành `## Nghe: 听力` |
| `câu "…" chưa đánh dấu đáp án đúng bằng dấu +` | Quên dấu `+` | Đổi `-` của đáp án đúng thành `+` |
| `câu "…" cần ít nhất 2 phương án` | Phương án viết `A.` / `A、` | Mỗi phương án bắt đầu bằng `- ` / `+ ` |
| `lời thoại phải có dạng "Tên: câu nói"` | Dòng thoại không có tên, hoặc dùng `—` | Viết `Tên：câu nói` |
| Chữ Hán thành `???` / ô vuông | File không lưu UTF-8 | Lưu lại với mã hoá UTF-8 (mục 5) |

---

## 9. Hỏi đáp

- **Có tốn tiền không?** Không. ChatGPT / DeepSeek / Kimi bản miễn phí là đủ.
- **AI nào viết tiếng Trung tốt nhất?** DeepSeek, Kimi, Qwen (AI Trung Quốc) viết tự nhiên nhất; ChatGPT cũng tốt.
- **Có cần pinyin không?** Không ghi pinyin trong bài; trong app, người học chạm chữ Hán sẽ thấy pinyin và nghĩa.
- **Bao lâu đề lên kho?** 15–30 phút. Nút **Làm thử** dùng được ngay.
- **Đề bị từ chối?** Xem lý do ở "Đề bạn đã gửi" → sửa → đăng lại.
