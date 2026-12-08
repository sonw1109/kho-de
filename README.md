# Kho đề Lingo Daily

Mỗi file `.md` trong thư mục `exams/` là **một đề**. Bạn tự soạn, hoặc để AI soạn (xem mục AI bên dưới). App Lingo Daily tự tải mọi đề trong thư mục này về tab **Làm đề**. App kiểm tra đề mới mỗi ngày một lần, hoặc ngay khi bạn bấm **Lấy đề**.

## Cài đặt lần đầu (khoảng 5 phút)

1. Tạo tài khoản tại https://github.com (miễn phí).
2. Bấm **New repository** và đặt tên, ví dụ `kho-de`. Chọn **Public**. App không cần đăng nhập nên repo phải để Public.
3. Trong repo vừa tạo, bấm **Add file → Upload files** rồi kéo **toàn bộ nội dung** của thư mục `exam_bank` vào: `exams/`, `tools/`, `.github/`, `ai-config.json`, `README.md`. Sau đó bấm **Commit changes**.
   - Thư mục `.github` bị macOS ẩn đi: trong Finder bấm **Cmd + Shift + .** (dấu chấm) để hiện ra.
   - Nếu trình duyệt không nhận thư mục `.github`: bấm **Add file → Create new file**, gõ tên `.github/workflows/ai-exams.yml`, dán nội dung file đó vào, rồi bấm **Commit changes**.
4. Mở app → tab **Làm đề** → mục **03 · Đề từ mạng** → **Lấy đề**. Dán link repo, ví dụ `https://github.com/ten-ban/kho-de`.

## AI tự soạn đề mỗi ngày (GitHub Actions)

Repo đã có sẵn lịch chạy `.github/workflows/ai-exams.yml`: **6 giờ sáng mỗi ngày** GitHub nhờ Gemini soạn đề mới. AI soát lại đáp án, sửa câu sai, bỏ câu mơ hồ, rồi lưu vào `exams/`. Sáng ra mở app là có đề mới.

Mỗi đề AI soạn có thêm phần **"Nghe: Nhìn ảnh"** (giống TOEIC Part 1): Gemini **vẽ một bức ảnh** công sở, lưu vào `exams/img/`. Người làm nhìn ảnh, nghe 4 câu (A)–(D) rồi chọn câu tả đúng. Nếu không vẽ được (gói miễn phí của key chưa mở mô hình vẽ ảnh, hoặc hết lượt), đề vẫn được tạo, ảnh thay bằng ảnh ghép emoji.

Bật lên (một lần):
1. Lấy Gemini key miễn phí tại https://aistudio.google.com/apikey (dùng chung key đang nhập trong app cũng được).
2. Trong repo: **Settings → Secrets and variables → Actions → New repository secret**.
   - Name: `GEMINI_API_KEY`
   - Secret: dán key. GitHub mã hoá key này, không ai xem lại được.
3. Thử ngay: tab **Actions → AI soạn đề mỗi ngày → Run workflow**. Có thể chọn số đề, chủ đề, trình độ. Khoảng 1 phút sau, đề mới xuất hiện trong `exams/`.

Tuỳ chỉnh trong `ai-config.json`:

| Khoá | Ý nghĩa | Mặc định |
|---|---|---|
| `de_moi_ngay` | số đề mỗi ngày | `1` |
| `trinh_do` | danh sách trình độ, xoay vòng | `["B1"]` |
| `chu_de` | danh sách chủ đề, xoay vòng | 8 chủ đề công sở |
| `duyet_truoc` | `true` = AI lưu vào `cho-duyet/`. Bạn đọc lại, thấy ổn thì chuyển sang `exams/` (app chỉ đọc `exams/`) | `false` |
| `model` | mô hình Gemini | `gemini-3.8-flash` |
| `anh` | `false` = không vẽ ảnh cho đề | `true` |
| `model_anh` | mô hình vẽ ảnh (để trống = tự chọn bản mới nhất có chữ `image`) | tự chọn |

Gợi ý: với gói miễn phí của Gemini, mỗi ngày 1–3 đề là thoải mái.

## Tạo & đăng đề ngay từ app

App không còn tự tạo đề bằng AI. Ai muốn soạn đề: xem **[HUONG-DAN-SOAN-DE.md](HUONG-DAN-SOAN-DE.md)**
(nhờ ChatGPT soạn → chọn file trong app → Đăng lên kho chung). Không cần token GitHub.
Đề tiếng Trung (HSK): xem **[HUONG-DAN-SOAN-DE-HSK.md](HUONG-DAN-SOAN-DE-HSK.md)** (thêm dòng `ngôn ngữ: Trung`).

## Người dùng gửi đề từ app (soạn bằng ChatGPT / AI bất kỳ)

