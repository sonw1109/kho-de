#!/usr/bin/env python3
"""Nhờ Gemini soạn đề tiếng Anh công sở rồi lưu thành file .md trong kho đề.

GitHub Actions chạy script này mỗi ngày (xem .github/workflows/ai-exams.yml).
Chạy tay trên máy:
    GEMINI_API_KEY=... python3 tools/ai_exam.py                 # theo ai-config.json
    GEMINI_API_KEY=... python3 tools/ai_exam.py --topic interview --level B2 --count 2
    python3 tools/ai_exam.py --from-json de.json --out /tmp     # chỉ chuyển JSON -> .md (không gọi AI)

Chỉ dùng thư viện có sẵn của Python 3. Có Pillow (pip install pillow) thì ảnh
được thu nhỏ và nén sang .webp cho nhẹ; không có thì lưu nguyên ảnh Gemini trả về.

Mỗi đề có một câu "nhìn ảnh" (kiểu TOEIC Part 1): Gemini vẽ ảnh, lưu vào
exams/img/, trong đề ghi "Ảnh: img/<tên>.webp". Vẽ không được (hết lượt, mô
hình vẽ ảnh chưa mở cho key) thì đề vẫn có ảnh ghép emoji ("Tranh: …").
Tắt vẽ ảnh: "anh": false trong ai-config.json.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOPICS = {
    'email': 'Email & lịch hẹn',
    'meeting': 'Họp & standup',
    'phone': 'Gọi điện',
    'customer': 'Khách hàng',
    'interview': 'Phỏng vấn',
    'presentation': 'Thuyết trình',
    'smalltalk': 'Chuyện phiếm với đồng nghiệp',
    'negotiation': 'Thương lượng',
}

SCHEMA = '''
{
 "title": "<tên đề tiếng Việt, ngắn>",
 "summary": "<1 câu tiếng Việt mô tả tình huống>",
 "minutes": 15,
 "sections": [
  {"type":"listening","title":"Nghe: Nhìn ảnh",
   "photo":{"prompt":"<ENGLISH, 2-3 sentences describing a realistic photo of a workplace scene related to the topic: who, doing what, which objects, where they are. Used to draw the photo>",
            "emoji":"<3-5 emoji tả cảnh trong ảnh>",
            "caption":"<1 câu tiếng Việt mô tả ảnh>"},
   "script":[{"who":"Narrator","text":"(A) <câu tả ảnh tiếng Anh>"},{"who":"Narrator","text":"(B) …"},{"who":"Narrator","text":"(C) …"},{"who":"Narrator","text":"(D) …"}],
   "questions":[{"q":"Câu nào mô tả đúng nhất bức ảnh?","options":["A","B","C","D"],"answer":<0-3>,"explain":"<tiếng Việt: vì sao câu đúng khớp ảnh, các câu sai ở đâu>"}]},
  {"type":"listening","title":"Nghe: <tình huống>",
   "script":[{"who":"<tên>","text":"<câu tiếng Anh>"}, ... 5-7 lượt],
   "questions":[{"q":"<câu hỏi tiếng Anh>","options":["A","B","C","D"],"answer":<0-3>,"explain":"<giải thích tiếng Việt, trích câu trong bài>"} x3]},
  {"type":"reading","title":"Đọc: <loại văn bản>",
   "passage":"<email/thông báo/tin nhắn công việc 80-150 từ, dùng \\n xuống dòng>",
   "questions":[ ...3 câu như trên ]},
  {"type":"language","title":"Từ & diễn đạt",
   "questions":[ ...5 câu về từ vựng/ngữ pháp/cách nói lịch sự nơi công sở; đề bài có thể bằng tiếng Việt ]},
  {"type":"writing","title":"Viết: <việc cần viết>",
   "task":"<đề bài tiếng Việt, nêu rõ số câu>","sample":"<bài mẫu tiếng Anh>","tips":["<cụm câu hữu ích>", ...3-4]},
  {"type":"speaking","title":"Nói: <tình huống>",
   "task":"<đề bài tiếng Việt, 30-45 giây>","sample":"<câu trả lời mẫu tiếng Anh>","tips":["..."]}
 ]
}'''

PART_PREFIX = {
    'listening': 'Nghe', 'reading': 'Đọc', 'language': 'Từ & diễn đạt',
    'writing': 'Viết', 'speaking': 'Nói',
}


# ------------------------------------------------------------------ Gemini

class GeminiError(Exception):
    pass


def report(level, msg):
    """In ra log; trên GitHub Actions còn hiện thành chú thích (annotation)."""
    print(msg, file=sys.stderr)
    if os.environ.get('GITHUB_ACTIONS'):
        one_line = str(msg).replace('%', '%25').replace('\r', '').replace('\n', '%0A')
        print(f'::{level}::{one_line}')


_MODEL = None
_CANDIDATES = None


def _post(url, key, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST', headers={
        'content-type': 'application/json', 'x-goog-api-key': key,
    })
    with urllib.request.urlopen(req, timeout=240) as r:
        return json.load(r)


def _ver(n):
    m = re.search(r'(\d+(?:\.\d+)?)', n)
    return (float(m.group(1)) if m else 0, 'preview' not in n and 'exp' not in n)


def _candidates(base, key, wanted):
    """Thứ tự thử: mô hình trong cấu hình -> các bản flash (mới -> cũ)
    -> các bản flash-lite (thường còn chỗ khi bản chính quá tải)."""
    order = [wanted]
    try:
        req = urllib.request.Request(f'{base}/models?pageSize=200', headers={'x-goog-api-key': key})
        with urllib.request.urlopen(req, timeout=60) as r:
            models = json.load(r).get('models', [])
        names = [m['name'].split('/')[-1] for m in models
                 if 'generateContent' in m.get('supportedGenerationMethods', [])]
        ok = [n for n in names if 'flash' in n and not any(
            x in n for x in ('image', 'tts', 'live', 'audio', 'thinking', 'exp'))]
        flash = sorted([n for n in ok if 'lite' not in n], key=_ver, reverse=True)
        lite = sorted([n for n in ok if 'lite' in n], key=_ver, reverse=True)
        order += flash + lite
    except Exception as e:
        report('warning', f'Không lấy được danh sách mô hình: {e}')
    seen, out = set(), []
    for n in order:
        if n and n not in seen:
            seen.add(n)
            out.append(n)
    return out


def gemini(system, prompt, max_tokens=16384):
    global _MODEL
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not key:
        raise GeminiError('Thiếu GEMINI_API_KEY (Settings → Secrets and variables → Actions).')
    base = os.environ.get('GEMINI_BASE_URL', 'https://generativelanguage.googleapis.com/v1beta')
    if _MODEL is None:
        _MODEL = os.environ.get('GEMINI_MODEL', '').strip() or CONFIG.get('model') or 'gemini-3.8-flash'
    body = {
        'systemInstruction': {'parts': [{'text': system}]},
        'contents': [{'role': 'user', 'parts': [{'text': prompt}]}],
        'generationConfig': {
            'maxOutputTokens': max_tokens,
            'responseMimeType': 'application/json',
            'temperature': 0.9,
            # Bớt "suy nghĩ" để dành chỗ cho nội dung đề (mô hình cũ không nhận -> bỏ).
            'thinkingConfig': {'thinkingLevel': 'low'},
        },
    }
    global _CANDIDATES
    if _CANDIDATES is None:
        _CANDIDATES = _candidates(base, key, _MODEL)
    wait0 = float(os.environ.get('GEMINI_RETRY_WAIT', '15'))
    data, last = None, ''
    for model in [_MODEL] + [m for m in _CANDIDATES if m != _MODEL]:
        for tryno in range(2):  # mỗi mô hình thử tối đa 2 lần
            try:
                data = _post(f'{base}/models/{model}:generateContent', key, body)
                break
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors='replace')[:400]
                last = f'{model}: {e.code}'
                if e.code == 400 and 'think' in detail.lower() and 'thinkingConfig' in body['generationConfig']:
                    body['generationConfig'].pop('thinkingConfig')
                    continue
                if e.code in (401, 403):
                    raise GeminiError(f'GEMINI_API_KEY sai hoặc chưa bật Gemini API ({e.code}). {detail}')
                if e.code in (500, 502, 503, 504) and tryno == 0:
                    report('warning', f'{model} đang quá tải ({e.code}), thử lại sau {wait0:.0f} giây…')
                    time.sleep(wait0)
                    continue
                # 404 (không có), 429 (hết lượt của mô hình này), quá tải lần 2 -> mô hình khác
                report('warning', f'{model}: lỗi {e.code} → thử mô hình khác.')
                break
            except (urllib.error.URLError, TimeoutError) as e:
                last = f'{model}: {e}'
                report('warning', f'{model}: mạng lỗi ({e}) → thử mô hình khác.')
                break
        if data is not None:
            if model != _MODEL:
                report('notice', f'Dùng mô hình {model} (mô hình chính đang bận).')
            _MODEL = model
            break
    if data is None:
        raise GeminiError(f'Mọi mô hình Gemini đều đang bận hoặc hết lượt (lần cuối: {last}). '
                          'Lịch chạy sau sẽ tự thử lại.')
    cand = (data.get('candidates') or [{}])[0]
    parts = (cand.get('content') or {}).get('parts') or []
    text = ''.join(p.get('text', '') for p in parts if not p.get('thought'))
    start, end = text.find('{'), text.rfind('}')
    if start < 0 or end <= start:
        raise ValueError(f"AI không trả về JSON (finishReason={cand.get('finishReason')})")
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON của AI bị lỗi/cụt (finishReason={cand.get('finishReason')}): {e}")


def generate(topic, level):
    system = ('You are an experienced Business English teacher writing practice tests '
              'for Vietnamese office workers. Output ONLY valid JSON.')
    prompt = (f'Tạo 1 đề luyện tiếng Anh giao tiếp công sở, chủ đề "{TOPICS.get(topic, topic)}", '
              f'trình độ CEFR {level}. Tình huống thực tế, tên người và công ty tự đặt, '
              'khác với các đề phổ biến. Mỗi câu trắc nghiệm có đúng 1 đáp án đúng, 3 phương án '
              'sai hợp lý; vị trí đáp án đúng thay đổi giữa các câu. Kiểm tra kỹ đáp án khớp với '
              'lời thoại/bài đọc. Phần "Nghe: Nhìn ảnh" giống TOEIC Part 1: 4 câu (A)-(D) ở '
              'thì hiện tại tiếp diễn hoặc bị động, chỉ đúng 1 câu khớp chính xác với ảnh '
              '(photo.prompt); 3 câu sai nhắc tới người/vật có thể có nhưng sai hành động, vị '
              'trí hoặc đồ vật. Mọi chi tiết của câu đúng phải có trong photo.prompt. '
              f'Trả về JSON đúng mẫu:\n{SCHEMA}')
    j = gemini(system, prompt)
    j['topic'], j['level'] = topic, level
    return j


def verify(exam):
    """AI soát lại đáp án: sửa câu sai, bỏ câu mơ hồ."""
    items = []
    for si, s in enumerate(exam['sections']):
        ctx = ('\n'.join(f"{l['who']}: {l['text']}" for l in s.get('script', []))
               or s.get('passage', ''))
        if isinstance(s.get('photo'), dict):
            ctx = f"PHOTO SHOWS: {s['photo'].get('prompt', '')}\n{ctx}"
        for qi, q in enumerate(s.get('questions', [])):
            items.append({'id': f'{si}.{qi}', 'context': ctx, 'question': q['q'],
                          'options': q['options'], 'marked': q['answer']})
    if not items:
        return exam, 0, 0
    res = gemini(
        'You are a meticulous English test reviewer. Output ONLY valid JSON.',
        'Check each multiple-choice question. "marked" is the index (0-based) of the answer '
        'the author marked as correct. A question is OK only if exactly one option is clearly '
        'correct (based on the context if given) and it is the marked one.\n'
        'Return {"results":[{"id":"…","ok":true|false,"correct":<index or -1 if ambiguous>}]}\n'
        f'Questions:\n{json.dumps(items, ensure_ascii=False)}', 4096)
    verdict = {r['id']: r.get('correct', -1) for r in res.get('results', []) if r.get('ok') is False}
    fixed = dropped = 0
    for si, s in enumerate(exam['sections']):
        keep = []
        for qi, q in enumerate(s.get('questions', [])):
            v = verdict.get(f'{si}.{qi}')
            if v is None:
                keep.append(q)
            elif isinstance(v, int) and 0 <= v < len(q['options']):
                q['answer'] = v
                fixed += 1
                keep.append(q)
            else:
                dropped += 1
        if s['type'] in ('listening', 'reading', 'language') and not keep:
            raise ValueError(f"Phần {s.get('title')} không đạt sau khi soát")
        if 'questions' in s:
            s['questions'] = keep
    return exam, fixed, dropped


# ------------------------------------------------------------- vẽ ảnh

_IMG_MODELS = None


def _image_models(base, key):
    """Mô hình Gemini vẽ được ảnh (tên có "image"), mới -> cũ, bản flash trước."""
    wanted = os.environ.get('GEMINI_IMAGE_MODEL', '').strip() or CONFIG.get('model_anh', '')
    out = [wanted] if wanted else []
    try:
        req = urllib.request.Request(f'{base}/models?pageSize=200', headers={'x-goog-api-key': key})
        with urllib.request.urlopen(req, timeout=60) as r:
            models = json.load(r).get('models', [])
        names = [m['name'].split('/')[-1] for m in models
                 if 'generateContent' in m.get('supportedGenerationMethods', [])
                 and 'image' in m['name'] and 'gemini' in m['name']]
        names.sort(key=lambda n: (_ver(n), 'flash' in n), reverse=True)
        out += names
    except Exception as e:
        report('warning', f'Không lấy được danh sách mô hình vẽ ảnh: {e}')
    if not out:
        out = ['gemini-2.5-flash-image']
    return list(dict.fromkeys(out))


def gen_image(prompt):
    """Nhờ Gemini vẽ ảnh. Trả về (bytes, mime) hoặc None."""
    global _IMG_MODELS
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    base = os.environ.get('GEMINI_BASE_URL', 'https://generativelanguage.googleapis.com/v1beta')
    if not key:
        return None
    if _IMG_MODELS is None:
        _IMG_MODELS = _image_models(base, key)
    text = ('Photorealistic photograph in the style of a TOEIC Part 1 test photo, natural light, '
            'landscape 4:3, everyday people, no text, no letters, no logos, no watermark. '
            f'Scene: {prompt}')
    for model in list(_IMG_MODELS):
        for modalities in (['IMAGE'], ['TEXT', 'IMAGE']):
            body = {'contents': [{'role': 'user', 'parts': [{'text': text}]}],
                    'generationConfig': {'responseModalities': modalities}}
            try:
                data = _post(f'{base}/models/{model}:generateContent', key, body)
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors='replace')[:300]
                if e.code == 400 and 'modalit' in detail.lower():
                    continue  # thử kiểu yêu cầu khác
                report('warning', f'Vẽ ảnh bằng {model}: lỗi {e.code} {detail[:160]}')
                break
            except (urllib.error.URLError, TimeoutError) as e:
                report('warning', f'Vẽ ảnh bằng {model}: mạng lỗi ({e})')
                break
            for c in data.get('candidates') or []:
                for part in (c.get('content') or {}).get('parts') or []:
                    inline = part.get('inlineData') or part.get('inline_data')
                    if inline and inline.get('data'):
                        import base64
                        _IMG_MODELS = [model] + [m for m in _IMG_MODELS if m != model]
                        return base64.b64decode(inline['data']), inline.get('mimeType', 'image/png')
            break
    return None


def save_image(raw, mime, folder, stem):
    """Lưu ảnh vào <folder>/img/. Có Pillow thì thu nhỏ (rộng ≤ 960) + .webp."""
    img_dir = os.path.join(folder, 'img')
    os.makedirs(img_dir, exist_ok=True)
    try:
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        if im.width > 960:
            im = im.resize((960, round(im.height * 960 / im.width)))
        name = f'{stem}.webp'
        im.save(os.path.join(img_dir, name), 'WEBP', quality=72, method=6)
    except ImportError:
        ext = {'image/jpeg': 'jpg', 'image/webp': 'webp'}.get(mime, 'png')
        name = f'{stem}.{ext}'
        with open(os.path.join(img_dir, name), 'wb') as f:
            f.write(raw)
    return f'img/{name}'


def add_images(exam, folder, stem):
    """Vẽ ảnh cho các phần có "photo"; ghi đường dẫn vào s['image']."""
    if CONFIG.get('anh', True) is False:
        return 0
    made = 0
    for i, s in enumerate(exam['sections']):
        ph = s.get('photo')
        if not isinstance(ph, dict) or not ph.get('prompt'):
            continue
        try:
            got = gen_image(ph['prompt'])
            if got is None:
                report('warning', 'Chưa vẽ được ảnh → dùng ảnh ghép emoji.')
                continue
            s['image'] = save_image(got[0], got[1], folder, f'{stem}-{i + 1}')
            made += 1
        except Exception as e:  # vẽ ảnh lỗi không được làm hỏng cả đề
            report('warning', f'Vẽ ảnh lỗi ({e}) → dùng ảnh ghép emoji.')
    return made


# ------------------------------------------------------------- JSON -> .md

def validate(exam):
    types = [s.get('type') for s in exam.get('sections', [])]
    if not exam.get('title') or not types:
        raise ValueError('Đề thiếu tên hoặc trống')
    for s in exam['sections']:
        if s['type'] not in PART_PREFIX:
            raise ValueError(f"Phần lạ: {s['type']}")
        if s['type'] in ('writing', 'speaking'):
            if not s.get('task') or not s.get('sample'):
                raise ValueError(f"Phần {s['type']} thiếu đề hoặc bài mẫu")
            continue
        if s['type'] == 'listening' and not s.get('script'):
            raise ValueError('Phần nghe thiếu lời thoại')
        if not s.get('questions'):
            raise ValueError(f"Phần {s['type']} không có câu hỏi")
        for q in s['questions']:
            if len(q.get('options', [])) < 2 or not (0 <= int(q['answer']) < len(q['options'])):
                raise ValueError(f"Câu hỏi lỗi: {q.get('q')}")


def one(s):
    return re.sub(r'\s*\n\s*', ' ', str(s)).strip()


def to_markdown(exam):
    out = [f"# {one(exam['title'])}",
           f"trình độ: {exam.get('level', 'B1')}",
           f"thời gian: {exam.get('minutes', 15)}",
           f"chủ đề: {exam.get('topic', 'work')}"]
    if exam.get('summary'):
        out.append(f"mô tả: {one(exam['summary'])}")
    for s in exam['sections']:
        prefix = PART_PREFIX[s['type']]
        title = one(s.get('title') or prefix)
        if not title.lower().startswith(prefix.split(' ')[0].lower()):
            title = f'{prefix}: {title}'
        out += ['', f'## {title}']
        if s.get('image'):
            out.append(f"Ảnh: {s['image']}")
        ph = s.get('photo') if isinstance(s.get('photo'), dict) else None
        if ph and (ph.get('emoji') or ph.get('caption')):
            emoji = re.sub(r'[\w|]', '', str(ph.get('emoji', ''))).strip()
            cap = one(ph.get('caption', '')).replace('|', '/')
            if emoji:
                out.append(f'Tranh: {emoji}' + (f' | {cap}' if cap else ''))
            elif cap:
                out.append(f'Tranh: {cap}')
        if s['type'] == 'listening':
            for l in s['script']:
                who = re.sub(r'[:?+\-=#]', '', str(l.get('who', ''))).strip() or 'Speaker'
                out.append(f"{who}: {one(l['text'])}")
        if s['type'] == 'reading':
            for line in str(s.get('passage', '')).split('\n'):
                line = line.rstrip()
                out.append(' ' + line if line.startswith(('?', '#')) else line)
        if s['type'] in ('writing', 'speaking'):
            out.append(f"Đề: {one(s['task'])}")
            out.append(f"Mẫu: {str(s['sample']).strip()}")
            if s.get('tips'):
                out.append('Gợi ý: ' + ' | '.join(one(t).replace('|', '/') for t in s['tips']))
        for q in s.get('questions', []):
            out += ['', f"? {one(q['q'])}"]
            for i, o in enumerate(q['options']):
                out.append(f"{'+' if i == int(q['answer']) else '-'} {one(o)}")
            if q.get('explain'):
                out.append(f"= {one(q['explain'])}")
    return '\n'.join(out) + '\n'


def file_name(exam, now):
    topic = re.sub(r'[^a-z0-9]+', '-', str(exam.get('topic', 'work')).lower())
    return f"ai-{now:%Y-%m-%d-%H%M}-{topic}-{str(exam.get('level', 'b1')).lower()}.md"


# --------------------------------------------------------------------- main

def load_config():
    p = os.path.join(ROOT, 'ai-config.json')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    return {}


CONFIG = load_config()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--count', type=int, help='số đề (mặc định theo ai-config.json)')
    ap.add_argument('--topic', help='chủ đề: ' + ', '.join(TOPICS))
    ap.add_argument('--level', help='A2 / B1 / B2')
    ap.add_argument('--out', help='thư mục lưu (mặc định exams/ hoặc cho-duyet/)')
    ap.add_argument('--from-json', help='chỉ chuyển một file đề JSON sang .md, không gọi AI')
    a = ap.parse_args()

    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=7)))
    review = bool(CONFIG.get('duyet_truoc', False))
    out_dir = a.out or os.path.join(ROOT, 'cho-duyet' if review else 'exams')
    os.makedirs(out_dir, exist_ok=True)

    if a.from_json:
        with open(a.from_json, encoding='utf-8') as f:
            exam = json.load(f)
        validate(exam)
        path = os.path.join(out_dir, file_name(exam, now))
        with open(path, 'w', encoding='utf-8') as f:
            f.write(to_markdown(exam))
        print(path)
        return

    # Lịch chạy nhiều lần/ngày để chống Gemini quá tải: hôm nay có đề rồi thì thôi.
    if os.environ.get('GITHUB_EVENT_NAME') == 'schedule':
        prefix = f'ai-{now:%Y-%m-%d}-'
        if any(f.startswith(prefix) for f in os.listdir(out_dir)):
            report('notice', 'Hôm nay đã có đề mới, bỏ qua lần chạy này.')
            return
    count = a.count or int(CONFIG.get('de_moi_ngay', 1))
    topics = [a.topic] if a.topic else (CONFIG.get('chu_de') or list(TOPICS))
    levels = [a.level] if a.level else (CONFIG.get('trinh_do') or ['B1'])
    day = now.timetuple().tm_yday
    made = 0
    for i in range(count):
        topic = topics[(day * count + i) % len(topics)]
        level = levels[(day + i) % len(levels)]
        for attempt in range(2):
            try:
                exam = generate(topic, level)
                validate(exam)
                exam, fixed, dropped = verify(exam)
                validate(exam)
                break
            except GeminiError as e:
                report('error', str(e))
                sys.exit(1)
            except (ValueError, KeyError, TypeError, IndexError, json.JSONDecodeError) as e:
                report('warning', f'Đề {topic}/{level}, lần {attempt + 1} chưa đạt: {e}')
                exam = None
        if exam is None:
            continue
        name = file_name(exam, now + dt.timedelta(minutes=i))
        pics = add_images(exam, out_dir, name[:-3])
        with open(os.path.join(out_dir, name), 'w', encoding='utf-8') as f:
            f.write(to_markdown(exam))
        made += 1
        report('notice', f'✓ {name}: {exam["title"]} ({topic}, {level}) — AI sửa {fixed}, bỏ {dropped} câu'
               + (f', vẽ {pics} ảnh' if pics else ''))
    if made == 0:
        report('error', 'Không tạo được đề nào (xem các cảnh báo phía trên).')
        sys.exit(1)
    if os.environ.get('GITHUB_ACTIONS'):
        print(f'::notice::Đã tạo {made} đề mới.')


if __name__ == '__main__':
    main()
