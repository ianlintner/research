#!/usr/bin/env python3
"""Zero-dependency static site generator for Ian Lintner's research archive.

Reads papers/<slug>/paper.md (with YAML-style frontmatter), copies local figures
and data artifacts, renders clean semantic HTML + Atom feed into _site/.

Usage:
    python3 scripts/build_site.py --out _site
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import shutil
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

SITE_TITLE = "Ian Lintner — Research"
SITE_OWNER = "Ian Lintner"
SITE_URL = "https://ianlintner.github.io/research"
REPO_URL = "https://github.com/ianlintner/research"
BASE_PATH = "/research"

REPO_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = REPO_ROOT / "papers"
STATIC_DIR = REPO_ROOT / "static"

INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
INLINE_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
INLINE_BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
INLINE_ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+?)\*(?!\*)")
INLINE_CITE_RE = re.compile(r"\[(\d{1,3})\]")
SOURCE_LINE_RE = re.compile(r"^\[(\d{1,3})\]\s+(https?://\S+)\s*(?:—|-)\s*(.+)$")
TABLE_SEP_RE = re.compile(r"^\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?$")


@dataclass
class Paper:
    slug: str
    title: str
    date: str
    summary: str
    kind: str
    authors: str
    meta: str
    body_md: str
    source_dir: Path
    artifacts: list[tuple[str, str]] = field(default_factory=list)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^a-z0-9\s-]", "", text.lower()).strip()
    return re.sub(r"[\s-]+", "-", cleaned) or "section"


def parse_frontmatter(raw: str) -> tuple[dict[str, str], list[tuple[str, str]], str]:
    """Parse simple key: value YAML frontmatter plus optional artifacts list."""
    if not raw.startswith("---\n"):
        return {}, [], raw
    end = raw.find("\n---\n", 4)
    if end < 0:
        return {}, [], raw
    fm_text = raw[4:end]
    body = raw[end + 5 :]
    meta: dict[str, str] = {}
    artifacts: list[tuple[str, str]] = []
    in_artifacts = False
    for line in fm_text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.strip() == "artifacts:":
            in_artifacts = True
            continue
        if in_artifacts and line.startswith("  - "):
            entry = line[4:].strip()
            if "|" in entry:
                label, rel = [p.strip() for p in entry.split("|", 1)]
            else:
                label, rel = Path(entry).name, entry
            artifacts.append((label, rel))
            continue
        in_artifacts = False
        if ":" in line:
            key, val = line.split(":", 1)
            val = val.strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                val = val[1:-1]
            meta[key.strip()] = val
    return meta, artifacts, body


def render_inline(text: str, link_citations: bool = True) -> str:
    """Render inline markdown safely while preserving TeX math and inline code."""
    placeholders: list[str] = []

    def _stash(html_fragment: str) -> str:
        idx = len(placeholders)
        placeholders.append(html_fragment)
        return f"\x00PH{idx}\x00"

    # Stash inline code first so formatting inside backticks is untouched
    def _code_sub(match: re.Match[str]) -> str:
        return _stash(f"<code>{esc(match.group(1))}</code>")

    work = INLINE_CODE_RE.sub(_code_sub, text)

    # Stash $...$ math spans so asterisks/underscores inside TeX stay intact
    def _math_sub(match: re.Match[str]) -> str:
        return _stash(esc(match.group(0)))

    work = re.sub(r"\$\$.+?\$\$", _math_sub, work)
    work = re.sub(r"(?<!\\)\$(?!\s)([^$\n]+?)(?<!\s)\$", _math_sub, work)

    # Stash markdown links
    def _link_sub(match: re.Match[str]) -> str:
        label = esc(match.group(1))
        href = esc(match.group(2).strip())
        return _stash(f'<a href="{href}">{label}</a>')

    work = INLINE_LINK_RE.sub(_link_sub, work)

    work = esc(work)
    work = INLINE_BOLD_RE.sub(r"<strong>\1</strong>", work)
    work = INLINE_ITALIC_RE.sub(r"<em>\1</em>", work)

    if link_citations:
        def _cite_sub(match: re.Match[str]) -> str:
            num = match.group(1)
            return f'<a class="cite-ref" href="#src-{num}">[{num}]</a>'

        work = INLINE_CITE_RE.sub(_cite_sub, work)

    for idx, frag in enumerate(placeholders):
        work = work.replace(f"\x00PH{idx}\x00", frag)
    return work


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def render_markdown(md: str) -> tuple[str, list[tuple[str, str]]]:
    """Convert paper markdown to semantic HTML and return (html, h2_toc)."""
    lines = md.splitlines()
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    used_ids: set[str] = set()
    i = 0
    n = len(lines)

    def _unique_id(title: str) -> str:
        base = slugify(title)
        candidate = base
        k = 2
        while candidate in used_ids:
            candidate = f"{base}-{k}"
            k += 1
        used_ids.add(candidate)
        return candidate

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{esc(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{esc('\n'.join(code_lines))}</code></pre>")
            continue

        # Horizontal rule
        if stripped in ("---", "***", "___"):
            out.append("<hr>")
            i += 1
            continue

        # Standalone figure: ![caption](path)
        img_match = INLINE_IMG_RE.fullmatch(stripped)
        if img_match:
            alt = img_match.group(1).strip()
            src = img_match.group(2).strip()
            cap = f"<figcaption>{esc(alt)}</figcaption>" if alt else ""
            out.append(
                f'<figure><img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">{cap}</figure>'
            )
            i += 1
            continue

        # Headings (skip top-level H1 since paper header renders title)
        if stripped.startswith("# "):
            i += 1
            continue
        if stripped.startswith("## "):
            heading_text = stripped[3:].strip()
            hid = _unique_id(heading_text)
            toc.append((hid, heading_text))
            out.append(f'<h2 id="{hid}">{render_inline(heading_text, link_citations=False)}</h2>')
            i += 1
            continue
        if stripped.startswith("### "):
            heading_text = stripped[4:].strip()
            hid = _unique_id(heading_text)
            out.append(f'<h3 id="{hid}">{render_inline(heading_text, link_citations=False)}</h3>')
            i += 1
            continue

        # Reference block: consecutive [N] https://... — Title lines
        if SOURCE_LINE_RE.match(stripped):
            items_html: list[str] = []
            while i < n and SOURCE_LINE_RE.match(lines[i].strip()):
                m = SOURCE_LINE_RE.match(lines[i].strip())
                assert m is not None
                num, url, desc = m.group(1), m.group(2), m.group(3)
                items_html.append(
                    f'<li id="src-{num}"><span class="src-num">[{num}]</span>'
                    f'<span><a href="{esc(url)}" rel="noopener noreferrer">{esc(desc)}</a> '
                    f'&mdash; <code>{esc(url)}</code></span></li>'
                )
                i += 1
            out.append('<ol class="sources-list">' + "".join(items_html) + "</ol>")
            continue

        # GFM pipe table
        if "|" in stripped and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()):
            headers = _split_table_row(lines[i])
            align_cells = _split_table_row(lines[i + 1])
            aligns = [
                "num" if cell.endswith(":") and not cell.startswith(":") else ""
                for cell in align_cells
            ]
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(_split_table_row(lines[i]))
                i += 1
            thead = "".join(
                f'<th class="{aligns[idx] if idx < len(aligns) else ""}">'
                f"{render_inline(cell)}</th>"
                for idx, cell in enumerate(headers)
            )
            body_rows: list[str] = []
            for row in rows:
                tds = "".join(
                    f'<td class="{aligns[idx] if idx < len(aligns) else ""}">'
                    f"{render_inline(cell)}</td>"
                    for idx, cell in enumerate(row)
                )
                body_rows.append(f"<tr>{tds}</tr>")
            out.append(
                '<div class="table-wrap"><table><thead><tr>'
                + thead
                + "</tr></thead><tbody>"
                + "".join(body_rows)
                + "</tbody></table></div>"
            )
            continue

        # Blockquote
        if stripped.startswith(">"): 
            q_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"): 
                q_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{render_inline(' '.join(q_lines))}</p></blockquote>")
            continue

        # Unordered / Ordered lists (supports 1 nested sub-list level)
        if re.match(r"^[-*]\s+", stripped) or re.match(r"^\d+\.\s+", stripped):
            ordered = bool(re.match(r"^\d+\.\s+", stripped))
            tag = "ol" if ordered else "ul"
            list_items: list[str] = []
            while i < n:
                cur = lines[i]
                cur_s = cur.strip()
                if not cur_s:
                    break
                top_match = (
                    re.match(r"^\d+\.\s+(.+)$", cur)
                    if ordered
                    else re.match(r"^[-*]\s+(.+)$", cur)
                )
                if top_match:
                    item_body = render_inline(top_match.group(1))
                    sub_items: list[str] = []
                    i += 1
                    while i < n and re.match(r"^\s{2,}[-*]\s+(.+)$", lines[i]):
                        sub_m = re.match(r"^\s{2,}[-*]\s+(.+)$", lines[i])
                        assert sub_m is not None
                        sub_items.append(f"<li>{render_inline(sub_m.group(1))}</li>")
                        i += 1
                    sub_html = f"<ul>{''.join(sub_items)}</ul>" if sub_items else ""
                    list_items.append(f"<li>{item_body}{sub_html}</li>")
                else:
                    break
            out.append(f"<{tag}>{''.join(list_items)}</{tag}>")
            continue

        # Paragraph
        p_lines: list[str] = []
        while i < n:
            cur_s = lines[i].strip()
            if (
                not cur_s
                or cur_s.startswith(("#", ">", "```"))
                or cur_s in ("---", "***", "___")
                or INLINE_IMG_RE.fullmatch(cur_s)
                or SOURCE_LINE_RE.match(cur_s)
                or re.match(r"^[-*]\s+", cur_s)
                or re.match(r"^\d+\.\s+", cur_s)
                or ("|" in cur_s and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()))
            ):
                break
            p_lines.append(cur_s)
            i += 1
        out.append(f"<p>{render_inline(' '.join(p_lines))}</p>")

    return "\n".join(out), toc


def load_papers() -> list[Paper]:
    papers: list[Paper] = []
    if not PAPERS_DIR.exists():
        return papers
    for paper_md in sorted(PAPERS_DIR.glob("*/paper.md")):
        slug = paper_md.parent.name
        raw = paper_md.read_text(encoding="utf-8")
        fm, artifacts, body = parse_frontmatter(raw)
        title = fm.get("title", slug.replace("-", " ").title())
        date = fm.get("date", slug[:10] if re.match(r"^\d{4}-\d{2}-\d{2}", slug) else "")
        summary = fm.get("summary", "")
        kind = fm.get("kind", "Research Note")
        authors = fm.get("authors", SITE_OWNER)
        meta = fm.get("meta", "")
        papers.append(
            Paper(
                slug=slug,
                title=title,
                date=date,
                summary=summary,
                kind=kind,
                authors=authors,
                meta=meta,
                body_md=body,
                source_dir=paper_md.parent,
                artifacts=artifacts,
            )
        )
    papers.sort(key=lambda p: (p.date, p.slug), reverse=True)
    return papers


def html_shell(
    *, title: str, description: str, body_html: str, css_href: str, nav_active: str, include_math: bool = False
) -> str:
    katex_head = ""
    if include_math:
        katex_head = (
            '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">'
            '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>'
            '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous" '
            'onload="renderMathInElement(document.body,{delimiters:[{left:\'$$\',right:\'$$\',display:true},{left:\'$\',right:\'$\',display:false}],throwOnError:false});"></script>'
        )
    home_href = f"{BASE_PATH}/"
    feed_href = f"{BASE_PATH}/feed.xml"
    papers_aria = ' aria-current="page"' if nav_active == "papers" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="alternate" type="application/atom+xml" title="{esc(SITE_TITLE)}" href="{feed_href}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
  <link rel="stylesheet" href="{esc(css_href)}">
  {katex_head}
</head>
<body>
  <header class="site-header">
    <a class="site-brand" href="{home_href}">{esc(SITE_OWNER)} <span>/ Research</span></a>
    <nav class="site-nav" aria-label="Primary">
      <a href="{home_href}"{papers_aria}>Papers</a>
      <a href="{feed_href}">Atom Feed</a>
      <a href="{REPO_URL}" rel="noopener noreferrer">GitHub</a>
    </nav>
  </header>
  {body_html}
  <footer class="site-footer">
    <span>{esc(SITE_OWNER)} &mdash; Independent Research Archive</span>
    <span><a href="{REPO_URL}" rel="noopener noreferrer">Source &amp; Reproducible Data</a></span>
  </footer>
</body>
</html>
"""


