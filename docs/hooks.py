"""Build-time content for the documentation site (an MkDocs hook: see `hooks` in mkdocs.yml).

No page of the site is written by hand under docs/. Every page is made here, on each build, from files the
repository already has, so a release that regenerates seller/ and buyer/ needs no change to the site:

    index.md                  README.md
    changelog.md              CHANGELOG.md
    <side>/index.md           the package, its API classes, where the models are, authorization
    <side>/endpoints.md       the endpoint table of <side>/docs/README.md
    <side>/models.md          every model class of <side>/<package>/models/__init__.py, linked to its source
    <side>/<Name>Api.md       <side>/docs/<Name>Api.md

The navigation is built from the same listing, so a new API class gets its page and its entry by itself.

The generated Markdown is written to be read on GitHub. Three things are changed on the way in:
  - links: `../README.md…` (the generator's "back to" links, which assume its README sits one level up) go to the
    pages above; README links to files that are not pages go to GitHub;
  - headings: every method is a `# **name**` heading, a second, third, … page title; they become `##`, and
    the `###` headings under each method (Example, Parameters, …) are kept out of the search index;
  - placeholders such as `<domain>` in prose, which a browser would swallow as an unknown tag, are escaped.

Managed by tools/sdk-repo/seed.mjs in the Crossly monorepo: edits here are overwritten on the next seed.
"""

from __future__ import annotations

import logging
import re
from pathlib import Path

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File

log = logging.getLogger("mkdocs.hooks.crossly")

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/crossly-dev/crossly-python"
BRANCH = "main"
SIDES = (("seller", "Seller"), ("buyer", "Buyer"))
LINKS = (
    ("Crossly docs", "https://crossly.net/docs"),
    ("API quickstart", "https://crossly.net/docs/api-quickstart"),
)

# Tags that are meant as HTML when they appear in the Markdown (the README's centred header, <br>, …).
HTML_TAGS = frozenset(
    "a abbr b blockquote br code dd del details div dl dt em h1 h2 h3 h4 h5 h6 hr i img ins kbd li ol p picture pre "
    "s source span strong sub summary sup table tbody td th thead tr u ul".split()
)
_INLINE = re.compile(r"(`+)(.+?)\1|<(/?)([A-Za-z][\w.-]*)([^<>`\n]*)>")
_MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
_METHOD_HEADING = re.compile(r"^# (\*\*.+\*\*)\s*$")
_SUB_HEADING = re.compile(r"^### ([A-Za-z][A-Za-z ]*?)\s*$")
_MODEL_IMPORT =re.compile(r"^from \S+\.model\.(\w+)\.(\w+) import (\w+)\s*$")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def _prose(text: str, line_fn) -> str:
    """Apply `line_fn` to every line that is not inside a fenced code block."""
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append(line)
        else:
            out.append(line if fence else line_fn(line))
    return "\n".join(out)


def _escape_placeholders(line: str) -> str:
    def sub(m: re.Match) -> str:
        if m.group(1) or m.group(4).lower() in HTML_TAGS:
            return m.group(0)
        return f"&lt;{m.group(3)}{m.group(4)}{m.group(5)}&gt;"

    return _INLINE.sub(sub, line)


def _relink(line: str, resolve) -> str:
    def sub(m: re.Match) -> str:
        target = m.group(1)
        if target.startswith("#") or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:|^//", target):
            return m.group(0)
        return f"]({resolve(target)})"

    return _MD_LINK.sub(sub, line)


def _from_readme(target: str) -> str:
    """A relative link in the root README or CHANGELOG: a page of the site when there is one, else the file on GitHub."""
    path, _, fragment = target.partition("#")
    fragment = f"#{fragment}" if fragment else ""
    clean = path.strip("/")
    if clean == "CHANGELOG.md":
        return f"changelog.md{fragment}"
    if clean == "README.md":
        return f"index.md{fragment}"
    for side, _label in SIDES:
        if clean in (f"{side}/docs", f"{side}/docs/README.md", f"{side}/README.md"):
            return f"{side}/index.md"
        if clean.startswith(f"{side}/docs/") and (ROOT / clean).is_file():
            return f"{side}/{clean.rsplit('/', 1)[1]}{fragment}"
    if (ROOT / clean).is_dir():
        return f"{REPO}/tree/{BRANCH}/{clean}{fragment}"
    if (ROOT / clean).is_file():
        return f"{REPO}/blob/{BRANCH}/{clean}{fragment}"
    return target  # not in the repository: left as written, so the strict build reports it


