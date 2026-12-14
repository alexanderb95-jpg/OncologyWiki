from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_wiki as wiki  # noqa: E402


class BuildWikiTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.original_paths = {
            name: getattr(wiki, name)
            for name in ("ROOT", "PATHWAYS", "INBOX", "SITE", "ASSETS")
        }
        wiki.ROOT = self.root
        wiki.PATHWAYS = self.root / "pathways"
        wiki.INBOX = self.root / "inbox"
        wiki.SITE = self.root / "site"
        wiki.ASSETS = wiki.SITE / "assets"

    def tearDown(self) -> None:
        for name, value in self.original_paths.items():
            setattr(wiki, name, value)
        self.tmp.cleanup()

    def test_gu_evidence_pages_use_current_upcoming_research_heading(self) -> None:
        evidence_pages = list((ROOT / "pathways" / "gu").glob("**/evidence.md"))
        self.assertTrue(evidence_pages)
        for page in evidence_pages:
            content = page.read_text(encoding="utf-8")
            self.assertNotIn("\n## Upcoming trial results\n", content, page)
            self.assertIn("\n## Upcoming research\n", content, page)
            self.assertTrue("\n### On-treatment monitoring\n" in content or "\n## Counseling, toxicity, and monitoring\n" in content, page)
            self.assertLess(content.index("\n## Surveillance and treatment de-escalation\n"), content.index("\n## Landmark evidence\n"), page)
            treatment = next((h for h in ("Treatment selection and sequencing", "Treatment selection", "Standard options") if "\n## " + h + "\n" in content), None)
            self.assertIsNotNone(treatment, page)
            self.assertLess(content.index("\n## " + treatment + "\n"), content.index("\n## Surveillance and treatment de-escalation\n"), page)
            if "\n## Diagnosis\n" in content:
                headings = ("Diagnosis", "Staging and risk classification", "Workup", "Commercial tests", treatment,
                            "Approved drugs and regimens", "Counseling, toxicity, and monitoring",
                            "Surveillance and treatment de-escalation", "Landmark evidence", "Guideline references", "Sources", "Changelog")
                offsets = [content.index("\n## " + h + "\n") for h in headings]
                self.assertEqual(offsets, sorted(offsets), page)
            if "\n## Therapy sequencing\n" in content:
                self.assertLess(content.index("\n## Therapy sequencing\n"), content.index("\n## Surveillance and treatment de-escalation\n"), page)
        for (domain, disease), labels in wiki.PLANNED.items():
            if domain == "gu":
                self.assertEqual(labels, [], f"GU planned leftover: {domain}/{disease}")

    def test_build_renders_tables_and_canonical_figure_assets_without_bottom_line(
        self,
    ) -> None:
        setting = wiki.PATHWAYS / "gu" / "kidney" / "adjuvant-ccrcc"
        figures = setting / "figures"
        figures.mkdir(parents=True)
        (figures / "keynote-564.svg").write_text("<svg></svg>", encoding="utf-8")
        (setting / "evidence.md").write_text(
            """# Adjuvant clear-cell RCC

Last reviewed: 2026-09-21
Next review: 2026-12-20
Owner: GU clinic
Purpose: Decision support
Status: current

## Guidelines
- Guideline summary
  - Recheck the published category

## Standard options
| Risk group | Option |
| --- | --- |
| High | Pembrolizumab |

## Landmark evidence
![KEYNOTE-564 landmark survival](figures/keynote-564.svg)
""",
            encoding="utf-8",
        )

        self.assertEqual(wiki.main(), 0)

        page = (
            wiki.SITE / "gu" / "kidney" / "adjuvant-ccrcc.html"
        ).read_text(encoding="utf-8")
        self.assertIn("<table>", page)
        self.assertIn("<li>Guideline summary", page)
        self.assertIn(
            "<li>Guideline summary<ul><li>Recheck the published category</li></ul></li>",
            page,
        )
        self.assertIn('<img src="figures/keynote-564.svg"', page)
        self.assertNotIn("Bottom line", page)
        self.assertTrue(
            (wiki.SITE / "gu" / "kidney" / "figures" / "keynote-564.svg").exists()
        )

    def test_build_creates_nojekyll_file(self) -> None:
        self.assertEqual(wiki.main(), 0)

        self.assertTrue((wiki.SITE / ".nojekyll").is_file())

    def test_build_places_epic_phrase_before_bottom_references(self) -> None:
        setting = wiki.PATHWAYS / "gu" / "kidney" / "adjuvant-ccrcc"
        setting.mkdir(parents=True)
        (setting / "evidence.md").write_text(
            """# Adjuvant clear-cell RCC

Last reviewed: 2026-09-21
Next review: 2026-12-20
Owner: GU clinic
Purpose: Decision support
Status: current

## Upcoming research

- Named trial

## Guideline references

- Guideline link

## Sources

- Primary source link

## Changelog

- 2026-09-21: Updated.
""",
            encoding="utf-8",
        )
        (setting / "dotphrase.md").write_text(
            """#adjuvantccrcc

- Counseling: Discussed options.
""",
            encoding="utf-8",
        )

        self.assertEqual(wiki.main(), 0)

        page = (
            wiki.SITE / "gu" / "kidney" / "adjuvant-ccrcc.html"
        ).read_text(encoding="utf-8")
        self.assertLess(page.index('id="dotphrase"'), page.index('id="guideline-references"'))
        self.assertLess(page.index('id="guideline-references"'), page.index("Primary source link"))

    def test_build_marks_cross_trial_tables_for_scannable_comparisons(self) -> None:
        setting = wiki.PATHWAYS / "gu" / "kidney" / "adjuvant-ccrcc"
        setting.mkdir(parents=True)
        (setting / "evidence.md").write_text(
            """# Adjuvant clear-cell RCC

Last reviewed: 2026-09-21
Next review: 2026-12-20
Owner: GU clinic
Purpose: Decision support
Status: current

## Landmark evidence

<!-- .cross_trial -->
| Trial | Population | Outcome |
| --- | --- | --- |
| KEYNOTE-564 | High-risk clear-cell RCC | DFS benefit |
""",
            encoding="utf-8",
        )

        self.assertEqual(wiki.main(), 0)

        page = (
            wiki.SITE / "gu" / "kidney" / "adjuvant-ccrcc.html"
        ).read_text(encoding="utf-8")
        self.assertIn('<div class="table-wrap cross_trial">', page)
        self.assertNotIn("<p>&lt;!-- .cross_trial --&gt;</p>", page)
        self.assertIn(".cross_trial", (wiki.SITE / "assets" / "wiki.css").read_text())

    def test_build_renders_annotated_phrase_select_and_calculator_controls(self) -> None:
        setting = wiki.PATHWAYS / "gu" / "kidney" / "adjuvant-ccrcc"
        setting.mkdir(parents=True)
        (setting / "evidence.md").write_text(
            """# Adjuvant clear-cell RCC

Last reviewed: 2026-09-21
Next review: 2026-12-20
Owner: GU clinic
Purpose: Decision support
Status: current

## Guideline references

- Guideline link
""",
            encoding="utf-8",
        )
        (setting / "dotphrase.md").write_text(
            """#adjuvantccrcc

- Counseling: Histology {{select:histology|Clear-cell component|Clear-cell component confirmed|Non-clear-cell or not confirmed}}. KEYNOTE-564 category: {{calc:keynote-564|KEYNOTE-564 eligibility}}.
""",
            encoding="utf-8",
        )

        self.assertEqual(wiki.main(), 0)

        page = (
            wiki.SITE / "gu" / "kidney" / "adjuvant-ccrcc.html"
        ).read_text(encoding="utf-8")
        self.assertIn('class="phrase-tools"', page)
        self.assertIn('data-phrase-controls-b64=', page)
        self.assertIn('data-phrase-control-id="histology"', page)
        self.assertIn('data-calculator-id="keynote-564"', page)
        self.assertIn('data-phrase-control="histology"', page)
        self.assertIn('data-phrase-control="keynote-564"', page)
        phrase_body = page.split('<ul class="phrase-body">', maxsplit=1)[1].split(
            "</ul>", maxsplit=1
        )[0]
        self.assertNotIn("{{select:histology", phrase_body)
        self.assertNotIn("{{calc:keynote-564", phrase_body)

    def test_build_omits_whitespace_only_phrase_tools_line(self) -> None:
        setting = wiki.PATHWAYS / "gu" / "kidney" / "adjuvant-ccrcc"
        setting.mkdir(parents=True)
        (setting / "evidence.md").write_text(
            """# Adjuvant clear-cell RCC

Last reviewed: 2026-09-21
Next review: 2026-12-20
Owner: GU clinic
Purpose: Decision support
Status: current

## Guideline references

- Guideline link
""",
            encoding="utf-8",
        )
        (setting / "dotphrase.md").write_text(
            """#adjuvantccrcc

- Counseling: Discussed surveillance.
""",
            encoding="utf-8",
        )

        self.assertEqual(wiki.main(), 0)

        page = (
            wiki.SITE / "gu" / "kidney" / "adjuvant-ccrcc.html"
        ).read_text(encoding="utf-8")
        self.assertNotIn("\n  \n  <ul class=\"phrase-body\">", page)

    def test_planned_labels_do_not_call_pages_briefs(self) -> None:
        labels = [label for settings in wiki.PLANNED.values() for label in settings]
        self.assertFalse(any("brief" in label.lower() for label in labels))

    def test_md_inline_renders_footnote_cite_as_superscript_link(self) -> None:
        html = wiki.md_inline("Imaging every 3–6 months[^1] then annually[^2].")
        self.assertIn(
            '<sup class="cite"><a class="cite-ref" href="#ref-1">1</a></sup>',
            html,
        )
        self.assertIn(
            '<sup class="cite"><a class="cite-ref" href="#ref-2">2</a></sup>',
            html,
        )
        self.assertNotIn("[^1]", html)

    def test_sources_ordered_list_gets_ref_anchors(self) -> None:
        html = wiki.md_block_to_html(
            """## Sources

1. First primary paper
2. Second guideline
"""
        )
        self.assertIn('<ol class="sources">', html)
        self.assertIn('<li id="ref-1" value="1">First primary paper</li>', html)
        self.assertIn('<li id="ref-2" value="2">Second guideline</li>', html)

    def test_build_renders_citation_superscripts_to_sources(self) -> None:
        setting = wiki.PATHWAYS / "gu" / "kidney" / "adjuvant-ccrcc"
        setting.mkdir(parents=True)
        (setting / "evidence.md").write_text(
            """# Adjuvant clear-cell RCC

Last reviewed: 2026-09-22
Next review: 2026-12-21
Owner: GU clinic
Purpose: Decision support
Status: current

## Surveillance and treatment de-escalation

- Imaging every 3–6 months[^1].

## Sources

1. [EAU RCC guideline](https://uroweb.org/guidelines/renal-cell-carcinoma)
""",
            encoding="utf-8",
        )

        self.assertEqual(wiki.main(), 0)
        page = (
            wiki.SITE / "gu" / "kidney" / "adjuvant-ccrcc.html"
        ).read_text(encoding="utf-8")
        self.assertIn('href="#ref-1"', page)
        self.assertIn('id="ref-1"', page)
        self.assertIn('<sup class="cite">', page)

    ALGORITHM_CHAPTER = (
        "## Treatment selection and sequencing\n\n"
        "```algorithm\n"
        "title: Unresectable stage III\n"
        "Concurrent chemoradiation\n"
        "  ? EGFR or ALK driver?\n"
        "    - No driver\n"
        "      Durvalumab 12 months {PACIFIC}[^1]\n"
        "    - EGFR ex19del/L858R\n"
        "      Osimertinib -> Until progression {LAURA}[^2]\n"
        "```\n\n"
        "## Landmark evidence\n\nPACIFIC and LAURA tables.\n\n"
        "## Sources\n\n1. PACIFIC source.\n2. LAURA source.\n"
    )

    def test_algorithm_renders_tree_with_trial_labels_and_citations(self) -> None:
        page = wiki.md_block_to_html(self.ALGORITHM_CHAPTER)
        self.assertIn('<figure class="algorithm"', page)
        self.assertIn('class="algo-node algo-decision"', page)
        self.assertIn('<span class="algo-when">No driver</span>', page)
        self.assertIn('<a href="#landmark-evidence">PACIFIC</a>', page)
        self.assertIn('href="#ref-2"', page)
        self.assertEqual(page.count('class="algo-node algo-action"'), 4)
        self.assertNotIn("```", page)

    def test_algorithm_rejects_trial_missing_from_landmark_evidence(self) -> None:
        text = self.ALGORITHM_CHAPTER.replace("{LAURA}", "{ADAURA}")
        with self.assertRaisesRegex(ValueError, "ADAURA"):
            wiki.md_block_to_html(text)
        # A trial name inside a longer one (LAURA in FLAURA) is not a match.
        text = self.ALGORITHM_CHAPTER.replace("PACIFIC and LAURA tables", "PACIFIC and FLAURA tables").replace("2. LAURA source", "2. FLAURA source")
        with self.assertRaisesRegex(ValueError, "LAURA"):
            wiki.md_block_to_html(text)
        # Case, spacing and hyphens are ignored.
        wiki.md_block_to_html(self.ALGORITHM_CHAPTER.replace("{PACIFIC}", "{pacific}").replace("PACIFIC and", "PACI-FIC and"))

    def test_algorithm_rejects_unknown_citation_and_bad_indent(self) -> None:
        with self.assertRaisesRegex(ValueError, r"\[\^7\]"):
            wiki.md_block_to_html(self.ALGORITHM_CHAPTER.replace("[^2]", "[^7]"))
        with self.assertRaisesRegex(ValueError, "indent"):
            wiki.md_block_to_html(self.ALGORITHM_CHAPTER.replace("  ? EGFR", "   ? EGFR"))
        with self.assertRaisesRegex(ValueError, "Unclosed"):
            wiki.md_block_to_html("```algorithm\ntitle: x\nA\n")