def render_index(papers: list[Paper]) -> str:
    by_year: dict[str, list[Paper]] = defaultdict(list)
    for p in papers:
        year = p.date[:4] if len(p.date) >= 4 else "Undated"
        by_year[year].append(p)

    sections: list[str] = []
    for year in sorted(by_year.keys(), reverse=True):
        rows: list[str] = []
        for p in by_year[year]:
            href = f"{BASE_PATH}/papers/{p.slug}/"
            meta_parts = [part for part in (p.kind, p.meta) if part]
            meta_html = (
                f'<p class="paper-meta-line">{esc(" · ".join(meta_parts))}</p>'
                if meta_parts
                else ""
            )
            rows.append(
                f'<li class="paper-entry">'
                f'<time class="paper-date" datetime="{esc(p.date)}">{esc(p.date)}</time>'
                f'<div class="paper-body">'
                f'<h3 class="paper-title"><a href="{href}">{esc(p.title)}</a></h3>'
                f'<p class="paper-summary">{esc(p.summary)}</p>'
                f"{meta_html}"
                f"</div></li>"
            )
        sections.append(
            f'<section class="year-group" aria-labelledby="year-{esc(year)}">'
            f'<h2 class="year-heading" id="year-{esc(year)}">{esc(year)}</h2>'
            f'<ol class="paper-list">{"".join(rows)}</ol>'
            f"</section>"
        )

    body = (
        '<main class="page-index">'
        '<p class="colophon">'
        "Working papers, quantitative risk assessments, and reproducible empirical notes "
        "on artificial intelligence, cryptography, and mathematical systems. Every publication "
        "ships with its underlying datasets and verification scripts."
        "</p>"
        + "".join(sections)
        + "</main>"
    )
    return html_shell(
        title=SITE_TITLE,
        description="Independent working papers, quantitative risk assessments, and reproducible empirical notes by Ian Lintner.",
        body_html=body,
        css_href=f"{BASE_PATH}/static/style.css",
        nav_active="papers",
    )


