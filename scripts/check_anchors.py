import re
p='c:/Users/User/Desktop/fcu-iecs-homepage-origin/index.html'
s=open(p,encoding='utf-8').read()
pattern=re.compile(r'<a\b([^>]*)>(.*?)</a>',re.I|re.S)
results=[]
for m in pattern.finditer(s):
    attrs=m.group(1)
    inner=m.group(2)
    inner_no_comments=re.sub(r'<!--.*?-->', '', inner, flags=re.S)
    text=re.sub(r'<[^>]+>','',inner_no_comments).strip()
    img_alt=re.search(r'<img[^>]*alt=["\']([^"\']*)["\']', inner_no_comments, re.I)
    # check for accessible name on the anchor itself
    has_label = bool(re.search(r'aria-label=\"[^\"]+\"', attrs) or re.search(r"title=\'[^\']+\'", attrs) or re.search(r'title=\"[^\"]+\"', attrs) or re.search(r'aria-labelledby=\"[^\"]+\"', attrs))
    if not has_label and text=='' and (not img_alt or img_alt.group(1).strip()=='' ):
        start=m.start()
        lineno=s.count('\n',0,start)+1
        snippet=inner_no_comments.strip()[:160].replace('\n',' ')
        results.append((lineno,snippet))

print('FOUND',len(results),'anchors potentially missing accessible names')
for ln,sn in results:
    print(ln,':',sn)