Trong app → **Làm đề → Tạo đề bằng ChatGPT**: chọn chủ đề, trình độ → **Chép hướng dẫn** → dán vào ChatGPT
(hoặc Gemini, Claude…) → dán / chọn file đề vào app → **Đăng lên kho chung** (cần đăng nhập tài khoản trong app).

- App kiểm tra định dạng trước khi gửi, rồi gửi vào hàng chờ trên Firebase (không cần token GitHub).
- `.github/workflows/nhan-de.yml` chạy **15 phút một lần**: kiểm tra lại (`tools/nhan_de.py`), lưu đề vào
  `exams/cong-dong-<ngày>-<tên>.md` kèm dòng `người đăng: …`, báo kết quả về app cho người gửi.
- Mỗi người tối đa 5 đề mỗi lượt. Đề cần ít nhất 3 câu trắc nghiệm.
- Muốn gỡ một đề: xoá file trong `exams/` là xong (app tự bỏ đề đó khỏi máy người dùng ở lần lấy đề sau).
- Kiểm tra một file tại máy: `python3 tools/nhan_de.py --check exams/ten-de.md`

## Thêm đề mới

1. Trên GitHub, mở thư mục `exams/` → **Add file → Create new file**. Có thể làm ngay trên điện thoại bằng trình duyệt.
2. Đặt tên file không dấu, kết thúc bằng `.md`, ví dụ `dam-phan-luong.md`.
3. Copy nội dung từ `_mau-de.md`, sửa lại theo ý bạn, rồi **Commit changes**.
4. Trong app, bấm **Lấy đề** (hoặc chờ đến ngày hôm sau để app tự tải).

Lưu ý:
- File bắt đầu bằng dấu `_` (như `_mau-de.md`) và file README được bỏ qua. Dùng để lưu khuôn đề hoặc đề đang soạn dở.
- **Sửa một đề đã có** thì app cập nhật đề đó (giữ nguyên tên file).
- **Đề viết sai định dạng** thì app báo rõ file nào, dòng nào để bạn sửa. Các đề khác vẫn tải bình thường.

## Cách viết một đề

```
# Tên đề
trình độ: B1          (A2 / B1 / B2)
thời gian: 15         (phút)
chủ đề: email         (email, meeting, phone, customer, interview, presentation, smalltalk, negotiation)
mô tả: Một câu mô tả.

## Nghe: Tên tình huống
Anna: Câu nói…          ← mỗi dòng "Tên: câu nói", app đọc to lần lượt
Minh: Câu trả lời…

? Câu hỏi?
- phương án sai
+ phương án ĐÚNG        ← dấu + đánh dấu đáp án đúng (chỉ 1)
- phương án sai
= Giải thích (không bắt buộc)

## Đọc: Tên văn bản
Đoạn văn, email, thông báo… (nhiều dòng)
? Câu hỏi…

## Từ & diễn đạt
? Câu hỏi…

## Viết: Việc cần viết
Đề: mô tả bài viết
Mẫu: bài mẫu (nhiều dòng được)
Gợi ý: cụm 1 | cụm 2 | cụm 3

## Nói: Tình huống
Đề: …
Mẫu: …
Gợi ý: …
```

### Ảnh trong đề

Viết ở đầu một phần (ngay dưới dòng `## …`):

```
## Nghe: Nhìn ảnh
Vẽ ảnh: A man is writing on a whiteboard in a meeting room.   ← robot nhờ Gemini vẽ khi đề lên kho
Narrator: (A) The man is writing on a whiteboard.
Narrator: (B) The man is closing the door.

? Câu nào mô tả đúng nhất bức ảnh?
+ A
- B
```

- `Ảnh: img/ten-anh.webp`: ảnh có sẵn trong `exams/img/` (hoặc link `https://…`). Nhiều ảnh A, B, C…: `Ảnh: img/a.webp | img/b.webp`.
- `Tranh: 👩‍💼💻☕ | mô tả`: ảnh ghép emoji, không cần file ảnh.
- Muốn ảnh vẽ được khi đăng đề từ app: Secret `GEMINI_API_KEY` phải có (dùng chung với mục AI ở trên). Chi tiết: mục "Ảnh trong đề" trong [HUONG-DAN-SOAN-DE.md](HUONG-DAN-SOAN-DE.md).

- Các phần (`##`) phải bắt đầu bằng **Nghe / Đọc / Từ / Viết / Nói**. Không cần đủ cả 5 phần, và thứ tự tuỳ bạn.
- Mỗi câu hỏi cần ít nhất 2 phương án và đúng 1 dấu `+`.
- Muốn AI soạn giúp: đưa file `_mau-de.md` cho ChatGPT / Gemini kèm yêu cầu, ví dụ *"Viết một đề theo đúng định dạng này về chủ đề đàm phán lương, trình độ B1"*, rồi kiểm tra lại đáp án trước khi đưa lên.
