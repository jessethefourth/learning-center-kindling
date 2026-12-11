"""Turn lesson markdown into safe HTML (docs/SECURITY.md baseline #7).

Two layers, so one mistake isn't enough to let a script through:
1. markdown-it-py with `html: False`: raw HTML typed into a lesson (`<script>`,
   `<img onerror=...>`) is shown as text, not passed through as HTML.
2. nh3 (a sanitizer) then keeps only an allow-list of harmless tags and attributes, and only
   http/https/mailto links. Anything else is removed.

The browser shows the result with React's `dangerouslySetInnerHTML`. This is the one place the app
does that, and only with HTML that has been through both layers (see LessonBody.tsx).
"""

from functools import lru_cache
from pathlib import Path

import nh3
from markdown_it import MarkdownIt

from app.kb.loader import _read_text, split_frontmatter

ALLOWED_TAGS = {
    "p", "br", "hr", "h1", "h2", "h3", "h4", "h5", "h6", "strong", "em", "code", "pre",
    "blockquote", "ul", "ol", "li", "a", "table", "thead", "tbody", "tr", "th", "td", "del",
}  # fmt: skip
ALLOWED_ATTRIBUTES = {"a": {"href", "title"}, "th": {"align"}, "td": {"align"}}

_md = MarkdownIt("commonmark", {"html": False, "linkify": False, "typographer": False}).enable(
    ["table", "strikethrough"]
)


def render_markdown(text: str) -> str:
    """Markdown -> sanitized HTML."""
    html = _md.render(text)
    return nh3.clean(
        html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        url_schemes={"http", "https", "mailto"},
        link_rel="noopener noreferrer",
        strip_comments=True,
    )


@lru_cache(maxsize=256)
def render_file(path: Path) -> str:
    """Render a lesson file's body (frontmatter removed). Cached: lessons only change on restart."""
    _, body = split_frontmatter(_read_text(path))
    return render_markdown(body)
