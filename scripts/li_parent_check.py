from html.parser import HTMLParser

class ParentTracker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.issues = []

    def handle_starttag(self, tag, attrs):
        # record position for start tag
        lineno, col = self.getpos()
        parent = self.stack[-1][0] if self.stack else None
        if tag == 'li':
            self.issues.append((lineno, parent))
        # push (tag, lineno)
        self.stack.append((tag, lineno))

    def handle_endtag(self, tag):
        # pop last matching tag
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                self.stack.pop(i)
                break


if __name__ == '__main__':
    p='c:/Users/User/Desktop/fcu-iecs-homepage-origin/index.html'
    s=open(p,encoding='utf-8').read()
    parser = ParentTracker()
    parser.feed(s)
    issues = parser.issues
    print('Found', len(issues), '<li> entries with their parent tags (None means no parent):')
    for ln, parent in issues:
        print('Line', ln, 'parent:', parent)
