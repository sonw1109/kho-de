#!/usr/bin/env python3
"""Nhận đề người dùng gửi từ app (hàng chờ trên Firebase) và đưa vào exams/.

Luồng: người dùng nhờ ChatGPT / AI bất kỳ soạn đề theo hướng dẫn trong app ->
dán / chọn file trong app -> app kiểm tra định dạng rồi gửi vào
`submissions/` trên Firebase (cần đăng nhập) -> script này (GitHub Actions,
15 phút một lần) kiểm tra lại, lưu file vào exams/, ghi kết quả vào
`subStatus/<uid>/<id>` để người gửi xem, rồi xoá khỏi hàng chờ.

Biến môi trường (GitHub Secrets): FB_API_KEY, FB_DB_URL, FB_BOT_EMAIL,
FB_BOT_PASSWORD. Chỉ dùng thư viện chuẩn của Python.
"""
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request

EXAMS = 'exams'
MAX_LEN = 60000
PER_USER_PER_DAY = 5

PARTS = [
    (('nghe', 'listening'), 'listening'),
    (('đọc', 'doc', 'reading'), 'reading'),
    (('từ', 'tu ', 'ngữ pháp', 'language', 'grammar', 'vocab'), 'language'),
    (('viết', 'viet', 'writing'), 'writing'),
    (('nói', 'noi', 'speaking'), 'speaking'),
]
# Dấu hai chấm kiểu Anh ":" hoặc kiểu Trung "：" (đề HSK).
SPEAKER = re.compile(r'^([^:：?？+\-=#]{1,30})(?::\s+|：\s*)(.+)$')
META = re.compile(r'^([^\W\d_ ][^\W\d_ ]*(?: [^\W\d_]+){0,3}):\s*(.*)$')
# Dòng ảnh: "Ảnh: img/x.webp" (ảnh thật), "Tranh: 🍎 | mô tả" (ảnh ghép emoji),
# "Vẽ ảnh: <mô tả tiếng Anh>" (robot nhờ Gemini vẽ khi nhận đề).
PIC = re.compile(r'^(vẽ ảnh|ve anh|draw|ảnh|anh|tranh|hình|image|picture)\s*[:：]\s*(.*)$', re.I)
DRAW = re.compile(r'^(vẽ ảnh|ve anh|draw)\s*[:：]\s*(.+)$', re.I)
MAX_DRAW = 6
OPEN_KEYS = ('đề', 'đề bài', 'task', 'mẫu', 'bài mẫu', 'sample', 'gợi ý', 'tips')


def part_of(heading):
    h = heading.lower()
    for keys, name in PARTS:
        if any(h.startswith(k) for k in keys):
            return name
    return None


def check(text):
    """Kiểm tra giống ExamMarkdown.parse trong app. Trả về (tên đề, số câu)
    hoặc ném ValueError('Dòng N: …')."""
    title = None
    sec = None
    q = None
    total = 0
    sections = 0

    def close_q(i):
        nonlocal q, total
        if q is None:
            return
        if len(q['opts']) < 2:
            raise ValueError(f'Dòng {i + 1}: câu "{q["q"]}" cần ít nhất 2 phương án')
        if q['ans'] is None:
            raise ValueError(f'Dòng {i + 1}: câu "{q["q"]}" chưa có dấu + (đáp án đúng)')
        total += 1
        q = None

    lines = text.replace('\r\n', '\n').split('\n')
    for i, raw in enumerate(lines):
        line = raw.strip()
        if line.startswith('## '):
            close_q(i)
            p = part_of(line[3:].strip())
            if p is None:
                raise ValueError(f'Dòng {i + 1}: phần "{line[3:].strip()}" phải bắt đầu bằng Nghe/Đọc/Từ/Viết/Nói')
            sec = p
            sections += 1
            continue
        if line.startswith('# '):
            title = line[2:].strip()
            continue
        if sec is None:
            continue
        if line.startswith('?') or line.startswith('？'):
            close_q(i)
            q = {'q': line[1:].strip(), 'opts': [], 'ans': None}
            continue
        if q is not None and (line.startswith('- ') or line.startswith('+ ')):
            if line.startswith('+'):
                if q['ans'] is not None:
                    raise ValueError(f'Dòng {i + 1}: mỗi câu chỉ có 1 dấu +')
                q['ans'] = len(q['opts'])
            q['opts'].append(line[2:].strip())
            continue
        if q is not None and (line.startswith('=') or not line):
            continue
        # "Ảnh: img/x.webp" (ảnh thật) / "Tranh: 🍎 | mô tả" (ảnh ghép emoji).
        if q is None and PIC.match(line):
            continue
        if sec in ('writing', 'speaking') or not line:
            continue
        if sec == 'listening':
            if not SPEAKER.match(line):
                raise ValueError(f'Dòng {i + 1}: lời thoại phải có dạng "Tên: câu nói"')
        elif sec == 'language':
            raise ValueError(f'Dòng {i + 1}: không hiểu dòng này (câu hỏi phải bắt đầu bằng "?")')
    close_q(len(lines) - 1)
    if not title:
        raise ValueError('Thiếu tên đề (dòng bắt đầu bằng "# ")')
    if sections == 0:
        raise ValueError('Đề chưa có phần nào (## Nghe / ## Đọc / …)')
    return title, total


