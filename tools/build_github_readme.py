"""Generate the GitHub profile README from the same data contracts as the website.

    python3 tools/build_github_readme.py          # write README.md in this repo
    python3 tools/build_github_readme.py --stdout # print to stdout instead

The website (rctruta/rctruta.github.io) and the GitHub profile (rctruta/rctruta)
are two projections of one schema-validated dataset. Published packages, live
security posture badges, upstream OSS contributions, project tables, writing,
and speaking are all derived directly from rctruta.github.io/data/.
"""
from __future__ import annotations

import os
import pathlib
import re
import sys

SITE_ROOT = pathlib.Path(
    os.environ.get(
        "SITE_ROOT",
        pathlib.Path.home() / "Projects" / "rctruta.github.io",
    )
)
if (SITE_ROOT / "tools" / "model.py").is_file():
    sys.path.insert(0, str(SITE_ROOT / "tools"))

from bio import as_markdown  # noqa: E402
from config_loader import load_config  # noqa: E402
from model import (  # noqa: E402
    load_appearances,
    load_articles,
    load_home,
    load_taxonomy,
    load_upstream_issues,
    load_work_sections,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "README.md"
CONFIG = load_config()
A = CONFIG["site"]["author"]
SITE = CONFIG["site"]["url"].rstrip("/")

ARTICLES_SHOWN = 5
TALKS_SHOWN = 4
MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
# External distribution registries shown in the Published Packages table
EXTERNAL_REGISTRIES = ("PyPI", "npm", "MCP Registry", "GitHub Marketplace")
# Preferred section display order on GitHub (builders & security first)
SECTION_ORDER = ("data-engineering", "memory-security", "benchmarking", "agent-evaluation")


def blurb(item) -> str:
    """One-line summary shared with the website and resume data contracts."""
    return item.one_line


def own_repo_url(item) -> str | None:
    """Return the primary rctruta/* GitHub repository URL for a project item, if any."""
    for link in item.links or []:
        if re.match(r"^https://github\.com/rctruta/[^/]+/?$", link.url):
            return link.url.rstrip("/")
    return None


def any_github_url(item) -> str | None:
    for link in item.links or []:
        if "github.com/" in link.url:
            return link.url.rstrip("/")
    return None


def when(d: str) -> str:
    y, m, day = d.split("-")
    return f"{MONTHS[int(m) - 1]} {int(day)}, {y}"


def build_packages_section(sections) -> tuple[str, int]:
    """Project all items carrying external package registries into one table."""
    pkg_entries = []
    ordered_sections = sorted(
        sections,
        key=lambda s: SECTION_ORDER.index(s.id) if s.id in SECTION_ORDER else 99,
    )
    for sec_idx, sec in enumerate(ordered_sections):
        for item_idx, item in enumerate(sec.items):
            pkgs = [p for p in (item.packages or []) if p.registry in EXTERNAL_REGISTRIES]
            if not pkgs:
                continue
            repo = own_repo_url(item) or any_github_url(item) or f"{SITE}/work.html#{item.id}"
            display = pkgs[0].name if pkgs[0].registry in ("PyPI", "npm") else item.short_title
            reg_links = " · ".join(f"[{p.registry}]({p.url})" for p in pkgs)
            install_cmd = next((p.install for p in pkgs if p.install), "")
            install_cell = f"`{install_cmd}`" if install_cmd else "—"
            if item.posture_badge:
                badge_cell = f"[![{item.posture_badge.alt}]({item.posture_badge.img})]({item.posture_badge.url})"
            else:
                badge_cell = "—"
            has_mcp = any(p.registry == "MCP Registry" for p in pkgs)
            explicit_order = getattr(item, "package_order", None)
            pkg_entries.append((
                (0, explicit_order) if explicit_order is not None else (1, 0 if has_mcp else 1),
                sec_idx,
                item_idx,
                display,
                repo,
                reg_links,
                install_cmd,
                badge_cell,
            ))

    pkg_entries.sort(key=lambda e: (e[0], e[1], e[2]))
    has_any_install = any(e[6] for e in pkg_entries)
    if has_any_install:
        rows = [
            f"| [**{e[3]}**]({e[4]}) | {e[5]} | {f'`{e[6]}`' if e[6] else '—'} | {e[7]} |"
            for e in pkg_entries
        ]
        header = "| Package | Registries | Install | Security Posture |\n| :--- | :--- | :--- | :--- |\n"
    else:
        rows = [f"| [**{e[3]}**]({e[4]}) | {e[5]} | {e[7]} |" for e in pkg_entries]
        header = "| Package | Registries | Security Posture |\n| :--- | :--- | :--- |\n"
    table = "\n".join(rows)
    return (
        "### Published Packages\n\n"
        f"{header}"
        f"{table}"
    ), len(pkg_entries)


def build_upstream_section(upstream_items) -> str:
    """Project merged upstream PRs + exact population summary (no sample/total conflation)."""
    merged = [u for u in upstream_items if u.state == "merged"]
    open_prs = [u for u in upstream_items if u.state == "open" and "/pull/" in u.url]
    rows = []
    for u in merged:
        pr_num = u.pr_number or u.number
        pr_href = u.pr_url or u.url
        closed = u.closed_date or u.date
        rows.append(f"| `{u.repo}` | [#{pr_num}]({pr_href}) | {u.title} | {closed} |")

    table = "\n".join(rows)
    return (
        "### Upstream Open-Source Contributions\n\n"
        "| Repository | PR | Change | Merged |\n"
        "| :--- | :--- | :--- | :--- |\n"
        f"{table}\n\n"
        f"*Showing all {len(merged)} merged upstream PRs out of {len(upstream_items)} tracked upstream "
        f"contributions ({len(open_prs)} open PRs, {len(upstream_items) - len(merged) - len(open_prs)} "
        f"upstream issues). [Full upstream log →]({SITE}/work.html#upstream-issues)*"
    )


def build_projects_section(sections) -> tuple[str, int, list[str]]:
    """Project all rctruta/* repositories and experiment capsules grouped by domain."""
    ordered_sections = sorted(
        sections,
        key=lambda s: SECTION_ORDER.index(s.id) if s.id in SECTION_ORDER else 99,
    )
    project_blocks = []
    shown = 0
    bare: list[str] = []

    for sec in ordered_sections:
        rows = []
        for item in sec.items:
            repo = own_repo_url(item)
            if repo:
                label = repo.split("/")[-1]
                href = repo
            else:
                sub = next(
                    (
                        link.url.rstrip("/")
                        for link in (item.links or [])
                        if link.url.startswith("https://github.com/rctruta/")
                    ),
                    None,
                )
                if not sub:
                    continue
                label = item.short_title
                href = sub
            rows.append(
                f"| [**{label}**]({href}) | {blurb(item)} [→]({SITE}/work.html#{item.id}) |"
            )
            shown += 1
            if not item.blurb:
                bare.append(item.id)
        if rows:
            lines = "\n".join(rows)
            project_blocks.append(f"#### {sec.title}\n\n| Project | Summary |\n| :--- | :--- |\n{lines}")

    return "\n\n".join(project_blocks), shown, bare


def main() -> int:
    vocab = load_taxonomy()
    sections = load_work_sections(vocab)
    upstream = load_upstream_issues()
    home = load_home()

    bio_markdown = as_markdown(home.bio).strip()

    featured_file = ROOT / "FEATURED.md"
    if not featured_file.exists():
        raise FileNotFoundError(f"{featured_file} is missing; README cannot be built without it")
    featured_src = featured_file.read_text(encoding="utf-8")
    featured = re.sub(r"<!--.*?-->\n*", "", featured_src, flags=re.S).strip()
    featured = re.sub(r"\n+---\s*$", "", featured).strip()

    packages_block, num_packages = build_packages_section(sections)
    upstream_block = build_upstream_section(upstream)
    projects_block, shown_repos, bare = build_projects_section(sections)

    all_articles = load_articles(vocab)
    shown_articles = all_articles[:ARTICLES_SHOWN]
    writing = "\n".join(f"- [{a.title}]({a.url}) — {a.argues}" for a in shown_articles)

    all_talks = [a for a in load_appearances(vocab) if a.kind == "talk"]
    shown_talks = all_talks[:TALKS_SHOWN]
    speaking = "\n".join(
        f"- **{t.org}** — *{t.title}*"
        + (f" · {t.location}" if t.location else "")
        + f" · {when(t.date)}"
        for t in shown_talks
    )

    badges = " ".join([
        f"[![Portfolio](https://img.shields.io/badge/Portfolio-ramonactruta.com-0f5c63?style=flat-square)]({SITE})",
        f"[![Contribution Graph](https://img.shields.io/badge/Interactive_Graph-Relate_by_Neo4j-018bff?style=flat-square)]({SITE}/graph/)",
        f"[![Writing](https://img.shields.io/badge/Substack-ramonactruta-ff6719?style=flat-square)]({A['substack']})",
        f"[![LinkedIn](https://img.shields.io/badge/LinkedIn-ramonactruta-0a66c2?style=flat-square)]({A['linkedin']})",
        f"[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--4886--7777-a6ce39?style=flat-square)]({A['orcid']})",
    ])

    doc = f"""## {A['name']}

{badges}

{bio_markdown}

---

{packages_block}

---

{featured}

---

{upstream_block}

---

### Projects by Domain

{projects_block}

---

### Writing

{writing}

*Showing latest {len(shown_articles)} of {len(all_articles)} essays · [All writing →]({SITE}/writing.html)*

### Speaking

{speaking}

*Showing latest {len(shown_talks)} of {len(all_talks)} talks · [All speaking →]({SITE}/speaking.html)*

<!-- Generated by tools/build_github_readme.py from rctruta/rctruta.github.io data contracts.
     Edit rctruta.github.io/data/ or FEATURED.md, then re-run tools/build_github_readme.py. -->
"""

    if "--stdout" in sys.argv:
        print(doc)
        return 0

    OUT.write_text(doc, encoding="utf-8")
    print(
        f"{OUT}: {num_packages} published packages, {shown_repos} domain repos, "
        f"{len(upstream)} upstream items, {len(shown_articles)}/{len(all_articles)} articles, "
        f"{len(shown_talks)}/{len(all_talks)} talks."
    )
    if bare:
        print("  no blurb, using first sentence: " + ", ".join(bare))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
