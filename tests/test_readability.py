"""Fellow-readability presentation layer (EP-017): order, trial index, glossary, gate."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_wiki as wiki  # noqa: E402
from validate_reviews import content_hash, glossary_review_errors  # noqa: E402

CHAPTER = """# {title}

Last reviewed: 2026-12-01
Next review: 2027-06-01
Status: current

## Diagnosis

Confirm {disease} with ADT history noted.

## Landmark evidence

| Trial | Takeaway |
|---|---|
| {trial} (phase 3)[^1] | Practice-changing. |

## Workup

Order CT and PSA.

## Sources

1. Primary source.

## Changelog

- 2026-12-01: Created.
"""


class ReorderTest(unittest.TestCase):
    def test_canonical_order_with_unknown_heading_following_its_neighbor(self) -> None:
        body = ("## Changelog\n- c\n\n## Landmark evidence\nL\n\n## Cytoreductive nephrectomy\nX\n\n"
                "## Diagnosis\nD\n\n## Therapy sequencing\nT2\n\n## Treatment selection and sequencing\nT1\n")
        titles = [t for t, _ in wiki.split_sections(wiki.reorder_sections(body))[1]]
        self.assertEqual(titles, ["Diagnosis", "Therapy sequencing", "Treatment selection and sequencing",
                                  "Landmark evidence", "Cytoreductive nephrectomy", "Changelog"])

    def test_headings_inside_fences_do_not_split(self) -> None:
        body = "## Workup\n```algorithm\n## not a heading\n```\n## Diagnosis\nD\n"
        self.assertEqual([t for t, _ in wiki.split_sections(body)[1]], ["Workup", "Diagnosis"])

    def test_reorder_keeps_every_line_and_leaves_content_hashes_unchanged(self) -> None:
        folders = sorted(p.parent for p in (ROOT / "pathways").glob("*/*/*/evidence.md"))
        before = {f: content_hash(f) for f in folders}
        articles = wiki.load_articles()
        for art in articles:
            ordered = wiki.reorder_sections(art.evidence_body)
            keep = lambda text: Counter(line for line in text.splitlines() if line.strip())
            self.assertEqual(keep(ordered), keep(art.evidence_body), art.active_key)
            headings = [t for t, _ in wiki.split_sections(art.evidence_body)[1]]
            self.assertEqual(sorted(t for t, _ in wiki.split_sections(ordered)[1]), sorted(headings))
            page = wiki.render_article(art, articles)
            for slug in {wiki.slugify(h) for h in headings}:
                self.assertIn(f'id="{slug}"', page, art.active_key)
            known = [wiki.SECTION_SLOT[h] for h, _ in wiki.split_sections(ordered)[1] if h in wiki.SECTION_SLOT]
            self.assertEqual(known, sorted(known), art.active_key)
        self.assertEqual(before, {f: content_hash(f) for f in folders})


class GlossaryTaggingTest(unittest.TestCase):
    GLOSSARY = [{"term": "PSA", "expansion": "prostate-specific antigen"},
                {"term": "ADT", "expansion": "androgen deprivation therapy"},
                {"term": "EGFR", "expansion": "epidermal growth factor receptor"},
                {"term": "eGFR", "expansion": "estimated glomerular filtration rate"}]

    def test_tags_first_prose_use_and_skips_headings_links_tables_and_algorithms(self) -> None:
        fragment = ('<h2 id="x">PSA kinetics</h2><p><a href="#">PSA link</a></p>'
                    '<div class="table-wrap"><table><thead><tr><th>PSA</th></tr></thead>'
                    '<tbody><tr><td>ADT given</td></tr></tbody></table></div>'
                    '<figure class="algorithm"><div class="algo-node">PSA rise</div></figure>'
                    '<p>Rising PSA despite ADT; repeat PSA. eGFR low, EGFR wild type.</p>')
        out = wiki.tag_abbreviations(fragment, self.GLOSSARY)
        self.assertIn('<h2 id="x">PSA kinetics</h2>', out)
        self.assertIn('<a href="#">PSA link</a>', out)
        self.assertIn("<th>PSA</th>", out)
        self.assertIn('<div class="algo-node">PSA rise</div>', out)
        self.assertIn('<td><abbr title="androgen deprivation therapy">ADT</abbr> given</td>', out)
        self.assertIn('Rising <abbr title="prostate-specific antigen">PSA</abbr> despite ADT; repeat PSA.', out)
        self.assertEqual(out.count("<abbr"), 4)
        self.assertIn('<abbr title="estimated glomerular filtration rate">eGFR</abbr>', out)
        self.assertIn('<abbr title="epidermal growth factor receptor">EGFR</abbr>', out)

    def test_level_four_heading_renders_as_heading(self) -> None:
        self.assertEqual(wiki.md_block_to_html("#### Disease-state definition"), "<h4>Disease-state definition</h4>")

    def test_whole_word_only(self) -> None:
        out = wiki.tag_abbreviations("<p>PSADT and PSA-based</p>", self.GLOSSARY)
        self.assertNotIn("<abbr", out)

    def test_skip_in_and_trial_names_are_not_tagged(self) -> None:
        glossary = [{"term": "PR", "expansion": "partial response", "skip_in": ["lung/nsclc/alk"]}]
        self.assertEqual(wiki.chapter_glossary(glossary, "lung/nsclc/alk"), [])
        out = wiki.tag_abbreviations("<p>PR.7 and CR/PR, then PR in 3.</p>", glossary)
        self.assertEqual(out, '<p>PR.7 and CR/PR, then <abbr title="partial response">PR</abbr> in 3.</p>')

    def test_duplicate_glossary_term_fails_the_build(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "data").mkdir()
            (root / "data/glossary.json").write_text(json.dumps({"terms": [
                {"term": "PSA", "expansion": "prostate-specific antigen"},
                {"term": "PSA", "expansion": "duplicate"}]}))
            with self.assertRaisesRegex(ValueError, "Duplicate glossary term: PSA"):
                wiki.load_glossary(root)

    def test_repository_glossary_loads(self) -> None:
        terms = wiki.load_glossary(ROOT)
        self.assertGreater(len(terms), 50)


class BuiltSiteTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.saved = {n: getattr(wiki, n) for n in ("ROOT", "PATHWAYS", "INBOX", "SITE", "ASSETS")}
        wiki.ROOT, wiki.PATHWAYS = self.root, self.root / "pathways"
        wiki.INBOX, wiki.SITE = self.root / "inbox", self.root / "site"
        wiki.ASSETS = wiki.SITE / "assets"
        chapters = {"gu/bladder/mUC": ("Bladder → mUC", "urothelial cancer", "EV-302"),
                    "gu/bladder/nmibc": ("Bladder → NMIBC", "NMIBC", "KEYNOTE 057"),
                    "lung/nsclc/alk": ("ALK-rearranged NSCLC", "NSCLC", "CROWN")}
        for key, (title, disease, trial) in chapters.items():
            folder = wiki.PATHWAYS / key
            folder.mkdir(parents=True)
            (folder / "evidence.md").write_text(CHAPTER.format(title=title, disease=disease, trial=trial))
        nmibc = wiki.PATHWAYS / "gu/bladder/nmibc/evidence.md"
        nmibc.write_text(nmibc.read_text().replace("## Workup", "## Treatment selection and sequencing\n\n"
                         "```algorithm\ntitle: Test\n? BCG-unresponsive\n  - CIS -> Pembrolizumab {KEYNOTE-057}\n```\n\n## Workup"))
        (self.root / "data").mkdir()
        (self.root / "data/handbook-structure.json").write_text(json.dumps({"version": 1, "diseases": [
            {"id": "gu/bladder", "title": "Bladder cancer", "groups": [
                {"id": "early", "title": "Early disease", "chapters": ["gu/bladder/nmibc"]},
                {"id": "advanced", "title": "Advanced disease", "chapters": ["gu/bladder/mUC"]}]},
            {"id": "lung/nsclc", "title": "NSCLC", "groups": [
                {"id": "drivers", "title": "Driver pathways", "chapters": ["lung/nsclc/alk"]}]}]}))
        (self.root / "data/glossary.json").write_text(json.dumps({"terms": [
            {"term": "ADT", "expansion": "androgen deprivation therapy"},
            {"term": "CT", "expansion": "computed tomography"}]}))
        self.assertEqual(wiki.main(), 0)

    def tearDown(self) -> None:
        for name, value in self.saved.items():
            setattr(wiki, name, value)
        self.tmp.cleanup()

    def test_trial_index_is_per_disease_and_links_resolve(self) -> None:
        bladder = (wiki.SITE / "gu/bladder/trials.html").read_text()
        lung = (wiki.SITE / "lung/trials.html").read_text()
        self.assertIn("<td>EV-302</td>", bladder)
        self.assertIn("<td>KEYNOTE 057</td>", bladder)
        self.assertNotIn("KEYNOTE-057</td>", bladder)  # algorithm label merged with the table row
        self.assertNotIn("CROWN", bladder)
        self.assertIn("<td>CROWN</td>", lung)
        self.assertNotIn("EV-302", lung)
        self.assertFalse((wiki.SITE / "trials.html").exists())
        for page, text in (("gu/bladder/trials.html", bladder), ("lung/trials.html", lung)):
            links = re.findall(r'<td><a href="([^"#]+)#landmark-evidence"', text)
            self.assertTrue(links)
            for href in links:
                target = (wiki.SITE / page).parent / href
                self.assertTrue(target.resolve().is_file(), href)
                self.assertTrue(str(target.resolve()).startswith(str((wiki.SITE / page.split("/trials")[0]).resolve())))

    def test_skip_in_must_name_an_existing_chapter(self) -> None:
        (self.root / "data/glossary.json").write_text(json.dumps({"terms": [
            {"term": "AR", "expansion": "androgen receptor", "skip_in": ["lung/nsclc/missing"]}]}))
        with self.assertRaisesRegex(ValueError, "skip_in names a missing chapter: lung/nsclc/missing"):
            wiki.main()

    def test_overview_map_glossary_page_and_review_footer(self) -> None:
        overview = (wiki.SITE / "gu/bladder/index.html").read_text()
        self.assertIn('class="disease-map"', overview)
        self.assertLess(overview.index("Early disease"), overview.index("Advanced disease"))
        self.assertIn('href="../../gu/bladder/trials.html"', overview)
        chapter = (wiki.SITE / "gu/bladder/muc.html").read_text()
        head, _, rest = chapter.partition('<div class="chapter-layout">')
        self.assertNotIn("status-line", head)
        self.assertIn('class="review-status"', rest)
        self.assertIn("<h1>Metastatic urothelial carcinoma", chapter)
        self.assertIn('<p class="chapter-kicker">Bladder cancer · Advanced disease</p>', chapter)
        self.assertLess(chapter.index('id="diagnosis"'), chapter.index('id="workup"'))
        self.assertLess(chapter.index('id="workup"'), chapter.index('id="landmark-evidence"'))
        self.assertIn('<abbr title="computed tomography">CT</abbr>', chapter)
        self.assertIn("Order <abbr", chapter)
        glossary = (wiki.SITE / "glossary.html").read_text()
        self.assertIn("computed tomography", glossary)


class GlossaryGateTest(unittest.TestCase):
    def test_gate_requires_current_approved_editor_review(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "data").mkdir()
            glossary = root / "data/glossary.json"
            glossary.write_text('{"terms": []}')
            self.assertIn("Glossary: missing journal-editor review", glossary_review_errors(root))
            record = {"role": "journal-editor", "reviewer_id": "agent-1", "status": "approved",
                      "content_hash": hashlib.sha256(glossary.read_bytes()).hexdigest(),
                      "reviewed_at": "2026-12-14T12:00:00+00:00", "scope": "All terms", "checks": ["Accuracy"],
                      "findings": []}
            (root / "data/glossary-review.json").write_text(json.dumps(record))
            self.assertEqual(glossary_review_errors(root), [])
            glossary.write_text('{"terms": [{"term": "X", "expansion": "x"}]}')
            self.assertIn("Glossary: stale review", glossary_review_errors(root))


if __name__ == "__main__":
    unittest.main()
