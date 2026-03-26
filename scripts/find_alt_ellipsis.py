# -*- coding: utf-8 -*-
import re
path = 'index.html'
with open(path, 'r', encoding='utf-8') as f:
    s = f.read()
for m in re.finditer(r'(<a[^>]*href="(?P<href>/news/[^"]+)"[^>]*>.*?<img[^>]*alt="\.\.\."[^>]*>.*?</a>)', s, re.I|re.S):
    start = s.count('\n', 0, m.start()) + 1
    href = m.group('href')
    print(f"line {start}: {href}")
# Also find standalone img alt="..."
for m in re.finditer(r'(<img[^>]*alt="\.\.\."[^>]*>)', s, re.I|re.S):
    start = s.count('\n', 0, m.start()) + 1
    tag = m.group(0)
    print(f"img line {start}: {tag[:120]}")
