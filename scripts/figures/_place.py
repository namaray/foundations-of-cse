"""Puts generated figures into lessons. Safe to run again: a figure that is already in the
lesson (same id) is replaced where it stands, otherwise it is added next to its anchor text."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
from dg import figure  # noqa: E402

DOCS = ROOT / 'src/content/docs'


class Course:
    def __init__(self, slug):
        self.dir, self.count = DOCS / slug, 0

    def put(self, lesson, d, caption, legend=None, after=None, before=None, instead=None):
        """after / before / instead: text that appears exactly once in the lesson."""
        path = self.dir / f'{lesson}.md'
        text, html = path.read_text(), figure(d, caption, legend)
        old = re.compile(rf'^<figure class="diagram">.*aria-labelledby="{re.escape(d.id)}-t".*$', re.M)
        if old.search(text):
            text = old.sub(lambda _: html, text)
        else:
            anchor = after or before or instead
            if text.count(anchor) != 1:
                raise SystemExit(f'{lesson} / {d.id}: anchor found {text.count(anchor)} times: {anchor[:60]!r}')
            new = f'{anchor}\n\n{html}' if after else f'{html}\n\n{anchor}' if before else html
            text = text.replace(anchor, new)
        path.write_text(text)
        self.count += 1
