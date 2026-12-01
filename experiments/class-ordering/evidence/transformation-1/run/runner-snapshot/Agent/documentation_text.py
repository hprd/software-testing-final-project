"""Render documentation as readable text without rewriting its words."""
import re
from html.parser import HTMLParser


class TextRenderer(HTMLParser):
    # Unknown angle-bracket text (e.g. <clinit> or List<T>) is literal, not HTML.
    tags = set('a abbr acronym address area article aside audio b base bdi bdo big blockquote body br button canvas caption center cite code col colgroup data datalist dd del details dfn dialog div dl dt em embed fieldset figcaption figure font footer form h1 h2 h3 h4 h5 h6 head header hgroup hr html i iframe img input ins kbd label legend li link main map mark menu meta meter nav noscript object ol optgroup option output p param picture pre progress q rp rt ruby s samp script search section select slot small source span strike strong style sub summary sup table tbody td template textarea tfoot th thead time title tr track tt u ul var video wbr'.split())
    blocks = set('address blockquote br caption dd div dl dt h1 h2 h3 h4 h5 h6 hr li ol p pre table tbody td th thead tr ul'.split())

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden += 1
            return
        if tag not in self.tags:
            self.parts.append(self.get_starttag_text())
        elif tag in self.blocks:
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden = max(0, self.hidden - 1)
            return
        if tag not in self.tags:
            self.parts.append('</' + tag + '>')
        elif tag in self.blocks:
            self.parts.append('\n')

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)

    def handle_pi(self, data):
        # HTMLParser treats the wildcard in already-rendered Class<?> as a
        # processing instruction. Keep it when comparing plain-text quotes.
        self.parts.append('<?' + data + '>')


def plain_text(text):
    text = re.sub(r'^\s*/\*\*', '', text)
    text = re.sub(r'\*/\s*$', '', text)
    text = re.sub(r'(?m)^[ \t]*\*(?:[ \t]|$)', '', text)
    literals = []
    # Handle balanced inline Javadoc code/literal/link wrappers before HTML.
    pattern = re.compile(r'\{@(code|literal|link|linkplain)\s+')
    chunks, position = [], 0
    while match := pattern.search(text, position):
        depth, end = 1, match.end()
        while end < len(text) and depth:
            depth += (text[end] == '{') - (text[end] == '}')
            end += 1
        if depth:
            break  # Unknown/malformed markup stays visible rather than guessed.
        chunks.append(text[position:match.start()])
        value = text[match.end():end-1]
        if match.group(1) in ('link', 'linkplain'):
            nesting, split = 0, None
            for i, char in enumerate(value):
                nesting += (char == '(') - (char == ')')
                if char.isspace() and nesting == 0:
                    split = i
                    break
            if split is not None:
                value = value[split:].strip() or value[:split]
            chunks.append(value)
        else:
            token = '\ue000' + str(len(literals)) + '\ue001'
            literals.append(value)
            chunks.append(token)
        position = end
    chunks.append(text[position:])
    renderer = TextRenderer()
    renderer.feed(''.join(chunks))
    renderer.close()
    rendered = ''.join(renderer.parts)
    for i, value in enumerate(literals):
        rendered = rendered.replace('\ue000' + str(i) + '\ue001', value)
    return rendered.strip()
