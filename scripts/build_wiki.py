#!/usr/bin/env python3
"""Generate personal-wiki HTML under site/ from pathways/ + inbox/.

Layout: pathways/{domain}/{disease}/{setting}/evidence.md
Example: pathways/gu/prostate/mHSPC/

Source of truth is markdown. Do not hand-edit site/.
"""

from __future__ import annotations

import base64
import html
import json
import re
import shutil
from build_evidence_database import build as build_database
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from handbook_structure import load_structure, chapter_context

ROOT = Path(__file__).resolve().parent.parent
PATHWAYS = ROOT / "pathways"
INBOX = ROOT / "inbox"
SITE = ROOT / "site"
ASSETS = SITE / "assets"

WIKI_NAME = "Alex’s Med-Onc Handbook"

DOMAIN_LABEL = {
    "gu": "GU oncology",
    "sarcoma": "Sarcoma",
    "cellular": "Gene / cellular therapy",
    "lung": "Lung",
    "heme": "Hematologic",
    "melanoma": "Melanoma / skin",
    "breast": "Breast",
}

DOMAIN_ORDER = ["gu", "sarcoma", "cellular", "lung", "heme", "melanoma", "breast"]

# Planned settings keyed by (domain, disease). Empty when all settings have pages.
# Non-GU domains may keep placeholder labels until first evidence pages land.
PLANNED: dict[tuple[str, str], list[str]] = {
    ("sarcoma", "soft-tissue"): ["Clinical chapters planned"],
    ("sarcoma", "gist"): ["Clinical chapters planned"],
    ("sarcoma", "bone"): ["Clinical chapters planned"],
    ("gu", "prostate"): [],
    ("gu", "bladder"): [],
    ("gu", "variant-bladder"): [],
    ("gu", "utuc"): [],
    ("gu", "kidney"): [],
    ("gu", "testis"): [],
    ("cellular", "gene-cellular"): [],
    ("lung", "nsclc"): [],
    ("heme", "aml"): ["Not started — add first setting page when ready"],
}

DISEASE_LABEL = {
    "penile": "Penile",
    "urethra": "Primary urethral",
    "supportive": "Supportive care & biomarkers",
    "prostate": "Prostate",
    "bladder": "Bladder / urothelial",
    "variant-bladder": "Variant bladder",
    "utuc": "UTUC",
    "kidney": "RCC",
    "testis": "Testis",
    "gene-cellular": "Gene and cellular therapy",
    "nsclc": "NSCLC",
    "sclc": "SCLC",
    "reference": "Lung testing and staging",
    "aml": "AML",
}

DISEASE_ORDER = {
    "sarcoma": ["soft-tissue", "gist", "bone"],
    "gu": ["prostate", "bladder", "variant-bladder", "utuc", "kidney", "testis"],
    "cellular": ["gene-cellular"],
    "lung": ["reference", "nsclc", "sclc"],
    "heme": ["aml"],
}

SETTING_LABEL = {
    ("gu", "prostate", "commercial-tests"): "Commercial tests — Decipher, Artera & NGS",
    ("gu", "bladder", "nmibc"): "NMIBC — non-muscle-invasive bladder cancer",
    ("gu", "bladder", "bladder-preservation"): "MIBC — bladder-preserving trimodality therapy",
    ("gu", "prostate", "mHSPC"): "Hormone-sensitive metastatic disease (mHSPC)",
    ("gu", "prostate", "mCRPC"): "Castration-resistant metastatic disease (mCRPC)",
    ("gu", "prostate", "nmCRPC"): "Nonmetastatic castration-resistant disease (nmCRPC)",
    ("gu", "prostate", "localized-high-risk"): "Localized high-risk",
    ("gu", "prostate", "adjuvant-radiotherapy-post-prostatectomy"): "Adjuvant RT post-prostatectomy",
    ("gu", "prostate", "salvage-radiotherapy-post-prostatectomy"): "Early salvage RT post-prostatectomy",
    ("gu", "bladder", "adjuvant-urothelial"): "Adjuvant urothelial",
    ("gu", "bladder", "mUC"): "Metastatic urothelial carcinoma",
    ("gu", "bladder", "neoadjuvant-mibc"): "Neoadjuvant MIBC",
    ("gu", "variant-bladder", "perioperative"): "Variant-histology perioperative",
    ("gu", "utuc", "adjuvant-post-nephroureterectomy"): "Adjuvant after nephroureterectomy",
    ("gu", "kidney", "adjuvant-ccrcc"): "Adjuvant clear-cell RCC",
    ("gu", "kidney", "mRCC"): "Metastatic RCC",
    ("gu", "testis", "stage-I-gct"): "Stage I GCT",
    ("gu", "testis", "metastatic-gct"): "Metastatic GCT",
    ("cellular", "gene-cellular", "overview"): "Overview",
}

# Related: (domain, disease, setting) → list of (domain, disease, setting, label)
RELATED = {
    ("gu", "prostate", "commercial-tests"): [
        ("gu", "prostate", "localized-low-intermediate-risk", "Localized low/intermediate risk"),
        ("gu", "prostate", "localized-high-risk", "Localized high risk"),
        ("gu", "prostate", "salvage-radiotherapy-post-prostatectomy", "Salvage RT and ADT"),
        ("gu", "prostate", "mHSPC", "mHSPC"),
        ("gu", "prostate", "mCRPC", "mCRPC"),
    ],
    ("gu", "bladder", "bladder-preservation"): [
        ("gu", "bladder", "nmibc", "NMIBC — non-muscle-invasive disease"),
        ("gu", "bladder", "neoadjuvant-mibc", "Neoadjuvant MIBC"),
    ],
    ("gu", "bladder", "nmibc"): [
        ("gu", "bladder", "bladder-preservation", "MIBC — trimodality bladder preservation"),
        ("gu", "bladder", "neoadjuvant-mibc", "Neoadjuvant MIBC"),
    ],
    ("gu", "prostate", "mHSPC"): [
        ("gu", "prostate", "mCRPC", "mCRPC"),
        ("gu", "prostate", "nmCRPC", "nmCRPC"),
    ],
    ("gu", "prostate", "mCRPC"): [("gu", "prostate", "mHSPC", "mHSPC")],
    ("gu", "prostate", "nmCRPC"): [("gu", "prostate", "mCRPC", "mCRPC")],
    ("gu", "prostate", "localized-high-risk"): [
        ("gu", "prostate", "adjuvant-radiotherapy-post-prostatectomy", "Adjuvant RT"),
        ("gu", "prostate", "salvage-radiotherapy-post-prostatectomy", "Early salvage RT"),
    ],
    ("gu", "prostate", "adjuvant-radiotherapy-post-prostatectomy"): [
        ("gu", "prostate", "salvage-radiotherapy-post-prostatectomy", "Early salvage RT"),
        ("gu", "prostate", "localized-high-risk", "Localized high-risk"),
    ],
    ("gu", "prostate", "salvage-radiotherapy-post-prostatectomy"): [
        ("gu", "prostate", "adjuvant-radiotherapy-post-prostatectomy", "Adjuvant RT"),
        ("gu", "prostate", "mHSPC", "mHSPC"),
    ],
    ("gu", "bladder", "mUC"): [
        ("gu", "bladder", "nmibc", "NMIBC"),
        ("gu", "bladder", "adjuvant-urothelial", "Adjuvant urothelial"),
        ("gu", "bladder", "neoadjuvant-mibc", "Neoadjuvant MIBC"),
    ],
    ("gu", "bladder", "adjuvant-urothelial"): [
        ("gu", "bladder", "mUC", "mUC"),
        ("gu", "bladder", "neoadjuvant-mibc", "Neoadjuvant MIBC"),
    ],
    ("gu", "bladder", "neoadjuvant-mibc"): [
        ("gu", "bladder", "adjuvant-urothelial", "Adjuvant urothelial"),
        ("gu", "variant-bladder", "perioperative", "Variant histology"),
    ],
    ("gu", "variant-bladder", "perioperative"): [
        ("gu", "bladder", "neoadjuvant-mibc", "Neoadjuvant MIBC"),
        ("gu", "bladder", "adjuvant-urothelial", "Adjuvant urothelial"),
    ],
    ("gu", "utuc", "adjuvant-post-nephroureterectomy"): [
        ("gu", "bladder", "adjuvant-urothelial", "Adjuvant urothelial"),
        ("gu", "bladder", "mUC", "mUC"),
    ],
    ("gu", "kidney", "adjuvant-ccrcc"): [("gu", "kidney", "mRCC", "Metastatic RCC")],
    ("gu", "kidney", "mRCC"): [("gu", "kidney", "adjuvant-ccrcc", "Adjuvant clear-cell RCC")],
    ("gu", "testis", "stage-I-gct"): [("gu", "testis", "metastatic-gct", "Metastatic GCT")],
    ("gu", "testis", "metastatic-gct"): [("gu", "testis", "stage-I-gct", "Stage I GCT")],
}

PHRASE_CONTROL_TOKEN = re.compile(
    r"\{\{(?P<kind>select|calc):(?P<body>[^{}]+)\}\}"
)
PHRASE_CONTROL_ID = re.compile(r"^[a-z][a-z0-9-]*$")
SUPPORTED_CALCULATORS = {"keynote-564"}


@dataclass(frozen=True)
class PhraseControl:
    id: str
    kind: str
    label: str
    token: str
    options: tuple[str, ...] = ()


@dataclass
class Article:
    domain: str
    disease: str
    setting: str
    title: str
    last_reviewed: str = ""
    next_review: str = ""
    status: str = ""
    purpose: str = ""
    evidence_body: str = ""
    trigger: str = ""
    phrase_lines: list[str] = field(default_factory=list)
    phrase_text: str = ""
    phrase_controls: list[PhraseControl] = field(default_factory=list)
    search_blob: str = ""

    @property
    def slug_path(self) -> str:
        return f"{self.domain}/{self.disease}/{self.setting.lower()}.html"

    @property
    def href(self) -> str:
        return self.slug_path

    @property
    def depth(self) -> int:
        return 2

    @property
    def active_key(self) -> str:
        return f"{self.domain}/{self.disease}/{self.setting}"

    @property
    def md_rel(self) -> str:
        return f"pathways/{self.domain}/{self.disease}/{self.setting}"
    @property
    def is_stale(self) -> bool:
        if not self.next_review:
            return False
        try:
            return date.fromisoformat(self.next_review) < date.today()
        except ValueError:
            return False

    @property
    def is_stub(self) -> bool:
        return "stub" in self.status.lower()


def parse_header_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for line in text.splitlines()[:20]:
        if ":" not in line or line.startswith("#") or line.startswith("##"):
            continue
        key, _, val = line.partition(":")
        key = key.strip().lower()
        if key in {
            "last reviewed",
            "next review",
            "owner",
            "purpose",
            "status",
        }:
            fields[key] = val.strip()
    return fields


FOOTNOTE_MARKER = re.compile(r"\[\^(\d+)\]")


def md_inline(text: str) -> str:
    """Inline markdown with optional [^n] cite markers → superscript links."""
    cites: list[str] = []

    def _stash_cite(match: re.Match[str]) -> str:
        n = match.group(1)
        cites.append(
            f'<sup class="cite"><a class="cite-ref" href="#ref-{n}">{n}</a></sup>'
        )
        return f"\x00CITE{len(cites) - 1}\x00"

    text = FOOTNOTE_MARKER.sub(_stash_cite, text)
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`(.+?)`", r"<code>\1</code>", text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        r'<a href="\2" rel="noreferrer">\1</a>',
        text,
    )
    # Canonical chapters live one directory deeper than their generated pages.
    def chapter_link(match: re.Match[str]) -> str:
        label, target, anchor = match.group(1), match.group(2), match.group(3) or ""
        parts = target.split("/")
        if parts[0] == "..":
            parts.pop(0)
        href = "/".join(parts).lower() + ".html" + anchor
        return f'<a href="{href}">{label}</a>'
    text = re.sub(r"\[([^\]]+)\]\(((?:\.\./)+[A-Za-z0-9_./-]+)/evidence\.md(#[A-Za-z0-9_-]+)?\)", chapter_link, text)
    for i, cite_html in enumerate(cites):
        text = text.replace(f"\x00CITE{i}\x00", cite_html)
    return text


def parse_phrase_controls(phrase_text: str) -> list[PhraseControl]:
    """Parse optional interactive control annotations in a dot phrase."""
    controls: dict[str, PhraseControl] = {}
    for match in PHRASE_CONTROL_TOKEN.finditer(phrase_text):
        kind = match.group("kind")
        token = match.group(0)
        parts = [part.strip() for part in match.group("body").split("|")]
        control_id = parts[0] if parts else ""
        if not PHRASE_CONTROL_ID.fullmatch(control_id):
            raise ValueError(f"Invalid phrase-control id: {control_id!r}")

        if kind == "select":
            if len(parts) < 3 or not all(parts[1:]):
                raise ValueError(
                    "A select phrase control needs an id, label, and at least one option"
                )
            control = PhraseControl(
                id=control_id,
                kind=kind,
                label=parts[1],
                token=token,
                options=tuple(parts[2:]),
            )
        else:
            if len(parts) != 2 or not parts[1]:
                raise ValueError(
                    "A calculator phrase control needs an id and a display label"
                )
            if control_id not in SUPPORTED_CALCULATORS:
                raise ValueError(f"Unsupported phrase calculator: {control_id}")
            control = PhraseControl(
                id=control_id,
                kind=kind,
                label=parts[1],
                token=token,
            )

        existing = controls.get(control.id)
        if existing and existing != control:
            raise ValueError(
                f"Phrase control {control.id!r} must use the same annotation each time"
            )
        controls[control.id] = control
    return list(controls.values())


