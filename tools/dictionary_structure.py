"""Conservative, read-only HTML diagnostics for dictionary regression checks.

This is not an HTML conformance validator. Optional-end elements are ignored
when checking the required-tag stack. Balanced markup can still be assigned to
the wrong sense, so content-specific tests and reader checks remain necessary.
"""

from collections import Counter
from dataclasses import dataclass
from html.parser import HTMLParser
import re
from urllib.parse import unquote


VOID_TAGS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
})
OPTIONAL_END_TAGS = frozenset({
    "html", "head", "body", "p", "li", "dt", "dd", "rt", "rp", "optgroup",
    "option", "colgroup", "thead", "tbody", "tfoot", "tr", "td", "th",
})


@dataclass(frozen=True)
class _OpenTag:
    tag: str
    label: str
    context: str


class _Inspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.diagnostics: Counter[str] = Counter()
        self.stack: list[_OpenTag] = []
        self.anchors: Counter[str] = Counter()
        self.references: list[tuple[str, str]] = []
        self.nearest_anchor = ""

    def _context(self, extra: str = "") -> str:
        labels = [node.label for node in self.stack[-6:]]
        if extra:
            labels.append(extra)
        path = "/".join(labels) or "root"
        return f"path={path};anchor={self.nearest_anchor!r}"

    @staticmethod
    def _label(tag: str, attrs: dict[str, str | None]) -> str:
        label = tag
        if attrs.get("class"):
            label += "." + ".".join(attrs["class"].split())
        if attrs.get("id"):
            label += "#" + repr(attrs["id"])
        elif tag == "a" and attrs.get("name"):
            label += "[name=" + repr(attrs["name"]) + "]"
        return label

    def _attributes(self, tag: str, attributes: list[tuple[str, str | None]]) -> str:
        attrs = dict(attributes)
        label = self._label(tag, attrs)
        # An element's identical id/name pair defines one anchor.
        anchors = set()
        if attrs.get("id"):
            anchors.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            anchors.add(attrs["name"])
        for anchor in sorted(anchors):
            self.anchors[anchor] += 1
            if self.anchors[anchor] > 1:
                self.diagnostics[f"duplicate-anchor:{anchor!r}"] += 1
        if anchors:
            self.nearest_anchor = attrs.get("id") or attrs.get("name") or ""
        href = attrs.get("href") or ""
        if href.startswith("entry://#") and href[len("entry://#"):]:
            target = unquote(href[len("entry://#"):])
            self.references.append((target, self._context(label)))
        return label

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        label = self._attributes(tag, attrs)
        if tag not in VOID_TAGS and tag not in OPTIONAL_END_TAGS:
            self.stack.append(_OpenTag(tag, label, self._context(label)))

    def _in_foreign_content(self) -> bool:
        for node in reversed(self.stack):
            if node.tag in {"foreignobject", "desc", "title", "annotation-xml"}:
                return False
            if node.tag in {"svg", "math"}:
                return True
        return False

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        label = self._attributes(tag, attrs)
        if tag in VOID_TAGS or tag in {"svg", "math"} or self._in_foreign_content():
            return
        # In HTML, a slash does not close an ordinary nonvoid element.
        self.diagnostics[f"nonvoid-self-close:{tag};{self._context(label)}"] += 1
        if tag not in OPTIONAL_END_TAGS:
            self.stack.append(_OpenTag(tag, label, self._context(label)))

    def handle_endtag(self, tag: str) -> None:
        if tag in OPTIONAL_END_TAGS:
            return
        if tag in VOID_TAGS:
            self.diagnostics[f"void-close:{tag};{self._context()}"] += 1
            return
        matching_index = next(
            (index for index in range(len(self.stack) - 1, -1, -1)
             if self.stack[index].tag == tag),
            None,
        )
        if matching_index is None:
            self.diagnostics[f"unexpected-close:{tag};{self._context()}"] += 1
            return
        if matching_index != len(self.stack) - 1:
            top = self.stack[-1]
            self.diagnostics[
                f"crossed-close:{tag};expected={top.tag};{top.context}"
            ] += 1
        del self.stack[matching_index:]

    def finish(self) -> Counter[str]:
        # HTMLParser may otherwise turn an incomplete final tag into text.
        if re.match(r"</?[A-Za-z]", self.rawdata):
            self.diagnostics[f"incomplete-tag;{self._context()}"] += 1
        self.close()
        for node in self.stack:
            self.diagnostics[f"unclosed:{node.tag};{node.context}"] += 1
        for target, context in self.references:
            if target not in self.anchors:
                self.diagnostics[f"missing-local-anchor:{target!r};{context}"] += 1
        return self.diagnostics


def html_diagnostics(body: bytes) -> Counter[str]:
    """Return diagnostic fingerprints without changing input bytes.

    Fingerprints use tag/classes and nearby anchors, not line offsets. Existing
    defects therefore normally remain stable after a preceding text correction.
    Structurally indistinguishable repeated regions can share a fingerprint.
    """
    parser = _Inspector()
    parser.feed(body.decode("utf-8", errors="strict"))
    return parser.finish()


def new_html_diagnostics(before: bytes, after: bytes) -> list[str]:
    """Return only new diagnostics, retaining repeated occurrences."""
    added = html_diagnostics(after) - html_diagnostics(before)
    return sorted(added.elements())
