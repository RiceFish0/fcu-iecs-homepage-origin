# -*- coding: utf-8 -*-
import re
from urllib.parse import unquote

# Read index.html
path = r"d:\\C槽重要資料夾\\Desktop\\fcu-iecs-homepage-origin\\index.html"
with open(path, 'r', encoding='utf-8') as f:
    s = f.read()

# Pattern to find <a ... href="/news/..."> ... <img ... alt="..."> (captures img alt)
pattern = re.compile(r'<a\b[^>]*href="(?P<href>/news/[^"]+)"[^>]*>(?P<inner>.*?)</a>', re.I|re.S)

out = []
last_end = 0
for m in pattern.finditer(s):
    out.append(s[last_end:m.start()])
    href = m.group('href')
    inner = m.group('inner')
    after = href[len('/news/'):]
    if after.endswith('/'):
        after = after[:-1]
    title = unquote(after)
    title = re.sub(r'\.(png|jpg|jpeg|gif|html)$', '', title)
    title = title.split('?')[0]
    if not title:
        title = '新聞'
    title = title.replace('"','').replace("'", '')
    # replace first <img ...> tag's alt attribute inside inner without complex regex
    new_inner = inner
    img_idx = inner.lower().find('<img')
    if img_idx != -1:
        # find the end of the img tag
        gt_idx = inner.find('>', img_idx)
        if gt_idx != -1:
            img_tag = inner[img_idx:gt_idx+1]
            lower_tag = img_tag.lower()
            if 'alt=' in lower_tag:
                # replace existing alt value
                # find alt= position in original tag (case-sensitive preserved)
                alt_pos = re.search(r'\balt\s*=\s*("[^"]*"|\'[^']*\')', img_tag, re.I)
                if alt_pos:
                    span = alt_pos.span()
                    new_tag = img_tag[:span[0]] + 'alt="%s"' % title + img_tag[span[1]:]
                else:
                    new_tag = re.sub(r'\balt\s*=\s*("[^"]*"|\'[^']*\')', 'alt="%s"' % title, img_tag, flags=re.I)
            else:
                # insert alt before closing
                new_tag = img_tag[:-1] + ' alt="%s">' % title
            new_inner = inner[:img_idx] + new_tag + inner[gt_idx+1:]
    out.append(m.group(0).replace(inner, new_inner, 1))
    last_end = m.end()

out.append(s[last_end:])
new_s = ''.join(out)
print(new_s)