def draw_images(body, stem):
    """Đổi dòng "Vẽ ảnh: <mô tả>" thành ảnh do Gemini vẽ (lưu exams/img/).
    Không vẽ được thì giữ mô tả dạng "Tranh: <mô tả>" (app hiện bằng chữ)."""
    if not any(DRAW.match(l.strip()) for l in body.split('\n')):
        return body, 0
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import ai_exam
    except Exception as e:
        print('Không nạp được ai_exam:', e)
        ai_exam = None
    out, made, n = [], 0, 0
    for line in body.split('\n'):
        m = DRAW.match(line.strip())
        if not m:
            out.append(line)
            continue
        desc = m.group(2).strip().replace('|', '/')
        n += 1
        got = None
        if ai_exam is not None and n <= MAX_DRAW and os.environ.get('GEMINI_API_KEY'):
            try:
                got = ai_exam.gen_image(desc)
            except Exception as e:
                print('Vẽ ảnh lỗi:', e)
        if got:
            rel = ai_exam.save_image(got[0], got[1], EXAMS, f'{stem}-{n}')
            out.append(f'Ảnh: {rel}')
            made += 1
        out.append(f'Tranh: {desc}')
    return '\n'.join(out), made


def slug(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return (s or 'de')[:50].strip('-')


# ---------------------------------------------------------------- Firebase

API = os.environ.get('FB_API_KEY', '')
DB = os.environ.get('FB_DB_URL', '').rstrip('/')


def http(url, body=None, method=None):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else None


def sign_in():
    r = http(f'https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API}', {
        'email': os.environ['FB_BOT_EMAIL'],
        'password': os.environ['FB_BOT_PASSWORD'],
        'returnSecureToken': True,
    })
    return r['idToken']


def main():
    if not (API and DB):
        print('Thiếu FB_API_KEY / FB_DB_URL (GitHub Secrets).')
        return 1
    tok = sign_in()
    subs = http(f'{DB}/submissions.json?auth={tok}') or {}
    if not subs:
        print('Không có đề mới.')
        return 0
    os.makedirs(EXAMS, exist_ok=True)
    today = time.strftime('%Y-%m-%d', time.gmtime(time.time() + 7 * 3600))
    per_user = {}
    added = []
    for sid, s in sorted(subs.items(), key=lambda kv: (kv[1] or {}).get('at', 0)):
        s = s or {}
        uid = str(s.get('uid', ''))
        by = re.sub(r'[\r\n]+', ' ', str(s.get('by', '')))[:40].strip()
        text = str(s.get('text', ''))
        status = {'at': int(time.time() * 1000), 'name': str(s.get('name', ''))[:80]}
        try:
            if not uid or not sid.startswith(uid + '_'):
                raise ValueError('Đề gửi sai cách.')
            per_user[uid] = per_user.get(uid, 0) + 1
            if per_user[uid] > PER_USER_PER_DAY:
                raise ValueError(f'Mỗi lượt chỉ nhận tối đa {PER_USER_PER_DAY} đề mỗi người.')
            if len(text) > MAX_LEN:
                raise ValueError('Đề quá dài.')
            title, n = check(text)
            if n < 3:
                raise ValueError('Đề cần ít nhất 3 câu trắc nghiệm.')
            base = f'cong-dong-{today}-{slug(title)}'
            path = f'{EXAMS}/{base}.md'
            k = 2
            while os.path.exists(path):
                path = f'{EXAMS}/{base}-{k}.md'
                k += 1
            # Ghi tên người đăng (app bỏ qua khoá lạ ở phần đầu đề).
            body = text.strip() + '\n'
            if by:
                lines = body.split('\n')
                idx = next((i for i, l in enumerate(lines) if l.startswith('# ')), 0)
                lines.insert(idx + 1, f'người đăng: {by}')
                body = '\n'.join(lines)
            body, pics = draw_images(body, os.path.basename(path)[:-3])
            with open(path, 'w', encoding='utf-8') as f:
                f.write(body)
            status.update(ok=True, file=path,
                          msg=f'Đã lên kho ({n} câu' + (f', {pics} ảnh' if pics else '') + ').')
            added.append(f'{path} ({by or uid[:6]})')
        except ValueError as e:
            status.update(ok=False, msg=str(e))
        if uid:
            try:
                http(f'{DB}/subStatus/{uid}/{sid}.json?auth={tok}', status, 'PUT')
            except urllib.error.HTTPError as e:
                print('Không ghi được trạng thái', sid, e.code)
        http(f'{DB}/submissions/{sid}.json?auth={tok}', None, 'DELETE')
        print(('✓ ' if status.get('ok') else '✗ ') + sid + ' — ' + status['msg'])
    with open(os.environ.get('GITHUB_OUTPUT', os.devnull), 'a') as f:
        f.write(f'added={len(added)}\n')
    return 0


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--check':
        # Kiểm tra một file tại chỗ: python3 tools/nhan_de.py --check exams/x.md
        print(check(open(sys.argv[2], encoding='utf-8').read()))
        sys.exit(0)
    sys.exit(main())