def _from_api_page(target: str) -> str:
    """A relative link in <side>/docs/*.md. Links between the API pages already resolve and are kept."""
    path, _, fragment = target.partition("#")
    if path != "../README.md":
        return target
    if fragment == "documentation-for-api-endpoints":
        return "endpoints.md"
    if fragment == "documentation-for-models":
        return "models.md"
    # Section anchors of the generator's README (the authorization schemes) are on the index page; ids are lowercase.
    return f"index.md#{fragment.lower()}" if fragment else "index.md"


def _api_page(text: str) -> str:
    method = ["page"]

    def line_fn(line: str) -> str:
        m = _METHOD_HEADING.match(line)
        if m:
            method[0] = m.group(1).strip("*")
            return f"## {m.group(1)}"
        m = _SUB_HEADING.match(line)
        if m:
            # Example, Parameters, Return type, … repeat under every method. Written as HTML with
            # data-search-exclude, the search index holds one entry per method (name, signature, description)
            # instead of seven, and none of the example code.
            slug = re.sub(r"[^a-z0-9]+", "-", m.group(1).lower()).strip("-")
            return f'<h3 id="{method[0]}-{slug}" data-search-exclude>{m.group(1)}</h3>'
        line = line.replace("[[Back to top]](#) ", "").replace("[[Back to top]](#)", "")
        return _escape_placeholders(_relink(line, _from_api_page))

    return _prose(text, line_fn)