def render_phrase_line(line: str, controls: list[PhraseControl]) -> str:
    """Render phrase Markdown while replacing annotations with live value slots."""
    controls_by_token = {control.token: control for control in controls}
    parts: list[str] = []
    cursor = 0
    for match in PHRASE_CONTROL_TOKEN.finditer(line):
        parts.append(md_inline(line[cursor : match.start()]))
        control = controls_by_token[match.group(0)]
        parts.append(
            '<span class="phrase-fill-in" '
            f'data-phrase-control="{html.escape(control.id, quote=True)}">'
            "Not selected</span>"
        )
        cursor = match.end()
    parts.append(md_inline(line[cursor:]))
    return "".join(parts)


def render_phrase_tools(art: Article) -> str:
    """Render author-declared selects and calculator mounts for a phrase."""
    if not art.phrase_controls:
        return ""

    metadata = [
        {
            "id": control.id,
            "kind": control.kind,
            "label": control.label,
            "token": control.token,
            "options": list(control.options),
        }
        for control in art.phrase_controls
    ]
    controls_b64 = base64.b64encode(
        json.dumps(metadata, ensure_ascii=False).encode("utf-8")
    ).decode("ascii")
    template_b64 = base64.b64encode(art.phrase_text.encode("utf-8")).decode("ascii")
    controls_html: list[str] = []
    for control in art.phrase_controls:
        escaped_id = html.escape(control.id, quote=True)
        escaped_label = html.escape(control.label)
        if control.kind == "select":
            options = "".join(
                f'<option value="{html.escape(option, quote=True)}">'
                f"{html.escape(option)}</option>"
                for option in control.options
            )
            controls_html.append(
                f"""<div class="phrase-control">
  <label for="phrase-control-{escaped_id}">{escaped_label}</label>
  <select id="phrase-control-{escaped_id}" data-phrase-control-id="{escaped_id}">
    <option value="">Select…</option>{options}
  </select>
</div>"""
            )
        else:
            controls_html.append(
                f"""<section class="phrase-control phrase-calculator"
  data-calculator-id="{escaped_id}" data-phrase-control-id="{escaped_id}">
  <h4>{escaped_label}</h4>
  <p class="calculator-note">Uses the published trial definition; it does not determine treatment suitability or timing.</p>
  <div class="calculator-fields"></div>
  <p class="calculator-result" aria-live="polite">Complete calculator fields</p>
</section>"""
            )

    return f"""<section class="phrase-tools" aria-label="Epic phrase helpers"
  data-phrase-controls-b64="{controls_b64}"
  data-phrase-template-b64="{template_b64}">
  <h3>Phrase helpers</h3>
  <p class="phrase-tools-note">Choose the documented category before copying the phrase.</p>
  <div class="phrase-tools-grid">
    {"".join(controls_html)}
  </div>
</section>"""


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def is_table_divider(line: str) -> bool:
    cells = table_cells(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def render_table(
    header: list[str], rows: list[list[str]], *, css_class: str = ""
) -> str:
    header_html = "".join(f"<th>{md_inline(cell)}</th>" for cell in header)
    rows_html = "\n".join(
        "<tr>" + "".join(f"<td>{md_inline(cell)}</td>" for cell in row) + "</tr>"
        for row in rows
    )
    class_suffix = f" {css_class}" if css_class else ""
    return (
        f'<div class="table-wrap{class_suffix}"><table><thead><tr>'
        f"{header_html}</tr></thead><tbody>{rows_html}</tbody></table></div>"
    )


def render_bullet_list(items: list[tuple[int, str]]) -> str:
    """Render a contiguous Markdown bullet block, including nested bullets."""
    index = 0

    def render_level(indent: int) -> str:
        nonlocal index
        parts = ["<ul>"]
        while index < len(items):
            item_indent, text = items[index]
            if item_indent < indent:
                break
            if item_indent > indent:
                raise ValueError("Nested bullet does not have a parent")
            index += 1
            children = ""
            if index < len(items) and items[index][0] > item_indent:
                children = render_level(items[index][0])
            parts.append(f"<li>{md_inline(text)}{children}</li>")
        parts.append("</ul>")
        return "".join(parts)

    return render_level(items[0][0])


def render_ordered_list(
    items: list[tuple[int, str, int | None]], *, sources: bool = False
) -> str:
    """Render a contiguous Markdown ordered list (1. …). Sources get id=ref-n."""
    index = 0

    def render_level(indent: int) -> str:
        nonlocal index
        parts = ['<ol class="sources">' if sources and indent == items[0][0] else "<ol>"]
        while index < len(items):
            item_indent, text, number = items[index]
            if item_indent < indent:
                break
            if item_indent > indent:
                raise ValueError("Nested ordered list does not have a parent")
            index += 1
            children = ""
            if index < len(items) and items[index][0] > item_indent:
                children = render_level(items[index][0])
            id_attr = ""
            if sources and number is not None:
                id_attr = f' id="ref-{number}" value="{number}"'
            parts.append(f"<li{id_attr}>{md_inline(text)}{children}</li>")
        parts.append("</ol>")
        return "".join(parts)

    return render_level(items[0][0])


ALGORITHM_FENCE = "```algorithm"
ALGORITHM_LINE = re.compile(r"^(?P<indent> *)(?P<marker>\? |- )?(?P<text>\S.*)$")
ALGORITHM_TRIAL = re.compile(r"\{([^{}]+)\}")


def _section_text(block: str, heading: str) -> str:
    match = re.search(r"^## " + re.escape(heading) + r"\s*$(.*?)(?=^## |\Z)", block, re.M | re.S)
    return match.group(1) if match else ""


def parse_algorithm(lines: list[str], block: str) -> tuple[str, list[dict]]:
    """Parse a fenced treatment algorithm into a node tree, failing on unsourced labels.

    Each line is one node; two-space indentation makes it a child of the line above.
    `? ` marks a decision, `- ` a branch label, anything else an action; `A -> B` chains
    actions. `{TRIAL}` names the supporting trial and must appear in the chapter's
    Landmark evidence or Sources; `[^n]` must point to an existing numbered source.
    """
    title = ""
    roots: list[dict] = []
    stack: list[tuple[int, dict]] = []
    sources = _section_text(block, "Sources")
    source_numbers = set(re.findall(r"^(\d+)\.\s", sources, re.M))
    evidence_text = (_section_text(block, "Landmark evidence") + "\n" + sources).lower()
    for raw in lines:
        if not raw.strip():
            continue
        if raw.startswith("title:"):
            if title or roots:
                raise ValueError("Algorithm title must be the first line, once: " + raw)
            title = raw[len("title:"):].strip()
            continue
        match = ALGORITHM_LINE.match(raw.rstrip())
        if not match or len(match.group("indent")) % 2:
            raise ValueError("Algorithm line needs two-space indentation steps: " + raw)
        depth = len(match.group("indent")) // 2
        marker = (match.group("marker") or "").strip()
        kind = {"?": "decision", "-": "branch"}.get(marker, "action")
        text = match.group("text").strip()
        for trial in ALGORITHM_TRIAL.findall(text):
            chars = re.findall(r"[a-z0-9]", trial.lower())
            pattern = r"(?<![a-z0-9])" + r"[^a-z0-9]*".join(chars) + r"(?![a-z0-9])"
            if not chars or not re.search(pattern, evidence_text):
                raise ValueError(f"Algorithm trial label {{{trial}}} is not in Landmark evidence or Sources")
        for number in FOOTNOTE_MARKER.findall(text):
            if number not in source_numbers:
                raise ValueError(f"Algorithm citation [^{number}] has no numbered source")
        steps = [step.strip() for step in text.split(" -> ")] if kind == "action" else [text]
        if any(not step for step in steps):
            raise ValueError("Algorithm chain has an empty step: " + raw)
        node = {"kind": kind, "steps": steps, "children": []}
        while stack and stack[-1][0] >= depth:
            stack.pop()
        if depth == 0:
            roots.append(node)
        elif not stack or stack[-1][0] != depth - 1:
            raise ValueError("Algorithm line is indented more than one level below its parent: " + raw)
        else:
            stack[-1][1]["children"].append(node)
        stack.append((depth, node))
    if not title or not roots:
        raise ValueError("Algorithm needs a title line and at least one node")
    return title, roots


def _algorithm_step_html(step: str, link_trials: bool) -> str:
    trials = ALGORITHM_TRIAL.findall(step)
    label = md_inline(ALGORITHM_TRIAL.sub("", step).strip())
    tags = ""
    if trials:
        names = [html.escape(t.strip()) for t in trials]
        if link_trials:
            names = [f'<a href="#landmark-evidence">{n}</a>' for n in names]
        tags = '<span class="algo-trial">' + " / ".join(names) + "</span>"
    return f'<span class="algo-label">{label}</span>{tags}'


def render_algorithm(title: str, roots: list[dict], link_trials: bool = True, key_html: str | None = None) -> str:
    def node_html(node: dict, caption: str = "") -> str:
        # A condition leading to a single step is drawn as a caption over that step.
        if node["kind"] == "branch" and len(node["children"]) == 1:
            return node_html(node["children"][0], md_inline(node["steps"][0]))
        boxes = "".join(
            f'<div class="algo-node algo-{node["kind"]}">{_algorithm_step_html(step, link_trials)}</div>'
            for step in node["steps"]
        )
        chain = f'<div class="algo-chain">{boxes}</div>'
        if caption:
            chain = f'<div class="algo-captioned"><span class="algo-when">{caption}</span>{chain}</div>'
        children = ""
        if node["children"]:
            children = "<ul>" + "".join(node_html(child) for child in node["children"]) + "</ul>"
        return f"<li>{chain}{children}</li>"

    tree = "<ul>" + "".join(node_html(root) for root in roots) + "</ul>"
    return (
        f'<figure class="algorithm" aria-label="{html.escape(title, quote=True)}">'
        f'<figcaption>{md_inline(title)}</figcaption>'
        f'<div class="algo-scroll"><div class="algo-tree">{tree}</div></div>'
        + '<p class="algo-key">'
        + (key_html or "Red labels name the supporting trial; select one to open the landmark evidence table.")
        + "</p></figure>"
    )


def extract_algorithm_blocks(block: str) -> list[list[str]]:
    """Return the raw lines of each fenced algorithm in an evidence body."""
    found = []
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip() == ALGORITHM_FENCE:
            j = i + 1
            while j < len(lines) and lines[j].strip() != "```":
                j += 1
            if j >= len(lines):
                raise ValueError("Unclosed algorithm fence")
            found.append(lines[i + 1:j])
            i = j
        i += 1
    return found


def md_block_to_html(block: str) -> str:
    """Minimal markdown → HTML for tables, figures, and concise evidence pages."""
    lines = block.splitlines()
    out: list[str] = []
    current_h2 = ""
    existing_ids = {slugify(line.lstrip('#').strip()) for line in lines if line.startswith('#')}
    used_ids = set()
    aliases = {'Diagnosis': ('who-this-applies-to', 'disease-state-definition'),
               'Treatment selection': ('standard-options',),
               'Treatment selection and sequencing': ('standard-options',),
               'Counseling, toxicity, and monitoring': ('toxicity', 'on-treatment-monitoring'),
               'Surveillance and de-escalation': ('surveillance-and-treatment-de-escalation',)}

    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        if not line.strip():
            i += 1
            continue
        if line.strip() == ALGORITHM_FENCE:
            end = i + 1
            while end < len(lines) and lines[end].strip() != "```":
                end += 1
            if end >= len(lines):
                raise ValueError("Unclosed algorithm fence")
            out.append(render_algorithm(*parse_algorithm(lines[i + 1:end], block)))
            i = end + 1
            continue
        css_class = ""
        if line.strip() == "<!-- .cross_trial -->":
            css_class = "cross_trial"
            i += 1
            if i >= len(lines):
                continue
            raw = lines[i]
            line = raw.rstrip()
        if (
            i + 1 < len(lines)
            and "|" in line
            and is_table_divider(lines[i + 1].rstrip())
        ):
            header = table_cells(line)
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                rows.append(table_cells(lines[i]))
                i += 1
            out.append(render_table(header, rows, css_class=css_class))
            continue
        if line.startswith("#### "):
            out.append(f'<h4>{md_inline(line[5:].strip())}</h4>')
            i += 1
            continue
        if line.startswith("### "):
            title = line[4:].strip()
            anchor = slugify(title)
            original = anchor
            suffix = 2
            while anchor in used_ids:
                anchor = original + '-' + str(suffix)
                suffix += 1
            used_ids.add(anchor)
            out.append(f'<h3 id="{anchor}">{md_inline(title)}</h3>')
            i += 1
            continue
        if line.startswith("## "):
            current_h2 = line[3:].strip()
            used_ids.add(slugify(current_h2))
            for anchor in aliases.get(current_h2, ()):
                if anchor not in existing_ids:
                    out.append(f'<span id="{anchor}" class="anchor-alias" aria-hidden="true"></span>')
            out.append(
                f'<h2 id="{slugify(current_h2)}">{md_inline(current_h2)}</h2>'
            )
            i += 1
            continue
        image = re.fullmatch(r"!\[([^\]]*)\]\(([^)\s]+)\)", line)
        if image:
            alt, src = image.groups()
            if src.startswith("/") or ".." in Path(src).parts:
                raise ValueError(f"Figure source must be a relative path: {src}")
            out.append(
                '<figure class="evidence-figure">'
                f'<img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}">'
                "</figure>"
            )
            i += 1
            continue
        ordered = re.match(r"^(\s*)(\d+)\.\s+(.+)", line)
        if ordered:
            in_sources = current_h2.strip().lower() == "sources"
            items: list[tuple[int, str, int | None]] = []
            while i < len(lines):
                nested = re.match(r"^(\s*)(\d+)\.\s+(.+)", lines[i].rstrip())
                if not nested:
                    break
                indent = len(nested.group(1).replace("\t", "  "))
                number = int(nested.group(2)) if in_sources else None
                items.append((indent, nested.group(3), number))
                i += 1
            out.append(render_ordered_list(items, sources=in_sources))
            continue
        bullet = re.match(r"^(\s*)[-*]\s+(.+)", line)
        if bullet:
            items_b: list[tuple[int, str]] = []
            while i < len(lines):
                nested = re.match(r"^(\s*)[-*]\s+(.+)", lines[i].rstrip())
                if not nested:
                    break
                indent = len(nested.group(1).replace("\t", "  "))
                items_b.append((indent, nested.group(2)))
                i += 1
            out.append(render_bullet_list(items_b))
            continue
        out.append(f"<p>{md_inline(line)}</p>")
        i += 1
    return "\n".join(out)


def slugify(text: str) -> str:
    s = text.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def collect_section_headings(block: str) -> list[tuple[str, str]]:
    """Collect (id, title) for each Markdown ## heading in an evidence body."""
    headings: list[tuple[str, str]] = []
    for line in block.splitlines():
        if line.startswith("## "):
            title = line[3:].strip()
            headings.append((slugify(title), title))
    return headings


def render_section_toc(
    headings: list[tuple[str, str]], *, has_phrase: bool
) -> str:
    """Compact sticky in-page TOC for handbook chapter navigation."""
    items = list(headings)
    if has_phrase and any(hid == "epic-phrase" for hid, _ in items):
        # The chapter's own "Epic phrase" pointer section sits just above the phrase.
        items = [("dotphrase", t) if hid == "epic-phrase" else (hid, t) for hid, t in items]
    elif has_phrase:
        insert_at = len(items)
        for i, (hid, _) in enumerate(items):
            if hid in {"guideline-references", "sources", "changelog"}:
                insert_at = i
                break
        items.insert(insert_at, ("dotphrase", "Epic phrase"))
    if not items:
        return ""
    links = "".join(
        f'<a href="#{html.escape(hid, quote=True)}">{html.escape(title)}</a>'
        for hid, title in items
    )
    return (
        '<nav class="section-toc" aria-label="On this page">'
        '<span class="section-toc-label">On this page</span>'
        f'<div class="section-toc-links">{links}</div>'
        "</nav>"
    )


# Render-time chapter order (EP-017). Source files keep their own order, so content
# hashes and reviews are unaffected; each known heading maps to one canonical slot.
CANONICAL_SECTIONS: list[tuple[str, ...]] = [
    ("Disease-state definition", "Disease definition", "Who this applies to"),
    ("Diagnosis",),
    ("Staging and risk classification", "Staging"),
    ("Workup",),
    ("Treatment selection and sequencing", "Treatment selection", "Therapy sequencing", "Standard options"),
    ("Approved drugs and regimens",),
    ("Counseling, toxicity, and monitoring", "Toxicity"),
    ("Surveillance and treatment de-escalation", "Surveillance and de-escalation"),
    ("Landmark evidence",),
    ("Biomarkers", "Commercial tests"),
    ("Upcoming research",),
    ("Epic phrase",),
    ("Guideline references",),
    ("Sources",),
    ("Changelog",),
]
SECTION_SLOT = {title: slot for slot, titles in enumerate(CANONICAL_SECTIONS) for title in titles}
SEQUENCING_HEADINGS = CANONICAL_SECTIONS[4]


def split_sections(block: str) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """Split Markdown into preamble lines and (## heading, lines) sections, ignoring fences."""
    preamble: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    in_fence = False
    for line in block.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            sections.append((line[3:].strip(), [line]))
        elif sections:
            sections[-1][1].append(line)
        else:
            preamble.append(line)
    return preamble, sections


def reorder_sections(block: str) -> str:
    """Return the body with ## sections in canonical order.

    An unknown heading travels with the nearest known heading above it, keeping its
    relative place; unknown headings before any known one stay at the top.
    """
    preamble, sections = split_sections(block)
    groups: list[tuple[int, list[str]]] = []
    for title, lines in sections:
        slot = SECTION_SLOT.get(title)
        if slot is None and groups:
            groups[-1][1].extend(lines)
        else:
            groups.append((-1 if slot is None else slot, list(lines)))
    groups.sort(key=lambda group: group[0])  # stable: equal slots keep source order
    out = list(preamble)
    for _, lines in groups:
        if out and out[-1].strip():
            out.append("")
        out.extend(lines)
    return "\n".join(out) + ("\n" if block.endswith("\n") else "")


# Abbreviation glossary (EP-017). First prose use per chapter becomes <abbr title>.
GLOSSARY_SKIP_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "a", "code", "pre", "th", "abbr",
                      "sup", "script", "style", "button", "select", "option", "label", "summary"}
