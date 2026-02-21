from __future__ import annotations

import argparse
import html
import sys
from html.parser import HTMLParser
from pathlib import Path

try:
    import markdown as md_lib
except ImportError as exc:  # pragma: no cover - handled at runtime in CLI
    md_lib = None
    IMPORT_ERROR = exc
else:
    IMPORT_ERROR = None


class SimpleHTMLSanitizer(HTMLParser):
    """A lightweight allowlist sanitizer for generated HTML."""

    ALLOWED_TAGS = {
        "a",
        "blockquote",
        "br",
        "code",
        "em",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "hr",
        "img",
        "li",
        "ol",
        "p",
        "pre",
        "strong",
        "table",
        "thead",
        "tbody",
        "tr",
        "th",
        "td",
        "ul",
    }
    ALLOWED_ATTRS = {
        "a": {"href", "title"},
        "img": {"src", "alt", "title"},
        "code": {"class"},
    }
    VOID_TAGS = {"br", "hr", "img"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self._parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag not in self.ALLOWED_TAGS:
            return
        allowed_attrs = self.ALLOWED_ATTRS.get(tag, set())
        kept: list[str] = []
        for key, value in attrs:
            if key not in allowed_attrs:
                continue
            if value is None:
                continue
            kept.append(f' {key}="{html.escape(value, quote=True)}"')
        self._parts.append(f"<{tag}{''.join(kept)}>")

    def handle_endtag(self, tag: str) -> None:
        if tag in self.ALLOWED_TAGS and tag not in self.VOID_TAGS:
            self._parts.append(f"</{tag}>")

    def handle_data(self, data: str) -> None:
        self._parts.append(html.escape(data))

    def handle_entityref(self, name: str) -> None:
        self._parts.append(f"&{name};")

    def handle_charref(self, name: str) -> None:
        self._parts.append(f"&#{name};")

    def get_html(self) -> str:
        return "".join(self._parts)


def sanitize_html(value: str) -> str:
    parser = SimpleHTMLSanitizer()
    parser.feed(value)
    parser.close()
    return parser.get_html()


def convert_markdown(text: str) -> str:
    if md_lib is None:
        raise RuntimeError(
            "The 'markdown' package is required. Install it with: pip install markdown"
        ) from IMPORT_ERROR

    extensions = [
        "extra",  # includes fenced code and tables
        "sane_lists",
    ]
    return md_lib.markdown(text, extensions=extensions)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert Markdown to HTML from a file or direct text."
    )
    parser.add_argument("input_file", nargs="?", help="Path to an input .md file.")
    parser.add_argument("--text", help="Raw markdown text input.")
    parser.add_argument(
        "-o", "--output", help="Path to output .html file. If omitted, prints to stdout."
    )
    parser.add_argument(
        "--sanitize",
        action="store_true",
        help="Apply a basic HTML sanitizer to generated output.",
    )
    parser.add_argument(
        "--encoding",
        default="utf-8",
        help="File encoding for reading/writing. Default: utf-8",
    )
    args = parser.parse_args(argv)

    if bool(args.input_file) == bool(args.text):
        parser.error("Provide exactly one input source: positional input_file OR --text.")
    return args


def load_markdown_input(args: argparse.Namespace) -> str:
    if args.text is not None:
        return args.text

    path = Path(args.input_file)
    if not path.exists():
        raise FileNotFoundError(f"input file not found: {path}")
    if not path.is_file():
        raise IsADirectoryError(f"input path is not a file: {path}")
    return path.read_text(encoding=args.encoding)


def write_output(html_output: str, output_path: str | None, encoding: str) -> None:
    if output_path:
        Path(output_path).write_text(html_output, encoding=encoding)
    else:
        print(html_output)


def run(argv: list[str] | None = None) -> int:
    try:
        args = parse_args(argv)
        markdown_text = load_markdown_input(args)
        html_output = convert_markdown(markdown_text)
        if args.sanitize:
            html_output = sanitize_html(html_output)
        write_output(html_output, args.output, args.encoding)
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