def render_paper(paper: Paper) -> str:
    article_html, toc = render_markdown(paper.body_md)
    toc_html = ""
    if toc:
        toc_items = "".join(
            f'<li><a href="#{esc(hid)}">{esc(label)}</a></li>' for hid, label in toc
        )
        toc_html = (
            '<aside class="article-toc" aria-label="Table of contents">'
            '<p class="article-toc-title">Contents</p>'
            f"<ol>{toc_items}</ol></aside>"
        )

    artifact_links = ""
    if paper.artifacts:
        links = "".join(
            f'<a href="{esc(rel)}">{esc(label)}</a>' for label, rel in paper.artifacts
        )
        artifact_links = f'<div class="article-artifacts"><span>Artifacts:</span> {links}</div>'

    meta_bits = [
        f'<span><strong>Date:</strong> <time datetime="{esc(paper.date)}">{esc(paper.date)}</time></span>',
        f"<span><strong>Author:</strong> {esc(paper.authors)}</span>",
        f"<span><strong>Type:</strong> {esc(paper.kind)}</span>",
    ]
    if paper.meta:
        meta_bits.append(f"<span>{esc(paper.meta)}</span>")

    body = (
        '<div class="article-shell">'
        '<main class="article-main">'
        f'<a class="back-link" href="{BASE_PATH}/">&larr; All papers</a>'
        '<header class="article-header">'
        f"<h1>{esc(paper.title)}</h1>"
        f'<p class="article-abstract">{esc(paper.summary)}</p>'
        f'<div class="article-meta">{"".join(meta_bits)}</div>'
        f"{artifact_links}"
        "</header>"
        f'<article class="prose">{article_html}</article>'
        "</main>"
        f"{toc_html}"
        "</div>"
    )
    return html_shell(
        title=f"{paper.title} — {SITE_OWNER}",
        description=paper.summary or paper.title,
        body_html=body,
        css_href=f"{BASE_PATH}/static/style.css",
        nav_active="",
        include_math=True,
    )


