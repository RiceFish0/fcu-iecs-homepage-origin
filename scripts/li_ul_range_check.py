import re
p='c:/Users/User/Desktop/fcu-iecs-homepage-origin/index.html'
s=open(p,encoding='utf-8').read()
# find all ul open tags
opens=[m.start() for m in re.finditer(r'<ul\b[^>]*>',s,re.I)]
closes=[m.start() for m in re.finditer(r'</ul>',s,re.I)]
# build ranges by matching opens to closes in order
ranges=[]
ci=0
for o in opens:
    # find the first close after o
    while ci < len(closes) and closes[ci] < o:
        ci+=1
    if ci < len(closes):
        ranges.append((o, closes[ci]+5))
        ci+=1

# find li positions
lis=[(m.start(), m.group(0)) for m in re.finditer(r'<li\b', s, re.I)]

def in_ranges(pos):
    for a,b in ranges:
        if a < pos < b:
            return True
    return False

print('Found',len(lis),'<li> tags')
not_in=[]
for pos,txt in lis:
    if not in_ranges(pos):
        lineno=s.count('\n',0,pos)+1
        snippet=s[pos:pos+120].split('>')[0]+'>'
        not_in.append((lineno,snippet))

print('Li tags not inside a <ul> range:', len(not_in))
for ln, sn in not_in:
    print(ln, sn)
