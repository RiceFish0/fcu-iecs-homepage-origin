import re
import os

root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
pattern = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.I | re.S)

problems = []
for dirpath, dirs, files in os.walk(root):
    for f in files:
        if f.lower().endswith('.html'):
            path = os.path.join(dirpath, f)
            with open(path, encoding='utf-8') as fh:
                s = fh.read()
            for m in pattern.finditer(s):
                attrs = m.group(1)
                inner = m.group(2)
                inner_no_comments = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
                text = re.sub(r'<[^>]+>', '', inner_no_comments).strip()
                img_alt = re.search(r'<img[^>]*alt=["\']([^"\']*)["\']', inner_no_comments, re.I)
                has_label = bool(re.search(r'aria-label\s*=\s*"[^"]+"', attrs) or re.search(r"title\s*=\s*'[^']+'", attrs) or re.search(r'title\s*=\s*"[^"]+"', attrs) or re.search(r'aria-labelledby\s*=\s*"[^"]+"', attrs))
                if not has_label and text == '' and (not img_alt or img_alt.group(1).strip() == ''):
                    start = m.start()
                    lineno = s.count('\n', 0, start) + 1
                    snippet = inner_no_comments.strip()[:160].replace('\n',' ')
                    rel = os.path.relpath(path, root).replace('\\','/')
                    problems.append((rel, lineno, snippet))

print('FOUND', len(problems), 'anchors potentially missing accessible names')
for rel, ln, sn in problems:
    print(rel + ':' + str(ln) + ':', sn)