def render_atom_feed(papers: list[Paper]) -> str:
    now = dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    entries: list[str] = []
    for p in papers:
        url = f"{SITE_URL}/papers/{p.slug}/"
        updated = f"{p.date}T00:00:00Z" if re.match(r"^\d{4}-\d{2}-\d{2}$", p.date) else now
        entries.append(
            "  <entry>\n"
            f"    <title>{esc(p.title)}</title>\n"
            f'    <link href="{esc(url)}"/>\n'
            f"    <id>{esc(url)}</id>\n"
            f"    <updated>{updated}</updated>\n"
            f"    <summary>{esc(p.summary)}</summary>\n"
            "  </entry>"
        )
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"  <title>{esc(SITE_TITLE)}</title>\n"
        f'  <link href="{SITE_URL}/feed.xml" rel="self"/>\n'
        f'  <link href="{SITE_URL}/"/>\n'
        f"  <updated>{now}</updated>\n"
        f"  <id>{SITE_URL}/</id>\n"
        f"  <author><name>{esc(SITE_OWNER)}</name></author>\n"
        + "\n".join(entries)
        + "\n</feed>\n"
    )


def build(out_dir: Path, base_path: str = BASE_PATH) -> None:
    global BASE_PATH
    BASE_PATH = base_path.rstrip("/")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    shutil.copytree(STATIC_DIR, out_dir / "static")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    papers = load_papers()
    (out_dir / "index.html").write_text(render_index(papers), encoding="utf-8")
    (out_dir / "feed.xml").write_text(render_atom_feed(papers), encoding="utf-8")

    not_found_body = (
        '<main class="page-index">'
        "<h1>404 &mdash; Not Found</h1>"
        f'<p class="colophon">The requested document does not exist. <a href="{BASE_PATH}/">Return to the research index.</a></p>'
        "</main>"
    )
    (out_dir / "404.html").write_text(
        html_shell(
            title=f"Not Found — {SITE_TITLE}",
            description="Document not found.",
            body_html=not_found_body,
            css_href=f"{BASE_PATH}/static/style.css",
            nav_active="",
        ),
        encoding="utf-8",
    )

    for p in papers:
        dest = out_dir / "papers" / p.slug
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(render_paper(p), encoding="utf-8")
        for sub in ("figures", "data"):
            src_sub = p.source_dir / sub
            if src_sub.exists():
                shutil.copytree(src_sub, dest / sub)

    print(f"Built {len(papers)} paper(s) into {out_dir}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Ian Lintner research archive static site.")
    parser.add_argument("--out", default="_site", help="Output directory")
    parser.add_argument("--base-path", default=BASE_PATH, help="URL base path (e.g. /research or '')")
    args = parser.parse_args()
    build(Path(args.out), base_path=args.base_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
