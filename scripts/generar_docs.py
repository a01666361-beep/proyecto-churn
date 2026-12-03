"""Genera la documentación estática de CartPulse desde los archivos versionados."""
import argparse
import html
from pathlib import Path
import re
import shutil
from urllib.parse import quote, unquote, urlsplit

import mistune


ROOT = Path(__file__).resolve().parents[1]
GITHUB = "https://github.com/a01666361-beep/proyecto-churn"
PAGES = {
    "docs/index.md": "index.html",
    "docs/entregable-4.md": "entregable-4.html",
    "docs/entregable-3.md": "entregable-3.html",
    "negocio.md": "negocio.html",
    "graficas.md": "graficas.html",
    "acceso.md": "acceso.html",
    "contrato-prompt.md": "contrato-prompt.html",
    "contrato-datos.md": "contrato-datos.html",
    "investigacion/metricas.md": "metricas.html",
    "README.md": "manual.html",
}
EVIDENCE = {
    "docs/evidencias/02-wireframe-b1.png",
    "docs/evidencias/03-dashboard-final.png",
    "docs/evidencias/04-resumen-publicado-2026-12-02.jpg",
    "docs/evidencias/05-prueba-canada.png",
    "docs/evidencias/06-prueba-japon.png",
    "docs/evidencias/censo-actions-2026-11.csv",
}
CSS = """
:root { color-scheme: light; }
body { margin: 0; background: #f3f5f8; color: #24354b; font: 16px/1.65 system-ui, sans-serif; }
main { max-width: 1080px; margin: auto; padding: 32px; background: #fff; }
nav { padding-bottom: 14px; border-bottom: 3px solid #175b9d; }
a { color: #175b9d; overflow-wrap: anywhere; }
table { border-collapse: collapse; width: 100%; font-size: 15px; }
td, th { padding: 8px; border: 1px solid #d8e0ea; text-align: left; vertical-align: top; }
th { background: #193c68; color: #fff; }
img { max-width: 100%; height: auto; }
code { background: #f0f3f8; overflow-wrap: anywhere; }
h2 { border-top: 1px solid #ddd; padding-top: 16px; }
@media (max-width: 720px) { main { padding: 16px; } table { display: block; overflow: auto; } }
"""


class CartPulseRenderer(mistune.HTMLRenderer):
    def __init__(self, source, revision):
        super().__init__(escape=True)
        self.source = source
        self.revision = revision
        self.heading_ids = set()

    def heading(self, text, level, **attrs):
        title = html.unescape(re.sub(r"<[^>]+>", "", text)).lower().strip()
        slug = re.sub(r"[^\w -]", "", title).replace(" ", "-")
        heading_id = slug
        suffix = 1
        while heading_id in self.heading_ids:
            heading_id = f"{slug}-{suffix}"
            suffix += 1
        self.heading_ids.add(heading_id)
        return f'<h{level} id="{html.escape(heading_id, quote=True)}">{text}</h{level}>\n'

    def _resolve(self, url):
        parts = urlsplit(url)
        if parts.scheme or parts.netloc or not parts.path:
            return url
        absolute = (self.source.parent / unquote(parts.path)).resolve()
        relative = absolute.relative_to(ROOT).as_posix()
        if relative in PAGES:
            path = PAGES[relative]
        elif relative in EVIDENCE:
            path = relative.removeprefix("docs/")
        else:
            if not absolute.exists():
                raise FileNotFoundError(f"{self.source.relative_to(ROOT)} → {relative}")
            view = "tree" if absolute.is_dir() else "blob"
            path = f"{GITHUB}/{view}/{self.revision}/{quote(relative)}"
        return parts._replace(path=path).geturl()

    def link(self, text, url, title=None):
        return super().link(text, self._resolve(url), title)

    def image(self, text, url, title=None):
        return super().image(text, self._resolve(url), title)


def generate(output, revision):
    output.mkdir(parents=True, exist_ok=True)
    for source_name, target in PAGES.items():
        source = ROOT / source_name
        markdown = mistune.create_markdown(
            renderer=CartPulseRenderer(source, revision),
            plugins=["table", "url"],
        )
        content = source.read_text(encoding="utf-8")
        content = re.sub(r"\A---\n.*?\n---\n", "", content, count=1, flags=re.S)
        title_match = re.search(r"^# (.+)$", content, flags=re.M)
        title = html.escape(title_match.group(1) if title_match else source.stem)
        page = (
            '<!doctype html>\n<html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>{title} · CartPulse</title><style>{CSS}</style></head>\n"
            '<body><main><nav aria-label="Documentación">'
            '<a href="index.html">CartPulse Analytics</a> · '
            '<a href="entregable-4.html">Entregable 4</a></nav>\n'
            f"{markdown(content)}</main></body></html>\n"
        )
        (output / target).write_text(page, encoding="utf-8")

    for name in sorted(EVIDENCE):
        target = output / name.removeprefix("docs/")
        target.parent.mkdir(exist_ok=True)
        shutil.copy2(ROOT / name, target)
    (output / ".nojekyll").touch()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--revision", default="main", help="SHA para enlaces a archivos de GitHub")
    args = parser.parse_args()
    generate(args.output, args.revision)
