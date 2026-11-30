"""Assemble the course fragment and its figures into a standalone HTML page."""

import base64
from html import escape
from pathlib import Path
import re

if __package__:
    from .soc_common import CommandParser, day_sections, parse_html
else:
    from soc_common import CommandParser, day_sections, parse_html

TOKENS = re.compile(r"\{\{(TITLE|DAY_TABS|BODY|INTERNAL)\}\}")
FIGURE = re.compile(r"\{\{FIG:([^{}]+)\}\}")


class AssemblyError(ValueError):
    pass


def assemble(body: str, template: str, title: str, internal: str = "",
             figs: Path | None = None) -> str:
    days = [day for day, _ in day_sections(parse_html(body))]
    if not days or len(set(days)) != len(days):
        raise AssemblyError("正文：须包含至少一个每天面板，且数字编号不能重复")
    if TOKENS.findall(template).count("BODY") != 1 or TOKENS.findall(template).count("DAY_TABS") != 1:
        raise AssemblyError("模板：须各包含一个 {{BODY}} 和 {{DAY_TABS}} 占位符")
    if "{{TITLE}}" not in template or (internal.strip() and "{{INTERNAL}}" not in template):
        raise AssemblyError("模板：缺少标题或内部说明占位符")

    def figure_uri(match):
        filename = match[1]
        if (figs is None or "/" in filename or "\\" in filename
                or not filename.lower().endswith(".svg")):
            raise AssemblyError(f"插图 {filename}：请指定 --figs 并使用目录内的 SVG 文件名")
        try:
            data = (figs / filename).read_bytes()
        except FileNotFoundError as error:
            raise AssemblyError(f"插图 {filename}：在 {figs} 中找不到文件") from error
        return "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")

    values = {
        "TITLE": escape(title, quote=True),
        "DAY_TABS": "\n    ".join(
            f'<button class="tab" role="tab" data-go="{day}">第 {day} 天</button>' for day in days),
        "BODY": FIGURE.sub(figure_uri, body),
        "INTERNAL": internal.strip(),
    }
    result = TOKENS.sub(lambda match: values[match[1]], template)
    if "{{" in result:
        raise AssemblyError("页面：仍有未替换的占位符")
    if len(re.findall(r"</body\s*>", result, flags=re.IGNORECASE)) != 1:
        raise AssemblyError("页面：须恰好包含一个 </body>")
    return result


def main() -> None:
    parser = CommandParser(description="用模板组装每日学习版 HTML")
    for option in ("body", "template", "internal", "figs"):
        parser.add_argument(f"--{option}", type=Path, required=option in {"body", "template"})
    parser.add_argument("--title", required=True)
    parser.add_argument("-o", required=True, type=Path)
    args = parser.parse_args()
    try:
        body = args.body.read_text(encoding="utf-8")
        template = args.template.read_text(encoding="utf-8")
        internal = args.internal.read_text(encoding="utf-8") if args.internal else ""
        args.o.write_text(assemble(body, template, args.title, internal, args.figs), encoding="utf-8")
    except AssemblyError as error:
        parser.exit(1, f"错误 [B1] {error}\n")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
