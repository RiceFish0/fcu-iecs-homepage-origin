# -*- coding: utf-8 -*-
from urllib.parse import unquote

with open('index.html','r',encoding='utf-8') as f:
    s = f.read()

out = []
pos = 0
while True:
    a_idx = s.find('<a', pos)
    if a_idx == -1:
        out.append(s[pos:])
        break
    out.append(s[pos:a_idx])
    # find end of opening <a ...>
    a_end = s.find('>', a_idx)
    if a_end == -1:
        out.append(s[a_idx:])
        break
    a_tag = s[a_idx:a_end+1]
    # find href inside a_tag
    href = None
    href_idx = a_tag.find('href=')
    if href_idx != -1:
        q = a_tag[href_idx+5]
        if q in "'\"":
            start = href_idx+6
            end = a_tag.find(q, start)
            if end != -1:
                href = a_tag[start:end]
    # find closing </a>
    close_idx = s.find('</a>', a_end+1)
    if close_idx == -1:
        # no closing, append rest
        out.append(s[a_idx:])
        break
    inner = s[a_end+1:close_idx]
    new_inner = inner
    if href and href.startswith('/news/'):
        # derive title
        after = href[len('/news/'):]
        if after.endswith('/'):
            after = after[:-1]
        title = unquote(after)
        # strip file-like suffix
        for ext in ('.png','.jpg','.jpeg','.gif','.html'):
            if title.lower().endswith(ext):
                title = title[:-len(ext)]
        if not title:
            title = '·s»D'
        # find first <img in inner
        img_idx = inner.lower().find('<img')
        if img_idx != -1:
            gt = inner.find('>', img_idx)
            if gt != -1:
                img_tag = inner[img_idx:gt+1]
                # look for alt=""
                alt_pos = img_tag.lower().find('alt=')
                if alt_pos != -1:
                    # find quote char
                    q = img_tag[alt_pos+4]
                    if q in "'\"":
                        start = alt_pos+5
                        end = img_tag.find(q, start)
                        if end != -1:
                            new_img_tag = img_tag[:start] + title + img_tag[end:]
                        else:
                            new_img_tag = img_tag
                    else:
                        new_img_tag = img_tag
                else:
                    # insert before closing >
                    new_img_tag = img_tag[:-1] + ' alt="%s">' % title
                new_inner = inner[:img_idx] + new_img_tag + inner[gt+1:]
    out.append(a_tag + new_inner + '</a>')
    pos = close_idx + 4

new_s = ''.join(out)
with open('index_updated.html','w',encoding='utf-8') as f:
    f.write(new_s)
print('WROTE index_updated.html')
