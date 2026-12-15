#!/usr/bin/env python3
"""Warn-only readability report for handbook chapters (EP-017).

Source metrics read pathways/*/*/*/evidence.md: prose word count, longest
paragraphs, sentences over 35 words, dated headings and duplicate sequencing
sections. With --site, rendered metrics read the built pages: sections out of
canonical order, a status line in the page lead, and abbreviations explained on
first use. Never fails a build; it prints findings for editorial passes.
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

from build_wiki import (SECTION_SLOT, SEQUENCING_HEADINGS, _glossary_pattern, chapter_glossary, load_glossary,
                        slugify, split_sections)

ROOT = Path(__file__).resolve().parents[1]
LONG_SENTENCE = 35
NON_PROSE = {"Sources", "Guideline references", "Changelog"}
DATED = re.compile(r"\b(19|20)\d{2}\b|\b(January|February|March|April|May|June|July|August|"
                   r"September|October|November|December)\b|\b(update[ds]?|new|latest|recent)\b", re.I)
SLOT_BY_ID = {slugify(title): slot for title, slot in SECTION_SLOT.items()}
SLOT_BY_ID["dotphrase"] = SECTION_SLOT["Epic phrase"]


def words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-/%]*", text))


def prose_blocks(body: str) -> tuple[list[str], list[str]]:
    """Paragraph/bullet texts (no tables, fences or reference sections) and all headings."""
    _, sections = split_sections(body)
    blocks: list[str] = []
    headings: list[str] = []
    for title, lines in sections:
        headings.append(title)
        if title in NON_PROSE:
            continue
        in_fence = False
        for line in lines[1:]:
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence or not stripped or stripped.startswith("|") or stripped.startswith("<!--"):
                continue
            if stripped.startswith("#"):
                headings.append(stripped.lstrip("#").strip())
                continue
            text = re.sub(r"^([-*]|\d+\.)\s+", "", stripped)
            text = re.sub(r"\[\^\d+\]", "", text)
            text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
            blocks.append(text.replace("**", "").replace("`", ""))
    return blocks, headings


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text) if s.strip()]


def source_metrics(path: Path) -> dict:
    body = path.read_text(encoding="utf-8")
    blocks, headings = prose_blocks(body)
    longest = sorted(((words(b), b) for b in blocks), reverse=True)[:3]
    long_sentences = [s for b in blocks for s in sentences(b) if words(s) > LONG_SENTENCE]
    sequencing = [h for h in headings if h in SEQUENCING_HEADINGS]
    return {
        "words": sum(words(b) for b in blocks),
        "longest_paragraphs": [{"words": n, "start": text[:90]} for n, text in longest],
        "long_sentences": len(long_sentences),
        "dated_headings": [h for h in headings if DATED.search(h)],
        "duplicate_sequencing": sequencing if len(sequencing) > 1 else [],
    }


def rendered_metrics(page: Path, glossary: list[dict]) -> dict:
    text = page.read_text(encoding="utf-8")
    start = text.find('<section class="evidence"')
    evidence = text[start:]
    ids = [i for i in re.findall(r'<(?:h2|section)[^>]*\bid="([^"]+)"', evidence) if i in SLOT_BY_ID]
    slots = [SLOT_BY_ID[i] for i in ids]
    out_of_order = sum(1 for a, b in zip(slots, slots[1:]) if b < a)
    lead = text[:start]
    tagged = set(re.findall(r'<abbr title="[^"]*">([^<]+)</abbr>', evidence))
    plain = html.unescape(re.sub(r"<[^>]+>", " ", evidence))
    used = {e["term"] for e in glossary if _glossary_pattern(e["term"]).search(html.escape(plain, quote=False))}
    return {
        "sections_out_of_order": out_of_order,
        "status_in_lead": 'class="status-line"' in lead or 'class="meta-line"' in lead,
        "abbreviations_used": len(used),
        "abbreviations_explained": len(used & tagged),
    }


def report(root: Path, site: Path | None) -> list[dict]:
    glossary = load_glossary(root)
    rows = []
    for path in sorted((root / "pathways").glob("*/*/*/evidence.md")):
        chapter = str(path.parent.relative_to(root / "pathways"))
        row = {"chapter": chapter, **source_metrics(path)}
        if site:
            domain, disease, setting = chapter.split("/")
            page = site / domain / disease / (setting.lower() + ".html")
            if page.exists():
                row.update(rendered_metrics(page, chapter_glossary(glossary, chapter)))
        rows.append(row)
    return rows


def as_text(rows: list[dict]) -> str:
    rendered = "sections_out_of_order" in rows[0] if rows else False
    head = ["Chapter", "Words", "Longest para", ">35-word sentences", "Dated headings", "Dup. sequencing"]
    if rendered:
        head += ["Sections out of order", "Status in lead", "Abbrev. explained"]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for r in rows:
        cells = [r["chapter"], str(r["words"]), str(r["longest_paragraphs"][0]["words"] if r["longest_paragraphs"] else 0),
                 str(r["long_sentences"]), str(len(r["dated_headings"])), "yes" if r["duplicate_sequencing"] else ""]
        if rendered:
            cells += [str(r.get("sections_out_of_order", "")), "yes" if r.get("status_in_lead") else "",
                      f'{r.get("abbreviations_explained", 0)}/{r.get("abbreviations_used", 0)}']
        lines.append("| " + " | ".join(cells) + " |")
    total = lambda key: sum(r.get(key, 0) for r in rows)
    lines += ["", f"Chapters: {len(rows)}",
              f"Prose words: {total('words')} (median {sorted(r['words'] for r in rows)[len(rows) // 2] if rows else 0})",
              f"Sentences over {LONG_SENTENCE} words: {total('long_sentences')}",
              f"Paragraphs over 150 words: {sum(1 for r in rows for p in r['longest_paragraphs'] if p['words'] > 150)}",
              f"Chapters with dated headings: {sum(1 for r in rows if r['dated_headings'])}",
              f"Chapters with duplicate sequencing sections: {sum(1 for r in rows if r['duplicate_sequencing'])}"]
    if rendered:
        lines += [f"Rendered chapters with sections out of canonical order: {sum(1 for r in rows if r.get('sections_out_of_order'))}",
                  f"Rendered chapters with status line in the page lead: {sum(1 for r in rows if r.get('status_in_lead'))}",
                  f"Abbreviations explained on first use: {total('abbreviations_explained')} of {total('abbreviations_used')}"]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--site", type=Path, help="Built site directory for rendered metrics")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rows = report(args.root, args.site)
    print(json.dumps(rows, indent=2, ensure_ascii=False) if args.json else as_text(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