VOID_TAGS = {"br", "img", "hr", "input", "meta", "link", "wbr", "source", "col"}


def load_glossary(root: Path | None = None) -> list[dict]:
    """Read data/glossary.json; duplicate or incomplete terms fail the build."""
    path = (root or ROOT) / "data/glossary.json"
    if not path.exists():
        return []
    terms = json.loads(path.read_text(encoding="utf-8"))["terms"]
    seen: set[str] = set()
    for entry in terms:
        term = entry.get("term", "").strip()
        if not term or not entry.get("expansion", "").strip():
            raise ValueError("Glossary entry needs a term and an expansion: " + repr(entry))
        if not all(isinstance(c, str) for c in entry.get("skip_in", [])):
            raise ValueError("Glossary skip_in must list chapter ids: " + term)
        if term in seen:  # case-sensitive, like matching: EGFR and eGFR differ
            raise ValueError("Duplicate glossary term: " + term)
        seen.add(term)
    return terms


def chapter_glossary(glossary: list[dict], chapter: str) -> list[dict]:
    """Terms that apply in one chapter; skip_in lists chapters where a term means something else."""
    return [entry for entry in glossary if chapter not in entry.get("skip_in", [])]


def _glossary_pattern(term: str) -> re.Pattern[str]:
    escaped = re.escape(html.escape(term, quote=False))
    # Letters, digits, hyphens and slashes join words; "PR.7" is a trial name, not "PR".
    return re.compile(r"(?<![A-Za-z0-9\-/])" + escaped + r"(?![A-Za-z0-9\-/]|\.\d)")


def tag_abbreviations(fragment: str, glossary: list[dict]) -> str:
    """Wrap the first prose use of each glossary term in <abbr title>.

    Skips headings, links, code, table header cells, citation markers and algorithm
    figures. Matching is case-sensitive and whole-word.
    """
    if not glossary:
        return fragment
    pending = [(entry, _glossary_pattern(entry["term"])) for entry in
               sorted(glossary, key=lambda e: -len(e["term"]))]
    stack: list[tuple[str, bool]] = []
    out: list[str] = []
    for token in re.split(r"(<[^>]+>)", fragment):
        if token.startswith("<"):
            match = re.match(r"<(/?)([a-zA-Z0-9]+)", token)
            if match:
                closing, tag = match.group(1), match.group(2).lower()
                if closing:
                    while stack:
                        if stack.pop()[0] == tag:
                            break
                elif tag not in VOID_TAGS and not token.endswith("/>"):
                    skip = (tag in GLOSSARY_SKIP_TAGS
                            or (tag == "figure" and "algorithm" in token)
                            or (bool(stack) and stack[-1][1]))
                    stack.append((tag, skip))
            out.append(token)
            continue
        if not token or (stack and stack[-1][1]) or not pending:
            out.append(token)
            continue
        hits = []
        for entry, pattern in pending:
            found = pattern.search(token)
            if found:
                hits.append((found.start(), found.end(), entry))
        hits.sort(key=lambda hit: (hit[0], -(hit[1] - hit[0])))
        chosen, cursor = [], 0
        for start, end, entry in hits:
            if start >= cursor:
                chosen.append((start, end, entry))
                cursor = end
        if not chosen:
            out.append(token)
            continue
        used = {id(entry) for _, _, entry in chosen}
        pending = [(e, p) for e, p in pending if id(e) not in used]
        pieces, cursor = [], 0
        for start, end, entry in chosen:
            title = html.escape(entry["expansion"], quote=True)
            pieces.append(token[cursor:start] + f'<abbr title="{title}">{token[start:end]}</abbr>')
            cursor = end
        out.append("".join(pieces) + token[cursor:])
    return "".join(out)


def render_glossary(articles: list[Article], glossary: list[dict]) -> str:
    rows = []
    letters: list[str] = []
    for entry in sorted(glossary, key=lambda e: e["term"].casefold()):
        letter = entry["term"][0].upper() if entry["term"][0].isalpha() else "#"
        anchor = ""
        if letter not in letters:
            letters.append(letter)
            anchor = f' id="glossary-{letter.lower() if letter != "#" else "num"}"'
        rows.append(f'<tr{anchor}><td><abbr title="{html.escape(entry["expansion"], quote=True)}">{html.escape(entry["term"])}</abbr></td>'
                    f'<td>{html.escape(entry["expansion"])}</td><td>{html.escape(entry.get("definition", ""))}</td></tr>')
    jump = " ".join(f'<a href="#glossary-{l.lower() if l != "#" else "num"}">{l}</a>' for l in letters)
    body = ('<header class="page-head"><p class="handbook-eyebrow">Reference</p><h1>Abbreviations</h1>'
            '<p class="lede">Abbreviations used across the chapters. In a chapter, the first use of each one shows its expansion on hover or long-press.</p></header>'
            f'<nav class="az-jump" aria-label="Jump to letter">{jump}</nav>'
            '<section class="evidence"><div class="table-wrap"><table><thead><tr><th>Abbreviation</th><th>Meaning</th><th>Note</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></section>')
    return wiki_shell("Abbreviations", body, depth=0, active=None,
                      nav_html=build_nav(articles, None, 0), search_json=search_index_json(articles, 0))


# Per-disease trial index (EP-017). Built only from one disease's own chapters.
def trial_key(name: str) -> str:
    return "".join(re.findall(r"[a-z0-9]", name.lower()))


def _trial_pattern(label: str) -> re.Pattern[str] | None:
    chars = re.findall(r"[a-z0-9]", label.lower())
    if not chars:
        return None
    return re.compile(r"(?<![a-z0-9])" + r"[^a-z0-9]*".join(chars) + r"(?![a-z0-9])")