def _sections(text: str):
    """Split the generator's README at its `## ` headings: (intro, [(title, body), …])."""
    intro, sections, fence = [], [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and line.startswith("## "):
            sections.append((line[3:].strip(), []))
        elif sections:
            sections[-1][1].append(line)
        else:
            intro.append(line)
    return "\n".join(intro), [(title, "\n".join(body).strip()) for title, body in sections]


def _package(side: str) -> dict:
    """What <side>/ holds: distribution name and version (setup.py), the import package, its API pages."""
    base = ROOT / side
    docs = base / "docs"
    pages = sorted(p for p in docs.glob("*.md") if p.name != "README.md") if docs.is_dir() else []
    if not pages or not (docs / "README.md").is_file():
        raise PluginError(f"{side}/docs has no generated API pages: the documentation site cannot be built")
    setup = _read(base / "setup.py") if (base / "setup.py").is_file() else ""
    name = re.search(r'^NAME = "([^"]+)"', setup, re.M)
    version = re.search(r'^VERSION = "([^"]+)"', setup, re.M)
    modules = sorted(p.parent.parent.name for p in base.glob("*/api/__init__.py"))
    return {
        "side": side,
        "pages": pages,
        "name": name.group(1) if name else None,
        "version": version.group(1) if version else None,
        "module": modules[0] if modules else None,
    }


def _models(pkg: dict):
    """{area: [(Class, path in the repository)]} from the package's models/__init__.py, which imports every model."""
    areas: dict[str, list[tuple[str, str]]] = {}
    if not pkg["module"]:
        return areas
    index = ROOT / pkg["side"] / pkg["module"] / "models" / "__init__.py"
    if not index.is_file():
        return areas
    for line in _read(index).split("\n"):
        m = _MODEL_IMPORT.match(line)
        if m:
            area, module, cls = m.groups()
            areas.setdefault(area, []).append((cls, f"{pkg['side']}/{pkg['module']}/model/{area}/{module}.py"))
    return areas


def _side_pages(pkg: dict, label: str) -> dict[str, str]:
    side = pkg["side"]
    intro, sections = _sections(_read(ROOT / side / "docs" / "README.md"))
    by_title = dict(sections)
    titles = [t for t, _ in sections]
    out: dict[str, str] = {}

    counts = []
    for page in pkg["pages"]:
        text = _read(page)
        out[f"{side}/{page.name}"] = _api_page(text)
        counts.append((page.stem, sum(1 for line in text.split("\n") if _METHOD_HEADING.match(line))))

    # The API description the generator puts under its README title, up to its own boilerplate.
    description = intro.split("\n", 1)[1] if intro.startswith("# ") and "\n" in intro else ""
    description = description.split("This Python package is automatically generated", 1)[0].strip()

    facts = []
    if pkg["name"]:
        version = f" {pkg['version']}" if pkg["version"] else ""
        facts.append(f"| Package | [`{pkg['name']}`](https://pypi.org/project/{pkg['name']}/){version} on PyPI |")
        facts.append(f"| Install | `pip install {pkg['name']}` |")
    if pkg["module"]:
        facts.append(f"| Import | `import {pkg['module']}` |")
    facts.append(f"| Source | [{side}/]({REPO}/tree/{BRANCH}/{side}) |")

    areas = _models(pkg)
    model_count = sum(len(v) for v in areas.values())
    index = [
        f"# {label} API reference",
        "",
        description,
        "",
        "| | |",
        "|---|---|",
        *facts,
        "",
        "Install, a first call, errors, webhooks and retries are on the [home page](../index.md). Guides and the HTTP",
        f"API itself: [{LINKS[0][0]}]({LINKS[0][1]}) and the [{LINKS[1][0]}]({LINKS[1][1]}).",
        "",
        "## APIs",
        "",
        f"{len(counts)} API classes, {sum(n for _, n in counts)} methods. Each class has a page with every method, its",
        "parameters and an example; [All endpoints](endpoints.md) is one table of every method and its HTTP request.",
        "",
        "| Class | Methods |",
        "|---|---|",
        *(f"| [{name}]({name}.md) | {n} |" for name, n in counts),
        "",
        "## Models",
        "",
    ]
    if model_count:
        index += [f"{model_count} model classes in {len(areas)} areas: [All models](models.md), each linked to its source.", ""]
    if by_title.get("Where things are"):
        index += [_prose(by_title["Where things are"], _escape_placeholders), ""]
    if "Documentation For Authorization" in titles:
        # The schemes are the sections between this heading and "Author"; the API pages link to them by name.
        start = titles.index("Documentation For Authorization")
        end = titles.index("Author") if "Author" in titles[start:] else len(titles)
        index += ["## Authorization", "", by_title["Documentation For Authorization"], ""]
        for title, body in sections[start + 1 : end]:
            index += [f"### {title}", "", _prose(body, _escape_placeholders), ""]
    out[f"{side}/index.md"] = "\n".join(index)

    endpoints = by_title.get("Documentation for API Endpoints")
    if not endpoints:
        raise PluginError(f"{side}/docs/README.md has no 'Documentation for API Endpoints' section")
    out[f"{side}/endpoints.md"] = f"# All {side} endpoints\n\n" + _prose(endpoints, _escape_placeholders) + "\n"

    models = [
        f"# {label} models",
        "",
        f"{model_count} model classes in `{pkg['module']}.model`, by area. Each name links to its source file.",
        "",
    ]
    for area in sorted(areas):
        models += [f"## {area}", ""]
        models += [" · ".join(f"[`{cls}`]({REPO}/blob/{BRANCH}/{path})" for cls, path in sorted(areas[area])), ""]
    out[f"{side}/models.md"] = "\n".join(models)
    return out


def _site() -> tuple[dict[str, str], list]:
    """Every page of the site ({path under the docs dir: Markdown}) and the navigation over them."""
    pages = {
        "index.md": _prose(_read(ROOT / "README.md"), lambda l: _escape_placeholders(_relink(l, _from_readme))),
        "changelog.md": _prose(_read(ROOT / "CHANGELOG.md"), lambda l: _escape_placeholders(_relink(l, _from_readme))),
    }
    nav: list = [{"Home": "index.md"}]
    for side, label in SIDES:
        pkg = _package(side)
        pages.update(_side_pages(pkg, label))
        nav.append(
            {
                f"{label} API reference": [
                    f"{side}/index.md",
                    {"All endpoints": f"{side}/endpoints.md"},
                    {"All models": f"{side}/models.md"},
                    *({p.stem: f"{side}/{p.name}"} for p in pkg["pages"]),
                ]
            }
        )
    nav.append({"Changelog": "changelog.md"})
    nav += [{title: url} for title, url in LINKS]
    return pages, nav


_PAGES: dict[str, str] = {}


def on_config(config):
    global _PAGES
    _PAGES, config["nav"] = _site()
    return config


def on_files(files, config):
    for src_uri, content in _PAGES.items():
        files.append(File.generated(config, src_uri, content=content))
    log.info("crossly docs: %d pages generated from README.md, CHANGELOG.md and the seller/buyer docs", len(_PAGES))
    return files
