import re
from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()

_INLINE_CODE_RE = re.compile(r"`([^`]+)`")


def _format_inline(text):
    """Escape text and convert `inline code` spans into <code> tags."""
    escaped = escape(text)
    return _INLINE_CODE_RE.sub(lambda m: f"<code>{m.group(1)}</code>", escaped)


@register.filter(name="render_lesson")
def render_lesson(value):
    """Safely render structured lesson text with headings, bullet lists, and code blocks."""
    if not value:
        return ""

    lines = value.replace("\r\n", "\n").split("\n")
    parts = []
    paragraph = []
    list_items = []
    in_code = False
    code_lines = []

    def flush_paragraph():
        if paragraph:
            parts.append(f"<p>{'<br>'.join(_format_inline(line) for line in paragraph)}</p>")
            paragraph.clear()

    def flush_list():
        if list_items:
            items_html = "".join(f"<li>{_format_inline(item)}</li>" for item in list_items)
            parts.append(f"<ul>{items_html}</ul>")
            list_items.clear()

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            flush_paragraph()
            flush_list()
            if in_code:
                parts.append(f"<pre><code>{escape(chr(10).join(code_lines))}</code></pre>")
                code_lines.clear()
                in_code = False
            else:
                in_code = True
            continue

        if in_code:
            code_lines.append(line)
            continue

        if not stripped:
            flush_paragraph()
            flush_list()
            continue

        if stripped.startswith("## "):
            flush_paragraph()
            flush_list()
            parts.append(f"<h3>{_format_inline(stripped[3:])}</h3>")
        elif stripped.startswith("- "):
            flush_paragraph()
            list_items.append(stripped[2:])
        else:
            flush_list()
            paragraph.append(line)

    if in_code and code_lines:
        parts.append(f"<pre><code>{escape(chr(10).join(code_lines))}</code></pre>")
    flush_paragraph()
    flush_list()
    return mark_safe("".join(parts))