def _plain_cell(cell: str) -> str:
    text = FOOTNOTE_MARKER.sub("", cell)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*`]", "", text).strip()


def trial_display_name(cell: str) -> str:
    """Short trial name: the first-column text before its first qualifier."""
    text = re.sub(r"\s*\(?NCT\d{8}\)?", "", _plain_cell(cell))
    cut = len(text)
    for sep in ("; ", ", ", " (", ". ", ": ", " — ", " – "):
        at = text.find(sep)
        if 0 < at < cut:
            cut = at
    return text[:cut].strip(" .;,") or text


def chapter_trials(art: Article) -> list[tuple[str, str]]:
    """(display name, full first-column text) for each landmark row and algorithm label."""
    found: list[tuple[str, str]] = []
    lines = _section_text(art.evidence_body, "Landmark evidence").splitlines()
    i = 0
    while i < len(lines) - 1:
        if "|" in lines[i] and is_table_divider(lines[i + 1].rstrip()):
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                cell = table_cells(lines[i])[0]
                name = trial_display_name(cell)
                if name:
                    found.append((name, _plain_cell(cell)))
                i += 1
            continue
        i += 1
    rows = list(found)
    for block in extract_algorithm_blocks(art.evidence_body):
        for line in block:
            for label in ALGORITHM_TRIAL.findall(line):
                label = label.strip()
                pattern = _trial_pattern(label)
                if pattern and any(pattern.search(full.lower()) for _, full in rows):
                    continue  # whole-name match: same trial as a landmark row
                if label and all(trial_key(label) != trial_key(name) for name, _ in found):
                    found.append((label, label))
    return found


def trial_index_scope(disease_id: str) -> str:
    """Lung is one reference with one index; other diseases index themselves."""
    return "lung" if disease_id.startswith("lung/") else disease_id


_TRIAL_INDEX_CACHE: dict[tuple[str, int], tuple[list[Article], list[dict]]] = {}


def build_trial_index(scope: str, articles: list[Article]) -> list[dict]:
    cached = _TRIAL_INDEX_CACHE.get((scope, id(articles)))
    if cached and cached[0] is articles:
        return cached[1]
    entries = _build_trial_index(scope, articles)
    _TRIAL_INDEX_CACHE[(scope, id(articles))] = (articles, entries)
    return entries


def _build_trial_index(scope: str, articles: list[Article]) -> list[dict]:
    """Merge one disease's trials across its chapters, A–Z.

    Spellings merge on letters and digits only (KEYNOTE-564 = KEYNOTE 564); algorithm
    labels merge with a landmark row by the whole-name rule used for {TRIAL} checks.
    """
    entries: dict[str, dict] = {}
    for art in sorted(articles, key=article_setting_order):
        if trial_index_scope(f"{art.domain}/{art.disease}") != scope:
            continue
        for name, _ in chapter_trials(art):
            key = trial_key(name)
            if not key:
                continue
            entry = entries.setdefault(key, {"name": name, "chapters": []})
            if art not in entry["chapters"]:
                entry["chapters"].append(art)
    return sorted(entries.values(), key=lambda e: (e["name"].casefold(), e["name"]))


def trial_index_href(scope: str) -> str:
    return scope + "/trials.html"


def render_trial_index(scope: str, title: str, articles: list[Article]) -> str:
    depth = scope.count("/") + 1
    prefix = "../" * depth
    entries = build_trial_index(scope, articles)
    letters: list[str] = []
    rows = []
    for entry in entries:
        first = entry["name"][0].upper()
        letter = first if first.isalpha() else "#"
        anchor = ""
        if letter not in letters:
            letters.append(letter)
            anchor = f' id="trials-{letter.lower() if letter != "#" else "num"}"'
        links = " · ".join(f'<a href="{prefix}{a.href}#landmark-evidence">{html.escape(article_setting_label(a))}</a>'
                           for a in entry["chapters"])
        rows.append(f'<tr{anchor}><td>{html.escape(entry["name"])}</td><td>{links}</td></tr>')
    jump = " ".join(f'<a href="#trials-{l.lower() if l != "#" else "num"}">{l}</a>' for l in letters)
    home = (f'<a href="{prefix}lung/index.html">Lung cancer</a>' if scope == "lung"
            else f'<a href="index.html">{html.escape(title)}</a>')
    body = (f'<header class="page-head"><p class="crumb"><a href="{prefix}index.html">Home</a> / {home} / Trial index</p>'
            f'<h1>{html.escape(title)}: trial index</h1>'
            f'<p class="lede">{len(entries)} trials named in the {html.escape(title.lower() if scope != "lung" else "lung cancer")} chapters, A to Z. '
            'Each link opens the landmark evidence table of the chapter that discusses the trial.</p></header>'
            f'<nav class="az-jump" aria-label="Jump to letter">{jump}</nav>'
            '<section class="evidence"><div class="table-wrap trial-index"><table><thead><tr><th>Trial</th><th>Setting(s)</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></section>')
    return wiki_shell(title + " trial index", body, depth=depth, active=None,
                      nav_html=build_nav(articles, None, depth), search_json=search_index_json(articles, depth))


def render_disease_map(disease: dict, articles: list[Article]) -> str:
    """Ordered strip of disease states; navigation only, no clinical claims."""
    lookup = {a.active_key: a for a in articles}
    steps = []
    for n, group in enumerate(disease["groups"], 1):
        links = "".join(f'<li><a href="../../{lookup[key].href}">{html.escape(article_setting_label(lookup[key]))}</a></li>'
                        for key in group["chapters"] if key in lookup)
        steps.append(f'<li class="map-step"><span class="map-num" aria-hidden="true">{n}</span>'
                     f'<a class="map-state" href="overview-{group["id"]}.html">{html.escape(group["title"])}</a>'
                     + (f'<ul>{links}</ul>' if links else '') + '</li>')
    return ('<nav class="disease-map" aria-label="Disease map"><h2>Disease map</h2>'
            f'<ol>{"".join(steps)}</ol></nav>')


def load_articles() -> list[Article]:
    articles: list[Article] = []
    if not PATHWAYS.exists():
        return articles
    for domain_dir in sorted(PATHWAYS.iterdir()):
        if not domain_dir.is_dir() or domain_dir.name.startswith("."):
            continue
        domain = domain_dir.name
        for disease_dir in sorted(domain_dir.iterdir()):
            if not disease_dir.is_dir() or disease_dir.name.startswith("."):
                continue
            # Skip non-pathway files like PATHWAYS.md sitting in domain root
            disease = disease_dir.name
            for setting_dir in sorted(disease_dir.iterdir()):
                if not setting_dir.is_dir():
                    continue
                evid = setting_dir / "evidence.md"
                phrase = setting_dir / "dotphrase.md"
                if not evid.exists():
                    continue
                text = evid.read_text(encoding="utf-8")
                fields = parse_header_fields(text)
                title_m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
                title = title_m.group(1).strip() if title_m else setting_dir.name

                body_start = 0
                for line in text.splitlines():
                    if line.startswith("## "):
                        body_start = text.find(line)
                        break
                body = text[body_start:] if body_start else text

                trigger = ""
                phrase_lines: list[str] = []
                phrase_text = ""
                phrase_controls: list[PhraseControl] = []
                if phrase.exists():
                    ptext = phrase.read_text(encoding="utf-8").strip()
                    plines = ptext.splitlines()
                    if plines:
                        trigger = plines[0].strip()
                        phrase_lines = [ln for ln in plines[1:] if ln.strip()]
                        phrase_text = "\n".join(plines)
                        phrase_controls = parse_phrase_controls(phrase_text)

                art = Article(
                    domain=domain,
                    disease=disease,
                    setting=setting_dir.name,
                    title=title,
                    last_reviewed=fields.get("last reviewed", ""),
                    next_review=fields.get("next review", ""),
                    status=fields.get("status", ""),
                    purpose=fields.get("purpose", ""),
                    evidence_body=body,
                    trigger=trigger,
                    phrase_lines=phrase_lines,
                    phrase_text=phrase_text,
                    phrase_controls=phrase_controls,
                )
                art.search_blob = " ".join(
                    [
                        art.title,
                        art.domain,
                        art.disease,
                        art.setting,
                        art.status,
                        art.evidence_body,
                        art.phrase_text,
                    ]
                ).lower()
                articles.append(art)
    return articles


def article_setting_order(article: Article):
    bladder = ['nmibc', 'neoadjuvant-mibc', 'bladder-preservation', 'adjuvant-urothelial', 'muc', 'post-ev-pembrolizumab', 'relapse-after-perioperative-therapy']
    if article.domain == 'gu' and article.disease == 'bladder':
        setting = article.setting.lower()
        return (bladder.index(setting) if setting in bladder else len(bladder), setting)
    return (0, article.setting.lower())


def article_setting_label(article: Article) -> str:
    return SETTING_LABEL.get(
        (article.domain, article.disease, article.setting), article.title.split("→")[-1].strip()
    )


def list_inbox() -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    if not INBOX.exists():
        return items
    for path in sorted(INBOX.glob("*.md"), reverse=True):
        if path.name.lower() == "readme.md":
            continue
        text = path.read_text(encoding="utf-8")
        title_m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        title = title_m.group(1).strip() if title_m else path.stem
        preview = ""
        for line in text.splitlines():
            if line.startswith("- ") or line.startswith("* "):
                preview = line.lstrip("-* ").strip()
                break
        items.append(
            {
                "name": path.name,
                "title": title,
                "preview": preview[:160],
                "href": "inbox.html#" + path.stem,
                "body": text,
            }
        )
    return items


def wiki_shell(
    title: str,
    body: str,
    *,
    depth: int,
    active: str | None,
    nav_html: str,
    search_json: str,
) -> str:
    prefix = "../" * depth if depth else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — {WIKI_NAME}</title>
<meta name="description" content="Personal medical oncology handbook with source-linked evidence, clinical pathways, and Epic phrases.">
<link rel="stylesheet" href="{prefix}assets/wiki.css">
<link rel="stylesheet" href="{prefix}assets/handbook.css">
<script defer src="{prefix}assets/search-index.js"></script>
<script defer src="{prefix}assets/wiki.js"></script>
<script defer src="{prefix}assets/handbook.js"></script>
<script defer src="{prefix}assets/database.js"></script>
</head>
<body>
<a class="skip-link" href="#handbook-main">Skip to chapter</a>
<div class="wiki">
<aside class="sidebar">
  <div class="brand"><a href="{prefix}index.html">{WIKI_NAME}</a></div>
  <p class="brand-caption">Personal reference · Living evidence</p>
  <label class="search-label" for="wiki-search">Search</label>
  <input id="wiki-search" type="search" placeholder="Disease, trial, drug…" autocomplete="off">
  <div id="search-results" class="search-results" aria-live="polite" hidden></div>
  <details class="chapter-navigation" open>
  <summary>Browse chapters</summary>
  <nav class="nav" aria-label="Topics">
{nav_html}
  </nav>
  </details>
  <p class="sidebar-foot"><a href="{prefix}index.html">Handbook home</a><br>
  <a href="{prefix}conference-highlights.html">Conference highlights</a><br>
  <a href="{prefix}evidence.html">Evidence database</a><br>
  <a href="{prefix}coverage.html">Coverage &amp; review status</a><br>
  <a href="{prefix}workspace.html">My workspace</a><br>
  <a href="{prefix}updates.html">Evidence updates &amp; change log</a><br>
  <a href="{prefix}glossary.html">Abbreviations</a><br>
  <a href="{prefix}standards.html">Citation &amp; review standards</a><br>
  <a href="{prefix}inbox.html">Unreviewed inbox</a></p>
</aside>
<main class="main" id="handbook-main" tabindex="-1">
<div class="handbook-toolbar"><span>Personal Med-Onc Handbook</span>
<a class="handbook-button" href="{prefix}workspace.html">My workspace</a></div>
{body}
</main>
</div>
<dialog id="review-dialog" aria-labelledby="review-title">
<form method="dialog" class="review-dialog-head"><h2 id="review-title">Review notebook</h2>
<button type="submit" class="handbook-button">Close</button></form>
<p id="review-context" class="meta"></p>
<p class="review-help">Save a proposed change, then copy it into your handbook chat for verification and revision. Notes stay in this browser; they do not change the chapter or sync across devices.</p>
<label for="review-note">Proposed edit or question</label>
<textarea id="review-note" rows="7" placeholder="Which passage should change, and what would make it more useful?"></textarea>
<div class="review-actions"><button type="button" class="handbook-button primary" id="review-save">Save note</button>
<button type="button" class="handbook-button" id="review-copy">Copy edit request</button>
<button type="button" class="handbook-button" id="review-export">Export all notes</button></div>
<p id="review-status" role="status" aria-live="polite"></p>
<h3>Saved notes</h3><ul id="review-notes-list"></ul>
</dialog>
<script type="application/json" id="wiki-index" data-root="{prefix}">[]</script>
</body>
</html>
"""


def build_nav(articles: list[Article], active: str | None, depth: int) -> str:
    prefix = "../" * depth if depth else ""
    by_key: dict[tuple[str, str], list[Article]] = defaultdict(list)
    domains_present: set[str] = set()
    for a in articles:
        by_key[(a.domain, a.disease)].append(a)
        domains_present.add(a.domain)
    for domain, disease in PLANNED:
        domains_present.add(domain)

    parts: list[str] = []
    structure = {d['id']: d for d in load_structure(ROOT)['diseases']}
    for domain in DOMAIN_ORDER:
        if domain not in domains_present:
            continue
        dlabel = DOMAIN_LABEL.get(domain, domain.title())
        parts.append(f'    <div class="nav-domain">' + (f'<a href="{prefix}lung/index.html">Lung cancer</a>' if domain == 'lung' else html.escape(dlabel)) + '</div>')
        diseases = DISEASE_ORDER.get(domain, [])
        # Include any unexpected diseases that have articles
        extra = sorted({d for (dom, d) in by_key if dom == domain} - set(diseases))
        for disease in diseases + extra:
            arts = sorted(by_key.get((domain, disease), []), key=article_setting_order)
            planned = PLANNED.get((domain, disease), [])
            if not arts and not planned:
                continue
            node = structure.get(domain + '/' + disease)
            if node:
                expanded = ' open' if active and active.startswith(node['id'] + '/') else ''
                parts.append(f'<details class="nav-disease-tree"{expanded}><summary>{html.escape(node["title"])}</summary>')
                parts.append(f'<a class="overview-link" href="{prefix}{node["id"]}/index.html">Disease overview</a>')
                scope = trial_index_scope(node['id'])
                if build_trial_index(scope, articles):
                    parts.append(f'<a class="overview-link" href="{prefix}{trial_index_href(scope)}">Trial index</a>')
                lookup = {a.active_key: a for a in arts}
                for group in node['groups']:
                    opened = ' open' if active in group['chapters'] else ''
                    parts.append(f'<details class="nav-state-tree"{opened}><summary>{html.escape(group["title"])}</summary><ul>')
                    parts.append(f'<li><a href="{prefix}{node["id"]}/overview-{group["id"]}.html">Overview</a></li>')
                    for key in group['chapters']:
                        if key in lookup:
                            a = lookup[key]
                            cls = ' class="active"' if key == active else ''
                            aria = ' aria-current="page"' if key == active else ''
                            parts.append(f'<li{cls}><a{aria} href="{prefix}{a.href}">{html.escape(article_setting_label(a))}</a></li>')
                    parts.append('</ul></details>')
                parts.append('</details>')
                continue
            label = DISEASE_LABEL.get(disease, disease)
            parts.append(
                f'    <div class="nav-group"><div class="nav-disease">{html.escape(label)}</div><ul>'
            )
            for a in arts:
                cls = "active" if active == a.active_key else ""
                stale = ' <span class="pill stale">stale</span>' if a.is_stale else ""
                stub = ' <span class="pill stub">stub</span>' if a.is_stub else ""
                parts.append(
                    f'      <li class="{cls}"><a href="{prefix}{a.href}">{html.escape(article_setting_label(a))}</a>{stale}{stub}</li>'
                )
            for label_p in planned:
                parts.append(
                    f'      <li class="planned"><span>{html.escape(label_p)}</span> '
                    f'<span class="pill muted">not started</span></li>'
                )
            parts.append("    </ul></div>")
    return "\n".join(parts)


def search_index_json(articles: list[Article], depth: int) -> str:
    prefix = "../" * depth if depth else ""
    rows = [
        {
            "title": a.title,
            "href": prefix + a.href,
            "domain": a.domain,
            "disease": a.disease,
            "setting": a.setting,
            "blob": a.search_blob,
        }
        for a in articles
    ]
    if any(d['id'].startswith('lung/') for d in load_structure(ROOT)['diseases']):
        rows.append({'title': 'Lung cancer reference', 'href': prefix + 'lung/index.html', 'domain': 'lung', 'disease': 'lung', 'setting': 'overview', 'blob': 'lung cancer NSCLC SCLC biomarkers sequencing landmark trials'})
    for disease in load_structure(ROOT)['diseases']:
        rows.append({'title': disease['title'] + ' — overview', 'href': prefix + disease['id'] + '/index.html',
                     'domain': disease['id'].split('/')[0], 'disease': disease['id'].split('/')[1], 'setting': 'overview', 'blob': disease['title']})
        for group in disease['groups']:
            title = disease['title'] + ' → ' + group['title']
            rows.append({'title': title, 'href': prefix + disease['id'] + '/overview-' + group['id'] + '.html',
                         'domain': disease['id'].split('/')[0], 'disease': disease['id'].split('/')[1], 'setting': group['id'], 'blob': title})
    rows.append({'title': 'Conference highlights', 'href': prefix + 'conference-highlights.html',
                 'domain': 'gu', 'disease': 'conference', 'setting': 'highlights',
                 'blob': 'conference highlights meeting congress newsletter ESMO ASCO GU lung NSCLC SCLC WCLC ELCC'})
    for issue in load_conference_issues():
        for item in issue.get('items', []):
            title = item['title'] + ' (' + item.get('meeting_label', issue['title']) + ')'
            rows.append({'title': title, 'href': prefix + 'conference-highlights.html#' + item['id'],
                         'domain': item.get('domain', issue.get('domain', 'gu')), 'disease': item.get('disease', ''), 'setting': 'conference',
                         'blob': ' '.join([title, item.get('summary', ''), item.get('interpretation', ''),
                                           item.get('limitations', ''), item.get('disease', '')]).lower()})
    return json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")


def load_conference_issues() -> list[dict]:
    """Read editorial issue data. Independent approval is enforced by the publishing gate."""
    path = ROOT / 'data/conference-highlights.json'
    if not path.exists():
        return []
    issues = json.loads(path.read_text(encoding='utf-8')).get('issues', [])
    used_ids = set()
    for issue in issues:
        for entry in [issue] + issue.get('items', []):
            identifier = entry.get('id', '')
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', identifier) or identifier in used_ids:
                raise ValueError('Conference highlights require unique stable lowercase IDs: ' + identifier)
            used_ids.add(identifier)
        for item in issue.get('items', []):
            if not item.get('sources'):
                raise ValueError('Conference highlight requires source links: ' + item['id'])
    return sorted(issues, key=lambda issue: (issue.get('year', 0), issue.get('date', '')), reverse=True)


def conference_link(url: str, label: str) -> str:
    """Escape content and reject executable/protocol-relative link targets."""
    from urllib.parse import urlsplit
    parts = urlsplit(url)
    if parts.scheme not in ('', 'http', 'https') or (not parts.scheme and parts.netloc) or '\\' in url or any(ord(c) < 32 for c in url):
        raise ValueError('Invalid conference link target')
    return f'<a href="{html.escape(url, quote=True)}">{html.escape(label)}</a>'


def render_conference_highlights(articles: list[Article]) -> str:
    issues = load_conference_issues()
    parts = ['<header class="page-head conference-masthead"><p class="handbook-eyebrow">Oncology meeting briefing</p>',
             '<h1>Conference highlights</h1><p class="lede">Concise meeting reports with the result, clinical interpretation, and limitations. Follow the chapter links for the full treatment context.</p></header>']
    if not issues:
        parts.append('<p>Conference briefs will appear here after source verification and independent review.</p>')
    else:
        parts.append('<nav class="conference-issues" aria-label="Conference issues">' + ' · '.join(
            conference_link('#' + issue['id'], issue['title']) for issue in issues) + '</nav>')
    parts.append('<nav aria-label="Conference specialties">' + conference_link('#gu-highlights', 'GU oncology') + ' · ' + conference_link('#lung-highlights', 'Lung cancer') + '</nav>')
    for domain, label in [('gu', 'GU oncology'), ('lung', 'Lung cancer')]:
        domain_issues = [issue for issue in issues if issue.get('domain', 'gu') == domain]
        parts.append(f'<section id="{domain}-highlights"><h2>{label} conference highlights</h2>')
        if not domain_issues:
            parts.append('<p>Meeting reports will appear here after source verification and independent review.</p>')
        for issue in domain_issues:
            parts.append(f'<section class="conference-issue" id="{issue["id"]}" aria-labelledby="{issue["id"]}-title">')
            parts.append(f'<header class="conference-issue-head"><h2 id="{issue["id"]}-title">{html.escape(issue["title"])}</h2>')
            if issue.get('date'):
                parts.append('<p class="meta">Brief updated ' + html.escape(issue['date']) + '</p>')
            if issue.get('intro'):
                parts.append('<p>' + html.escape(issue['intro']) + '</p>')
            parts.append('</header>')
            parts.append('<nav class="conference-index" aria-label="Reports in this issue"><ul>' + ''.join(
                '<li>' + conference_link('#' + item['id'], item['title']) + '</li>' for item in issue.get('items', [])) + '</ul></nav>')
            parts.append('<div class="conference-stories">')
            for item in issue.get('items', []):
                key = item['id']
                sources = item.get('sources', [])
                parts.append(f'<article class="conference-story" id="{key}" aria-labelledby="{key}-title">')
                meeting_label = item.get('meeting_label', issue['meeting'] + ' ' + str(issue['year']))
                status_label = item.get('status', '').removeprefix(meeting_label + ' · ')
                meta = [item.get('disease', ''), '(' + meeting_label + ')', status_label]
                parts.append('<p class="conference-kicker">' + html.escape(' · '.join(x for x in meta if x)) + '</p>')
                parts.append(f'<h3 id="{key}-title">{html.escape(item["title"])}</h3>')
                for field, label in [('summary', ''), ('interpretation', 'Clinical interpretation'), ('limitations', 'What remains uncertain')]:
                    value = item.get(field, '')
                    if not value:
                        continue
                    references = item.get(field + '_refs', list(range(1, len(sources) + 1)))
                    if not references or any(not isinstance(n, int) or n < 1 or n > len(sources) for n in references):
                        raise ValueError('Invalid conference source reference: ' + key + '/' + field)
                    marks = ''.join(f'<sup><a href="#{key}-ref-{n}" aria-label="Source {n}">[{n}]</a></sup>' for n in references)
                    if label:
                        parts.append('<h4>' + label + '</h4>')
                    parts.append('<p>' + html.escape(value) + ' ' + marks + '</p>')
                if item.get('chapter_links'):
                    parts.append('<p class="conference-chapters">In the handbook · ' + ' · '.join(
                        conference_link(link['href'], link['label']) for link in item['chapter_links']) + '</p>')
                parts.append('<ol class="conference-sources" aria-label="Sources">')
                for n, source in enumerate(sources, 1):
                    parts.append(f'<li id="{key}-ref-{n}">' + conference_link(source['url'], source['label']) + '</li>')
                parts.append('</ol></article>')
            parts.append('</div></section>')
        parts.append('</section>')
    return wiki_shell('Conference highlights', ''.join(parts), depth=0, active=None,
                      nav_html=build_nav(articles, None, 0), search_json=search_index_json(articles, 0))


def render_home(articles: list[Article], inbox: list[dict[str, str]]) -> str:
    stale = [a for a in articles if a.is_stale]
    stubs = [a for a in articles if a.is_stub]
    nav = build_nav(articles, None, 0)
    sjson = search_index_json(articles, 0)

    start_bits: list[str] = []
    if inbox:
        start_bits.append(
            f'<li><a href="inbox.html"><strong>{len(inbox)}</strong> inbox item(s)</a> awaiting review</li>'
        )
    else:
        start_bits.append("<li>Inbox empty</li>")
    if stale:
        for a in stale:
            start_bits.append(
                f'<li class="warn"><a href="{a.href}">{html.escape(a.setting)}</a> — '
                f'next review {html.escape(a.next_review)} (overdue)</li>'
            )
    else:
        start_bits.append("<li>No articles past next-review date</li>")

    cards: list[str] = []
    structure = {d['id']: d for d in load_structure(ROOT)['diseases']}
    by_domain: dict[str, list[Article]] = defaultdict(list)
    for a in articles:
        by_domain[a.domain].append(a)

    for domain in DOMAIN_ORDER:
        arts = by_domain.get(domain, [])
        planned_diseases = {d for (dom, d) in PLANNED if dom == domain}
        if not arts and not planned_diseases:
            continue
        dlabel = DOMAIN_LABEL.get(domain, domain.title())
        domain_heading = '<a href="lung/index.html">Lung cancer</a>' if domain == 'lung' else html.escape(dlabel)
        cards.append(f'<section class="home-section"><h2>{domain_heading}</h2>')
        diseases = DISEASE_ORDER.get(domain, [])
        extra = sorted({a.disease for a in arts} - set(diseases))
        for disease in diseases + extra:
            disease_arts = sorted([a for a in arts if a.disease == disease], key=article_setting_order)
            planned = PLANNED.get((domain, disease), [])
            if not disease_arts and not planned:
                continue
            node = structure.get(domain + '/' + disease)
            if node:
                cards.append(f'<h3 class="disease-h"><a href="{node["id"]}/index.html">{html.escape(node["title"])}</a></h3><ul class="overview-grid">')
                for group in node['groups']:
                    count = 'Clinical content planned' if node.get('scaffold') and not group['chapters'] else f'{len(group["chapters"])} subchapter(s)' + (f', {len(group["planned"])} in preparation' if group.get('planned') else '')
                    cards.append(f'<li><a href="{node["id"]}/overview-{group["id"]}.html">{html.escape(group["title"])}</a><span class="meta">{count}</span></li>')
                cards.append('</ul>')
                continue
            label = DISEASE_LABEL.get(disease, disease)
            cards.append(f'<h3 class="disease-h">{html.escape(label)}</h3><ul class="article-list">')
            for a in disease_arts:
                meta = []
                if a.last_reviewed:
                    meta.append(f"reviewed {html.escape(a.last_reviewed)}")
                if a.is_stub:
                    meta.append("stub")
                if a.is_stale:
                    meta.append("stale")
                meta_s = " · ".join(meta)
                cards.append(
                    f'<li><a href="{a.href}"><strong>{html.escape(article_setting_label(a))}</strong></a>'
                    f'<span class="meta">{meta_s}</span>'
                    f'<div class="blurb">{html.escape(a.purpose)}</div></li>'
                )
            for label_p in planned:
                cards.append(
                    f'<li class="planned"><strong>{html.escape(label_p)}</strong>'
                    f'<span class="meta">not started</span></li>'
                )
            cards.append("</ul>")
        cards.append("</section>")

    stubs_note = (
        f'<p class="lede">{len(stubs)} of {len(articles)} articles still marked stub — '
        "expand before relying on them in clinic.</p>"
        if stubs
        else ""
    )

    body = f"""
<header class="page-head">
  <p class="handbook-eyebrow">Alex’s personal oncology reference</p>
  <h1>{WIKI_NAME}</h1>
  <p class="lede">A working handbook for clinic and study, organized by disease and setting.
  Find diagnosis, staging, workup, commercial tests, prescribing, monitoring, and counseling in each clinical chapter.</p>
  <div class="handbook-summary"><span>{len(articles)} chapters</span><span>Source-linked evidence</span><span>Epic phrases</span></div>
  {stubs_note}
</header>
<section class="conference-home"><p class="handbook-eyebrow">From the meetings</p><h2><a href="conference-highlights.html">Conference highlights</a></h2><p>Read concise GU and lung meeting briefs, key results, and what they mean for practice, with links to the relevant clinical chapters.</p></section>
<section class="saved-chapters"><h2>Your saved chapters</h2><ul id="saved-chapters-list"><li>Use “Save chapter” on a chapter to keep it here.</li></ul></section>
<section class="start-here">
  <h2>Review queue</h2>
  <ul>
    {"".join(start_bits)}
  </ul>
</section>
{"".join(cards)}
<section class="handbook-workflow"><h2>Make this handbook yours</h2>
<p>Save the chapters you return to. Select a passage and choose Refine this chapter to draft a change.
Use <a href="workspace.html">My workspace</a> for synced notes and draft revisions. Review the <a href="coverage.html">coverage map</a> and <a href="updates.html">evidence update log</a>; clinical revisions must pass the <a href="standards.html">citation and review standards</a>.</p>
<p>Coverage includes GU oncology, lung cancer, and gene / cellular therapy. Other specialties can be added as reviewed chapters; planned entries are not clinical guidance.</p></section>
<p class="gen-note">Each chapter shows its own evidence-review scope. Saved chapter shortcuts stay in this browser; signed-in workspace notes and drafts sync across devices.</p>
"""
    return wiki_shell("Home", body, depth=0, active=None, nav_html=nav, search_json=sjson)


def render_lung_home(articles: list[Article]) -> str:
    """A single entry point into the lung reference without duplicating clinical guidance."""
    lookup = {a.active_key: a for a in articles if a.domain == 'lung'}
    cards = []
    for disease in load_structure(ROOT)['diseases']:
        if not disease['id'].startswith('lung/'):
            continue
        cards.append('<section class="home-section"><h2><a href="' + disease['id'].split('/')[1] + '/index.html">' + html.escape(disease['title']) + '</a></h2>')
        for group in disease['groups']:
            cards.append('<h3>' + html.escape(group['title']) + '</h3><ul class="overview-grid">')
            for key in group['chapters'] + group.get('planned', []):
                article = lookup.get(key)
                if article:
                    cards.append('<li><a href="../' + article.href + '">' + html.escape(article_setting_label(article)) + '</a><p>' + html.escape(article.purpose) + '</p></li>')
                else:
                    cards.append('<li>' + html.escape(key.split('/')[-1].replace('-', ' ').title()) + '<p class="meta">Chapter in preparation.</p></li>')
            cards.append('</ul>')
        cards.append('</section>')
    body = '<header class="page-head"><p class="crumb"><a href="../index.html">Home</a> / Lung cancer</p><p class="handbook-eyebrow">Clinical reference</p><h1>Lung cancer</h1><p class="lede">NSCLC and SCLC by disease setting, with dedicated molecular pathways, therapy sequencing, landmark evidence and clinic counseling.</p></header>'
    body += '<p><a href="trials.html">Lung trial index</a> · <a href="../conference-highlights.html#lung-highlights">Lung conference highlights</a> · <a href="../evidence.html">Search trial evidence</a> · <a href="../coverage.html">Coverage and review status</a></p>'
    reference = lookup.get('lung/reference/diagnosis-staging-testing')
    if reference:
        blocks = extract_algorithm_blocks(reference.evidence_body)
        if blocks:
            title, roots = parse_algorithm(blocks[0], reference.evidence_body)
            body += render_algorithm(title, roots, link_trials=False, key_html=(
                'Red labels name the supporting trial. Citations and reviewed evidence are in <a href="../'
                + reference.href + '#treatment-selection-and-sequencing">' + html.escape(reference.title)
                + '</a> and each setting chapter.')).replace('href="#ref-', 'href="../' + reference.href + '#ref-')
    body += ''.join(cards)
    body += '<p class="meta">Each chapter records its source-review scope and remaining evidence limits. Guideline-reference reconciliation is tracked in the coverage map.</p>'
    return wiki_shell('Lung cancer', body, depth=1, active=None, nav_html=build_nav(articles, None, 1), search_json=search_index_json(articles, 1))


def render_overview(disease, articles, group=None):
    """Navigation pages link to canonical clinical chapters without duplicating claims."""
    title = disease['title'] + (' → ' + group['title'] if group else '')
    lookup = {a.active_key: a for a in articles}
    groups = [group] if group else disease['groups']
    cards = []
    for item in groups:
        if not group:
            cards.append(f'<h2><a href="overview-{item["id"]}.html">{html.escape(item["title"])}</a></h2>')
        cards.append('<ul class="overview-grid">')
        if disease.get('scaffold') and not item['chapters']:
            cards.append('<li><p>Clinical content planned.</p></li>')
        for key in item['chapters']:
            a = lookup.get(key)
            if a:
                cards.append(f'<li><a href="../../{a.href}">{html.escape(article_setting_label(a))}</a><p>{html.escape(a.purpose)}</p></li>')
        cards.append('</ul>')
    parent = f'<a href="index.html">{html.escape(disease["title"])}</a> / ' if group else ''
    domain_label = DOMAIN_LABEL.get(disease['id'].split('/')[0], 'Oncology')
    description = 'Section structure is ready. Clinical chapters will be added here after source verification and review.' if disease.get('scaffold') else 'Choose the clinical setting. Each chapter contains the diagnostic criteria, workup, testing, treatment evidence, and practical prescribing guidance for that setting.'
    disease_tools = ''
    if not group and not disease.get('scaffold'):
        scope = trial_index_scope(disease['id'])
        if build_trial_index(scope, articles):
            disease_tools += f'<p class="disease-links"><a href="../../{trial_index_href(scope)}">Trial index</a>: every trial named in these chapters, A to Z.</p>'
        disease_tools += render_disease_map(disease, articles)
    footer = 'Section outline created 2026-11-16.' if disease.get('scaffold') else 'Clinical criteria, citations, and review scope are recorded in the linked chapters.'
    body = f'''<header class="page-head"><p class="crumb"><a href="../../index.html">Home</a> / {html.escape(domain_label)} / {parent}{html.escape(group['title'] if group else disease['title'])}</p>
<p class="handbook-eyebrow">Disease-state guide</p><h1>{html.escape(title)}</h1>
<p class="lede">{description}</p></header>
{disease_tools}{''.join(cards)}
<p class="meta">{footer}</p>'''
    return wiki_shell(title, body, depth=2, active=None, nav_html=build_nav(articles, None, 2), search_json=search_index_json(articles, 2))


def render_article(art: Article, articles: list[Article]) -> str:
    depth = art.depth
    nav = build_nav(articles, art.active_key, depth)
    sjson = search_index_json(articles, depth)
    prefix = "../" * depth

    badges: list[str] = []
    if art.is_stub:
        badges.append('<span class="pill stub">stub</span>')
    if art.is_stale:
        badges.append('<span class="pill stale">stale</span>')
    badge_html = " ".join(badges)

    related = RELATED.get((art.domain, art.disease, art.setting), [])
    related_html = ""
    if related:
        links = []
        for dom, d, s, label in related:
            links.append(
                f'<a href="{prefix}{dom}/{d}/{s.lower()}.html">{html.escape(label)}</a>'
            )
        related_html = (
            '<nav class="related"><span>See also:</span> ' + " · ".join(links) + "</nav>"
        )

    phrase_block = ""
    if art.phrase_text:
        b64 = base64.b64encode(art.phrase_text.encode("utf-8")).decode("ascii")
        lis = "".join(
            f"<li>{render_phrase_line(ln.lstrip('- ').strip(), art.phrase_controls)}</li>"
            for ln in art.phrase_lines
        )
        phrase_tools = render_phrase_tools(art)
        phrase_tools_block = f"  {phrase_tools}\n" if phrase_tools else ""
        phrase_block = f"""
<section class="phrase" id="dotphrase">
  <div class="phrase-head">
    <h2>Epic phrase</h2>
    <button type="button" class="copy-btn" data-copy-b64="{b64}">Copy</button>
  </div>
  <p class="trigger"><code>{html.escape(art.trigger)}</code></p>
{phrase_tools_block}  <ul class="phrase-body">{lis}</ul>
  <p class="src"><a href="{prefix}{art.md_rel}/dotphrase.md">Phrase source</a></p>
</section>
"""

    ordered_body = reorder_sections(art.evidence_body)
    evidence_rest = tag_abbreviations(md_block_to_html(ordered_body),
                                     chapter_glossary(load_glossary(), art.active_key))
    references_marker = '<h2 id="guideline-references">'
    if phrase_block and references_marker in evidence_rest:
        clinical_content, bottom_references = evidence_rest.split(
            references_marker, maxsplit=1
        )
        evidence_rest = f"{clinical_content}{phrase_block}{references_marker}{bottom_references}"
        phrase_block = ""
    dlabel = DOMAIN_LABEL.get(art.domain, art.domain)
    dislabel = DISEASE_LABEL.get(art.disease, art.disease)
    context = chapter_context(ROOT, art.active_key)
    breadcrumb = html.escape(dislabel)
    kicker = html.escape(dislabel)
    if context:
        breadcrumb = f'<a href="{prefix}{context["disease_href"]}">{html.escape(context["disease_title"])}</a> / <a href="{prefix}{context["group_href"]}">{html.escape(context["group_title"])}</a>'
        kicker = f'{html.escape(context["disease_title"])} · {html.escape(context["group_title"])}'
    section_toc = render_section_toc(
        collect_section_headings(ordered_body),
        has_phrase=bool(art.phrase_text),
    )
    trials_link = ""
    if context:
        scope = trial_index_scope(context["disease_href"].rsplit("/", 1)[0])
        if build_trial_index(scope, articles):
            trials_link = f' · <a href="{prefix}{trial_index_href(scope)}">Trial index</a>'

    body = f"""
<article data-chapter-path="{html.escape(art.href, quote=True)}" data-chapter-title="{html.escape(art.title, quote=True)}" data-chapter-source="{html.escape(art.md_rel, quote=True)}/evidence.md">
<header class="page-head">
  <p class="crumb"><a href="{prefix}index.html">Home</a> /
  {html.escape(dlabel)} / {breadcrumb} / {html.escape(article_setting_label(art))}</p>
  <p class="chapter-kicker">{kicker}</p>
  <h1>{html.escape(article_setting_label(art))} {badge_html}</h1>
  <div class="chapter-actions"><button type="button" class="handbook-button" id="chapter-save" aria-pressed="false">Save chapter</button>
  <a class="handbook-button" data-cloud-edit href="{prefix}workspace.html?chapter={art.domain}/{art.disease}/{art.setting}">Refine this chapter</a>
  <button type="button" class="handbook-button" id="chapter-print">Print chapter</button></div>
  {related_html}
</header>
<div class="chapter-layout">
{section_toc}
<div class="chapter-body">
<section class="evidence" id="evidence">
  <h2 class="sr-only">Evidence page</h2>
  {evidence_rest}
</section>

{phrase_block}
<footer class="review-status" aria-labelledby="review-status-title">
  <h2 id="review-status-title">Review status</h2>
  <p>Last reviewed {html.escape(art.last_reviewed or "—")} · Next review {html.escape(art.next_review or "—")}</p>
  <p class="status-line">{html.escape(art.status)}</p>
  <div class="verification-banner" data-verification="{art.domain}/{art.disease}/{art.setting}"></div>
  <p class="src"><a href="{prefix}{art.md_rel}/evidence.md">Chapter source</a> · <a href="{prefix}standards.html">Citation standards</a> · <a href="{prefix}glossary.html">Abbreviations</a>{trials_link}</p>
</footer>
</div>
</div>
</article>
"""
    return wiki_shell(
        art.title, body, depth=depth, active=art.active_key, nav_html=nav, search_json=sjson
    )


def render_inbox(articles: list[Article], inbox: list[dict[str, str]]) -> str:
    nav = build_nav(articles, "inbox", 0)
    sjson = search_index_json(articles, 0)
    if not inbox:
        items_html = "<p>Inbox is empty. Monthly PubMed refresh writes here; promote into pathway evidence after review.</p>"
    else:
        blocks = []
        for item in inbox:
            body_html = md_block_to_html(item["body"])
            blocks.append(
                f'<section class="inbox-item" id="{html.escape(Path(item["name"]).stem)}">'
                f'<h2>{html.escape(item["title"])}</h2>'
                f'<p class="meta"><code>{html.escape(item["name"])}</code></p>'
                f"{body_html}</section>"
            )
        items_html = "\n".join(blocks)

    body = f"""
<header class="page-head">
  <h1>Inbox</h1>
  <p class="lede">Unreviewed deltas. Do not trust these as clinic SOC until promoted into
  <code>pathways/.../evidence.md</code>.</p>
</header>
{items_html}
"""
    return wiki_shell("Inbox", body, depth=0, active="inbox", nav_html=nav, search_json=sjson)


def render_standards(articles: list[Article]) -> str:
    body = '''<header class="page-head"><p class="handbook-eyebrow">How this handbook is maintained</p>
<h1>Citation &amp; review standards</h1>
<p class="lede">The existing wiki rules remain the editorial standard for this personal handbook.</p></header>
<section class="evidence">
<h2>Source before claim</h2>
<ul><li>Read the primary source and supporting passage before retaining a clinical claim. Match the population, intervention, comparator, endpoint, direction, and magnitude.</li>
<li>Use primary trials, regulatory labels, and setting-specific society guidance. Record PMID/DOI or trial identifier, direct link, supporting section/table/figure, and retrieval date.</li>
<li>Attempt full text when available. Label abstract-only, conference, registry, inaccessible, observational, and preclinical evidence explicitly. Never imply that a citation marker alone proves verification.</li>
<li>Keep a claim-to-source ledger for substantive updates. Preserve source discrepancies and unresolved questions; soften or remove unsupported claims.</li></ul>
<h2>Numbers and interpretation</h2>
<ul><li>Verify each number against the actual source, including denominator, time point, comparator, confidence level, units, and data cutoff. Never invent results or missing methods.</li>
<li>Name both arms when quoting comparative benefit or toxicity. Label single-arm findings. Distinguish association from causality and exploratory from prespecified analyses.</li>
<li>Do not turn an indirect comparison, feasibility result, or failed noninferiority test into evidence of equivalence. State immature or unreported survival outcomes.</li>
<li>Retain source-adjacent numbered citations linked to the chapter’s Sources. Keep guideline version/access limits visible. Follow the existing rule against ARR/NNT.</li></ul>
<h2>Independent review before publication</h2><p>Separate AI disease-specialist and journal-editor reviewers must approve the final clinical content revision. Authors cannot approve their own work. Missing or stale approvals and unresolved consequential findings hold publication. Reviews show their actual scope and are not human specialist certification.</p><h2>Clinical chapter structure</h2>
<p>Show recent relevant primary studies, updated readouts and current trials prominently while retaining foundational evidence. Newer does not imply stronger: keep randomized, single-arm, observational and registry-only evidence distinct. The database defaults to newest known source/readout year; source-check dates do not substitute for publication years, and unknown years remain undated.</p>
<p>Disease overview pages lead to separate clinical settings. Each clinical chapter includes diagnosis, staging/risk, workup, commercial tests, treatment selection, approved regimens and labeled off-label options, counseling/monitoring, surveillance, evidence, Epic phrase, sources, and changelog.</p>
<p>Keep trial-specific eligibility, monitoring schedules, and restart rules distinct from general recommendations. Preserve the existing counseling and comparator conventions.</p>
<h2>Review and revision</h2>
<ol><li>Select a passage and choose Refine this chapter. My workspace saves private notes and versioned Markdown drafts across devices.</li><li>Compare a draft with the published chapter and record your rationale. Drafts and personal practice notes remain separate from published evidence.</li>
<li>Verify sources, update the canonical chapter and paired counseling, record scope and date, and rebuild the website.</li><li>Review the revised page and its citations. Website build dates are separate from evidence-review dates.</li></ol>
<p>Scheduled retrieval and accuracy reviews write source-linked findings and dated run logs to Updates &amp; changelog. A verified correction is a source-checked proposal until incorporated through the canonical chapter workflow. Access failures and partial reviews remain visible.</p>
<p>The coverage map and chapter banners identify the scope actually checked. Legacy material is indexed for searching without being recertified. Build dates are not clinical review dates.</p>
</section>'''
    return wiki_shell("Citation & review standards", body, depth=0, active=None,
                      nav_html=build_nav(articles, None, 0), search_json=search_index_json(articles, 0))


CSS = """\
:root {
  --bg: #f3f4f6;
  --paper: #ffffff;
  --ink: #1a1d23;
  --muted: #5c6570;
  --line: #d8dce3;
  --accent: #1d4ed8;
  --warn: #b45309;
  --stub: #4b5563;
  --sidebar-w: 15.5rem;
  --font: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  --sans: var(--font);
}
* { box-sizing: border-box; }
html { font-size: 15.5px; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font);
  line-height: 1.4;
}
.wiki { display: flex; min-height: 100vh; }
.sidebar {
  width: var(--sidebar-w);
  flex-shrink: 0;
  padding: 1rem 0.85rem 1.75rem;
  border-right: 1px solid var(--line);
  background: #eef0f3;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
}
.brand { font-family: var(--sans); font-weight: 650; font-size: 0.92rem; margin-bottom: 0.85rem; }
.brand a { color: var(--ink); text-decoration: none; }
.search-label { font-family: var(--sans); font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }
#wiki-search {
  width: 100%;
  margin: 0.2rem 0 0.65rem;
  padding: 0.35rem 0.45rem;
  border: 1px solid var(--line);
  border-radius: 3px;
  font: inherit;
  background: var(--paper);
}
.search-results {
  font-family: var(--sans);
  font-size: 0.82rem;
  margin-bottom: 0.65rem;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 3px;
  max-height: 12rem;
  overflow: auto;
}
.search-results a {
  display: block;
  padding: 0.3rem 0.45rem;
  color: var(--accent);
  text-decoration: none;
  border-bottom: 1px solid var(--line);
}
.search-results a:last-child { border-bottom: 0; }
.nav-group { margin-bottom: 0.65rem; }
.nav-domain {
  font-family: var(--sans);
  font-size: 0.76rem;
  font-weight: 650;
  letter-spacing: 0.02em;
  margin: 0.85rem 0 0.3rem;
  color: var(--ink);
}
.nav-domain:first-child { margin-top: 0; }
.nav-disease {
  font-family: var(--sans);
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted);
  margin-bottom: 0.2rem;
}
.disease-h { font-size: 0.95rem; margin: 0.85rem 0 0.2rem; color: var(--muted); font-family: var(--sans); font-weight: 600; }
.nav ul { list-style: none; margin: 0; padding: 0; }
.nav li { margin: 0.12rem 0; font-size: 0.88rem; }
.nav a { color: var(--ink); text-decoration: none; }
.nav a:hover { color: var(--accent); }
.nav li.active > a { font-weight: 650; color: var(--accent); }
.nav li.planned { color: var(--muted); font-size: 0.82rem; }
.sidebar-foot { font-family: var(--sans); font-size: 0.78rem; color: var(--muted); margin-top: 1.25rem; }
.sidebar-foot a { color: var(--muted); }
.main {
  flex: 1;
  max-width: 58rem;
  padding: 1.25rem 1.75rem 2.5rem;
  background: var(--paper);
  min-height: 100vh;
  border-right: 1px solid var(--line);
}
.page-head h1 { font-size: 1.45rem; line-height: 1.2; margin: 0.15rem 0 0.35rem; font-weight: 650; }
.lede { color: var(--muted); margin-top: 0; }
.crumb { font-family: var(--sans); font-size: 0.76rem; color: var(--muted); margin: 0; }
.crumb a { color: var(--muted); }
.meta-line, .status-line, .meta { font-family: var(--sans); font-size: 0.8rem; color: var(--muted); }
.section-toc {
  position: sticky;
  top: 0;
  z-index: 5;
  margin: 0.65rem 0 0.85rem;
  padding: 0.4rem 0.55rem;
  border: 1px solid var(--line);
  border-radius: 3px;
  background: #f8f9fb;
  font-family: var(--sans);
  font-size: 0.76rem;
  line-height: 1.3;
}
.section-toc-label {
  display: block;
  font-size: 0.65rem;
  font-weight: 650;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--muted);
  margin-bottom: 0.25rem;
}
.section-toc-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.15rem 0.55rem;
}
.section-toc-links a {
  color: var(--accent);
  text-decoration: none;
  white-space: nowrap;
}
.section-toc-links a:hover { text-decoration: underline; }
.pill {
  font-family: var(--sans);
  font-size: 0.62rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  padding: 0.08rem 0.3rem;
  border-radius: 2px;
  border: 1px solid var(--line);
  color: var(--stub);
  vertical-align: middle;
}
.pill.stale { color: var(--warn); border-color: #fcd34d; background: #fffbeb; }
.pill.stub { background: #f3f4f6; }
.pill.muted { color: var(--muted); }
.start-here, .home-section { margin: 1.4rem 0; }
.start-here { padding: 0.65rem 0.85rem; border: 1px solid var(--line); border-radius: 3px; background: #f8f9fb; }
.start-here h2, .home-section h2 { font-size: 1.05rem; margin-top: 0; }
.article-list { list-style: none; padding: 0; margin: 0; }
.article-list li {
  padding: 0.5rem 0;
  border-bottom: 1px solid var(--line);
}
.article-list .meta { display: block; margin-top: 0.1rem; }
.article-list .blurb { font-size: 0.88rem; color: var(--muted); }
.article-list li.planned { opacity: 0.65; }
.evidence h2 { font-size: 1.05rem; margin-top: 1.35rem; border-bottom: 1px solid var(--line); padding-bottom: 0.2rem; }
.evidence h3 { font-size: 0.95rem; margin-top: 1rem; }
.evidence ul, .evidence ol, .phrase-body, .start-here ul { padding-left: 1.1rem; }
.evidence li, .phrase-body li { margin: 0.18rem 0; }
.evidence ol.sources { list-style: decimal; padding-left: 1.4rem; }
.evidence ol.sources li { scroll-margin-top: 4.5rem; }
.evidence sup.cite { font-size: 0.72em; line-height: 0; vertical-align: super; }
.evidence a.cite-ref { color: var(--accent); text-decoration: none; font-weight: 650; }
.evidence a.cite-ref:hover { text-decoration: underline; }
.table-wrap { overflow-x: auto; margin: 0.55rem 0 0.95rem; }
.evidence table { width: 100%; border-collapse: collapse; font-family: var(--sans); font-size: 0.74rem; line-height: 1.32; }
.evidence th, .evidence td { border: 1px solid var(--line); padding: 0.28rem 0.4rem; text-align: left; vertical-align: top; }
.evidence th { background: #e8ebf0; font-weight: 700; color: #111827; }
.table-wrap.cross_trial {
  padding: 0.25rem;
  border: 1px solid #bfdbfe;
  border-left: 4px solid var(--accent);
  border-radius: 3px;
  background: #eff6ff;
}
.table-wrap.cross_trial table { min-width: 64rem; background: var(--paper); }
.table-wrap.cross_trial th { background: #dbeafe; color: #1e3a8a; }
.table-wrap.cross_trial td:first-child {
  min-width: 8rem;
  font-weight: 650;
  color: #1e3a8a;
  background: #f8fbff;
}
.table-wrap.cross_trial tbody tr:nth-child(even) td { background: #fcfdff; }
.table-wrap.cross_trial tbody tr:hover td { background: #f0f7ff; }
.evidence-figure { margin: 0.7rem 0 1rem; padding: 0.5rem; border: 1px solid var(--line); background: #f8f9fb; }
.evidence-figure img { display: block; width: 100%; height: auto; }
.algorithm { margin: 0.8rem 0 1.2rem; padding: 0.7rem 0.6rem 0.5rem; border: 1px solid var(--line); border-radius: 8px; background: #fbfcfe; }
.algorithm figcaption { font-family: var(--sans); font-weight: 650; font-size: 0.92rem; margin: 0 0 0.4rem; }
.algo-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; padding-bottom: 0.3rem; }
.algo-tree { display: inline-block; min-width: 100%; }
.algo-tree ul { display: flex; flex-direction: column; justify-content: center; margin: 0; padding: 0 0 0 16px; position: relative; }
.algo-tree > ul { padding-left: 0; gap: 0.5rem; }
.algo-tree li { list-style: none; display: flex; flex-direction: row; align-items: center; position: relative; padding: 3px 0 3px 16px; }
.algo-tree > ul > li { padding-left: 0; }
.algo-tree ul ul > li::before { content: ""; position: absolute; left: 0; top: 50%; width: 16px; border-top: 2px solid #9aa4b2; }
.algo-tree ul ul > li::after { content: ""; position: absolute; left: 0; top: 0; bottom: 0; border-left: 2px solid #9aa4b2; }
.algo-tree ul ul > li:first-child::after { top: 50%; }
.algo-tree ul ul > li:last-child::after { bottom: 50%; }
.algo-tree ul ul > li:only-child::after { display: none; }
.algo-tree ul ul::before { content: ""; position: absolute; left: 0; top: 50%; width: 16px; border-top: 2px solid #9aa4b2; }
.algo-chain { display: flex; flex-direction: row; align-items: center; flex: 0 0 auto; }
.algo-node { font-family: var(--sans); font-size: 0.76rem; line-height: 1.28; width: max-content; max-width: 10.5rem; padding: 0.3rem 0.5rem; border: 1.5px solid #4b5563; border-radius: 6px; background: #fff; text-align: center; }
.algo-node + .algo-node { margin-left: 18px; position: relative; }
.algo-node + .algo-node::before { content: ""; position: absolute; left: -19px; top: 50%; width: 15px; border-top: 2px solid #9aa4b2; }
.algo-node + .algo-node::after { content: ""; position: absolute; left: -7px; top: calc(50% - 4px); border: 4px solid transparent; border-left: 5px solid #9aa4b2; border-right: 0; }
.algo-decision { border-color: #1e3a8a; background: #eef3ff; border-radius: 14px; font-weight: 650; max-width: 9rem; }
.algo-branch { border: 0; background: #eef0f3; border-radius: 999px; font-size: 0.72rem; color: #374151; max-width: 8rem; }
.algo-captioned { display: flex; flex-direction: column; align-items: flex-start; flex: 0 0 auto; }
.algo-when { font-family: var(--sans); font-size: 0.7rem; color: #374151; background: #eef0f3; border-radius: 999px; padding: 0.1rem 0.5rem; margin: 0 0 0.2rem; max-width: 10.5rem; }
.algo-label { display: block; }
sup.cite + sup.cite::before { content: ","; }
.algo-trial { display: block; margin-top: 0.2rem; color: #c81e1e; font-weight: 650; font-size: 0.74rem; }
.algo-trial a { color: inherit; }
.algo-key { font-family: var(--sans); font-size: 0.72rem; color: #6b7280; margin: 0.35rem 0 0; }
@media print { .algo-scroll { overflow: visible; } .algorithm { break-inside: avoid; } }
.related { font-family: var(--sans); font-size: 0.8rem; margin: 0.55rem 0 0; }
.related a { color: var(--accent); }
.phrase {
  margin-top: 1.75rem;
  padding-top: 0.85rem;
  border-top: 2px solid var(--line);
}
.phrase-head { display: flex; align-items: center; justify-content: space-between; gap: 1rem; }
.phrase-head h2 { margin: 0; font-size: 1.05rem; }
.trigger { font-family: var(--sans); }
.phrase-tools {
  margin: 0.85rem 0;
  padding: 0.75rem 0.85rem;
  border: 1px solid var(--line);
  border-radius: 3px;
  background: #f8f9fb;
  font-family: var(--sans);
}
.phrase-tools h3, .phrase-calculator h4 { margin: 0; font-size: 0.9rem; }
.phrase-tools-note, .calculator-note, .calculator-result {
  margin: 0.3rem 0 0;
  color: var(--muted);
  font-size: 0.76rem;
}
.phrase-tools-grid { display: grid; gap: 0.7rem; margin-top: 0.7rem; }
.phrase-control { display: grid; gap: 0.25rem; }
.phrase-control label, .calculator-field label { font-size: 0.78rem; font-weight: 650; }
.phrase-control select, .calculator-field select {
  width: 100%;
  padding: 0.35rem 0.45rem;
  border: 1px solid var(--line);
  border-radius: 3px;
  color: var(--ink);
  background: var(--paper);
  font: inherit;
}
.phrase-calculator {
  padding: 0.7rem;
  border: 1px solid var(--line);
  border-radius: 3px;
  background: var(--paper);
}
.calculator-fields { display: grid; gap: 0.55rem; margin-top: 0.65rem; }
.calculator-field { display: grid; gap: 0.25rem; }
.calculator-result { color: var(--ink); font-weight: 650; }
.phrase-fill-in {
  color: var(--accent);
  font-family: var(--sans);
  font-size: 0.92em;
  font-weight: 650;
}
.copy-btn {
  font-family: var(--sans);
  font-size: 0.76rem;
  padding: 0.3rem 0.6rem;
  border: 1px solid var(--line);
  background: var(--bg);
  border-radius: 3px;
  cursor: pointer;
}
.copy-btn:hover { border-color: var(--accent); color: var(--accent); }
.copy-btn.copied { border-color: #15803d; color: #15803d; }
.src { font-family: var(--sans); font-size: 0.76rem; color: var(--muted); }
.src a { color: var(--muted); }
.gen-note { font-family: var(--sans); font-size: 0.72rem; color: var(--muted); margin-top: 2rem; }
.inbox-item { margin: 1.25rem 0; padding-bottom: 0.85rem; border-bottom: 1px solid var(--line); }
.sr-only {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0,0,0,0); border: 0;
}
code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.88em; }
@media (max-width: 800px) {
  .wiki { flex-direction: column; }
  .sidebar {
    width: 100%;
    height: auto;
    position: relative;
    border-right: 0;
    border-bottom: 1px solid var(--line);
  }
  .main { border-right: 0; max-width: none; padding: 1rem; }
  .section-toc { position: static; }
}
"""

JS = r"""
(function () {
  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }

  function decodeB64(b64) {
    try {
      const bin = atob(b64);
      if (typeof TextDecoder !== "undefined") {
        const bytes = new Uint8Array(bin.length);
        for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
        return new TextDecoder("utf-8").decode(bytes);
      }
      return decodeURIComponent(escape(bin));
    } catch (e) {
      return "";
    }
  }

  function decodeB64Json(b64) {
    try { return JSON.parse(decodeB64(b64)); } catch (e) { return []; }
  }

  function setupSearch() {
    const input = document.getElementById("wiki-search");
    const results = document.getElementById("search-results");
    const indexEl = document.getElementById("wiki-index");
    if (!input || !results || !indexEl) return;
    let index = [];
    try { index = window.handbookSearchIndex || JSON.parse(indexEl.textContent || "[]"); } catch (e) { index = []; }
    const root = window.handbookSearchIndex ? (indexEl.dataset.root || "") : "";

    function run() {
      const q = (input.value || "").trim().toLowerCase();
      if (q.length < 2) {
        results.hidden = true;
        results.innerHTML = "";
        return;
      }
      const hits = index.filter(function (row) {
        return (row.blob || "").indexOf(q) !== -1 || (row.title || "").toLowerCase().indexOf(q) !== -1;
      }).slice(0, 12);
      if (!hits.length) {
        results.hidden = false;
        results.innerHTML = "<div style='padding:0.4rem 0.5rem;color:#78716c'>No matches</div>";
        return;
      }
      results.hidden = false;
      results.innerHTML = hits.map(function (h) {
        return '<a href="' + root + h.href + '">' + escapeHtml(h.title) + "</a>";
      }).join("");
    }

    input.addEventListener("input", run);
    input.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        input.value = "";
        run();
      }
    });
  }

  const KEYNOTE_564_FIELDS = [
    {
      id: "histology",
      label: "Clear-cell component",
      options: [
        ["", "Select…"],
        ["clear-cell", "Confirmed clear-cell component"],
        ["non-clear-cell", "Non-clear-cell or not confirmed"]
      ]
    },
    {
      id: "pt-stage",
      label: "Pathologic T stage",
      options: [
        ["", "Select…"],
        ["pt1", "pT1"],
        ["pt2", "pT2"],
        ["pt3", "pT3"],
        ["pt4", "pT4"],
        ["unknown", "pTx / unknown / other"]
      ]
    },
    {
      id: "grade",
      label: "Grade",
      options: [
        ["", "Select…"],
        ["grade-1-3", "Grade 1–3"],
        ["grade-4", "Grade 4"],
        ["unknown", "Unknown / not reported"]
      ]
    },
    {
      id: "sarcomatoid",
      label: "Sarcomatoid features",
      options: [
        ["", "Select…"],
        ["absent", "Absent"],
        ["present", "Present"],
        ["unknown", "Unknown / not reported"]
      ]
    },
    {
      id: "n-stage",
      label: "Pathologic N stage",
      options: [
        ["", "Select…"],
        ["n0", "N0"],
        ["n-plus", "N+"],
        ["unknown", "Unknown / not reported"]
      ]
    },
    {
      id: "m1-ned",
      label: "M1 NED status and timing",
      options: [
        ["", "Select…"],
        ["m0", "M0 (no M1 NED)"],
        ["qualifying", "Qualifying M1 NED: resected at nephrectomy or within 1 year"],
        ["nonqualifying", "M1 disease: M1 NED criteria or timing not met"],
        ["unknown", "Unknown / not documented"]
      ]
    }
  ];

  function incomplete(detail) {
    return detail ? "Incomplete — " + detail : "Complete calculator fields";
  }

  function keynote564Category(values) {
    if (!values.histology || !values["m1-ned"]) {
      return incomplete("select histology and M1 NED status");
    }
    if (values.histology !== "clear-cell") return "Not eligible";
    if (values["m1-ned"] === "qualifying") return "M1 NED";
    if (values["m1-ned"] === "nonqualifying") return "Not eligible";
    if (values["m1-ned"] === "unknown") return incomplete("document M1 NED status and timing");
    if (!values["n-stage"]) return incomplete("select pathologic N stage");
    if (values["n-stage"] === "n-plus") return "High risk";
    if (values["n-stage"] === "unknown") return incomplete("document pathologic N stage");
    if (!values["pt-stage"]) return incomplete("select pathologic T stage");
    if (values["pt-stage"] === "pt4") return "High risk";
    if (values["pt-stage"] === "pt3") return "Intermediate-high risk";
    if (values["pt-stage"] === "pt1") return "Not eligible";
    if (values["pt-stage"] === "unknown") return incomplete("document pathologic T stage");
    if (values["grade"] === "grade-4" || values.sarcomatoid === "present") {
      return "Intermediate-high risk";
    }
    if (!values.grade || !values.sarcomatoid) {
      return incomplete("select grade and sarcomatoid features");
    }
    if (values.grade === "unknown" || values.sarcomatoid === "unknown") {
      return incomplete("document grade and sarcomatoid features");
    }
    return "Not eligible";
  }

  function mountKeynote564Calculator(root, setPhraseValue) {
    const fieldsEl = root.querySelector(".calculator-fields");
    const resultEl = root.querySelector(".calculator-result");
    if (!fieldsEl || !resultEl) return;
    const values = {};
    KEYNOTE_564_FIELDS.forEach(function (field) {
      const wrapper = document.createElement("div");
      wrapper.className = "calculator-field";
      const label = document.createElement("label");
      const select = document.createElement("select");
      const selectId = "calculator-keynote-564-" + field.id;
      label.htmlFor = selectId;
      label.textContent = field.label;
      select.id = selectId;
      select.setAttribute("data-calculator-field", field.id);
      field.options.forEach(function (optionSpec) {
        const option = document.createElement("option");
        option.value = optionSpec[0];
        option.textContent = optionSpec[1];
        select.appendChild(option);
      });
      select.addEventListener("input", function () {
        values[field.id] = select.value;
        update();
      });
      wrapper.appendChild(label);
      wrapper.appendChild(select);
      fieldsEl.appendChild(wrapper);
    });

    function update() {
      const category = keynote564Category(values);
      resultEl.textContent = category;
      setPhraseValue(category);
    }
    update();
  }

  function setupPhraseTools() {
    const toolsets = document.querySelectorAll(".phrase-tools");
    toolsets.forEach(function (tools) {
      const controls = decodeB64Json(tools.getAttribute("data-phrase-controls-b64") || "");
      const template = decodeB64(tools.getAttribute("data-phrase-template-b64") || "");
      const values = {};

      function setPhraseValue(controlId, value) {
        values[controlId] = value;
        const phrase = tools.closest(".phrase");
        if (!phrase) return;
        phrase.querySelectorAll("[data-phrase-control]").forEach(function (slot) {
          if (slot.getAttribute("data-phrase-control") === controlId) {
            slot.textContent = value;
          }
        });
      }

      controls.forEach(function (control) {
        setPhraseValue(control.id, "Not selected");
        const controlEl = tools.querySelector(
          '[data-phrase-control-id="' + control.id + '"]'
        );
        if (!controlEl) return;
        if (control.kind === "select") {
          controlEl.addEventListener("input", function () {
            setPhraseValue(control.id, controlEl.value || "Not selected");
          });
          return;
        }
        if (control.kind === "calc" && control.id === "keynote-564") {
          mountKeynote564Calculator(controlEl, function (value) {
            setPhraseValue(control.id, value);
          });
        }
      });

      tools.getPhraseText = function () {
        return controls.reduce(function (text, control) {
          return text.split(control.token).join(values[control.id] || "Not selected");
        }, template);
      };
    });
  }

  function fallbackCopy(text) {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
  }

  function setupCopy() {
    document.addEventListener("click", function (e) {
      const btn = e.target.closest(".copy-btn");
      if (!btn) return;
      const phrase = btn.closest(".phrase");
      const tools = phrase && phrase.querySelector(".phrase-tools");
      const text = tools && typeof tools.getPhraseText === "function"
        ? tools.getPhraseText()
        : decodeB64(btn.getAttribute("data-copy-b64") || "");
      const done = function () {
        btn.classList.add("copied");
        btn.textContent = "Copied";
        setTimeout(function () {
          btn.classList.remove("copied");
          btn.textContent = "Copy";
        }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(function () {
          fallbackCopy(text); done();
        });
      } else {
        fallbackCopy(text); done();
      }
    });
  }

  setupSearch();
  setupPhraseTools();
  setupCopy();
})();
"""


def main() -> int:
    build_database(ROOT)
    articles = load_articles()
    inbox = list_inbox()

    if SITE.exists():
        # Clear generated output but keep structure.
        for p in SITE.rglob("*"):
            if p.is_file() and p.suffix in {
                ".html",
                ".css",
                ".js",
                ".svg",
                ".png",
                ".jpg",
                ".jpeg",
                ".webp",
            }:
                p.unlink()

    SITE.mkdir(parents=True, exist_ok=True)
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "wiki.css").write_text(CSS, encoding="utf-8")
    (ASSETS / "wiki.js").write_text(JS, encoding="utf-8")
    (ASSETS / "search-index.js").write_text("window.handbookSearchIndex = " + search_index_json(articles, 0) + ";\n", encoding="utf-8")
    source_assets = Path(__file__).parent / "assets"
    for name in ("handbook.css", "handbook.js", "database.js"):
        shutil.copyfile(source_assets / name, ASSETS / name)
    shutil.copyfile(ROOT / 'data/handbook.json', ASSETS / 'evidence-db.json')
    shutil.copyfile(ROOT / 'data/handbook.sqlite', ASSETS / 'handbook.sqlite')

    (SITE / "index.html").write_text(render_home(articles, inbox), encoding="utf-8")
    (SITE / "inbox.html").write_text(render_inbox(articles, inbox), encoding="utf-8")
    (SITE / "standards.html").write_text(render_standards(articles), encoding="utf-8")
    (SITE / "conference-highlights.html").write_text(render_conference_highlights(articles), encoding="utf-8")
    if any(d['id'].startswith('lung/') for d in load_structure(ROOT)['diseases']):
        (SITE / 'lung').mkdir(parents=True, exist_ok=True)
        (SITE / 'lung/index.html').write_text(render_lung_home(articles), encoding='utf-8')
    glossary = load_glossary()
    chapter_ids = {a.active_key for a in articles}
    for entry in glossary:
        for chapter in entry.get("skip_in", []):
            if chapter not in chapter_ids:
                raise ValueError(f"Glossary term {entry['term']} skip_in names a missing chapter: {chapter}")
    if glossary:
        (SITE / "glossary.html").write_text(render_glossary(articles, glossary), encoding="utf-8")
    trial_scopes: dict[str, str] = {}
    for disease in load_structure(ROOT)['diseases']:
        scope = trial_index_scope(disease['id'])
        trial_scopes.setdefault(scope, 'Lung cancer' if scope == 'lung' else disease['title'])
    for scope, title in trial_scopes.items():
        if build_trial_index(scope, articles):
            (SITE / scope).mkdir(parents=True, exist_ok=True)
            (SITE / trial_index_href(scope)).write_text(render_trial_index(scope, title, articles), encoding="utf-8")
    for disease in load_structure(ROOT)['diseases']:
        folder = SITE / disease['id']
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'index.html').write_text(render_overview(disease, articles), encoding='utf-8')
        for group in disease['groups']:
            (folder / ('overview-' + group['id'] + '.html')).write_text(render_overview(disease, articles, group), encoding='utf-8')
    for mode, title, description in [
        ('evidence','Evidence database','Search source-verified readouts and inspect the population, comparator, analysis and supporting passage. Legacy indexed claims remain explicitly unverified.'),
        ('coverage','Coverage & review status','A visible inventory of disease settings and the scope of source review. A chapter being present does not mean every claim has been reverified.'),
        ('workspace','My workspace','Keep personal practice notes, propose edits and save draft versions. Published evidence and personal preferences stay separately identified.'),
        ('updates','Evidence updates & change log','New evidence, accuracy findings, scheduled-run receipts and published chapter changes.')]:
        body = f'<header class="page-head"><p class="handbook-eyebrow">Clinical oncology reference</p><h1>{title}</h1><p class="lede">{description}</p></header><section id="database-app" data-mode="{mode}"><p role="status">Loading handbook…</p></section>'
        (SITE / f'{mode}.html').write_text(wiki_shell(title,body,depth=0,active=None,nav_html=build_nav(articles,None,0),search_json=search_index_json(articles,0)),encoding='utf-8')

    for art in articles:
        out_dir = SITE / art.domain / art.disease
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"{art.setting.lower()}.html").write_text(
            render_article(art, articles), encoding="utf-8"
        )
        source_figures = PATHWAYS / art.domain / art.disease / art.setting / "figures"
        if source_figures.is_dir():
            shutil.copytree(source_figures, out_dir / "figures", dirs_exist_ok=True)
        exported_sources = SITE / art.md_rel
        exported_sources.mkdir(parents=True, exist_ok=True)
        for name in ("evidence.md", "dotphrase.md", "source-audit.json", "review.json"):
            source = ROOT / art.md_rel / name
            if source.exists():
                shutil.copyfile(source, exported_sources / name)

    print(f"Built {len(articles)} articles + home + inbox → {SITE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
