"""Conference rendering keeps provenance, stable links and untrusted text boundaries."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import build_wiki as wiki


class ConferenceHighlightsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'data').mkdir()
        self.issue = {'id': 'esmo-2026', 'title': 'ESMO 2026', 'meeting': 'ESMO', 'year': 2026,
                      'date': '2026-10-27', 'intro': 'Selected reports.', 'items': [{
                          'id': 'trial-brief', 'title': 'Trial <update>', 'disease': 'Prostate',
                          'status': 'Conference abstract', 'summary': '<script>alert(1)</script>',
                          'interpretation': 'Clinical relevance.', 'limitations': 'Interim analysis.',
                          'summary_refs': [1], 'chapter_links': [{'label': 'Chapter', 'href': 'gu/prostate/localized-high-risk.html#evidence'}],
                          'sources': [{'label': 'Primary abstract', 'url': 'https://example.org/abstract'}]}]}
        self.patcher = patch.object(wiki, 'ROOT', self.root)
        self.patcher.start()
        self.write()

    def tearDown(self):
        self.patcher.stop()
        self.tmp.cleanup()

    def write(self):
        (self.root / 'data/conference-highlights.json').write_text(json.dumps({'issues': [self.issue]}))

    def test_render_retains_provenance_and_escapes_text(self):
        page = wiki.render_conference_highlights([])
        self.assertIn('id="trial-brief"', page)
        self.assertIn('(ESMO 2026)', page)
        self.assertIn('Conference abstract', page)
        self.assertIn('href="#trial-brief-ref-1"', page)
        self.assertIn('id="trial-brief-ref-1"', page)
        self.assertIn('href="gu/prostate/localized-high-risk.html#evidence"', page)
        self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;', page)
        self.assertNotIn('<script>alert(1)</script>', page)

    def test_search_resolves_item_from_nested_chapter(self):
        rows = json.loads(wiki.search_index_json([], 2))
        match = next(row for row in rows if row['title'] == 'Trial <update> (ESMO 2026)')
        self.assertEqual(match['href'], '../../conference-highlights.html#trial-brief')
        self.assertIn('clinical relevance.', match['blob'])

    def test_journal_companion_does_not_inherit_meeting_label(self):
        self.issue['items'][0]['meeting_label'] = 'October 2026 journal companion'
        self.write()
        page = wiki.render_conference_highlights([])
        self.assertIn('(October 2026 journal companion)', page)
        self.assertNotIn('(ESMO 2026)', page)
        rows = json.loads(wiki.search_index_json([], 0))
        self.assertTrue(any(row['title'] == 'Trial <update> (October 2026 journal companion)' for row in rows))
        self.assertIn('aria-label="Reports in this issue"', page)

    def test_lung_domain_and_existing_gu_reports_keep_their_sections(self):
        self.issue['domain'] = 'lung'
        self.issue['items'][0]['domain'] = 'lung'
        self.write()
        page = wiki.render_conference_highlights([])
        self.assertIn('id="lung-highlights"', page)
        self.assertIn('id="gu-highlights"', page)
        rows = json.loads(wiki.search_index_json([], 0))
        report = next(row for row in rows if row['setting'] == 'conference')
        self.assertEqual(report['domain'], 'lung')
        self.assertIn('href="#lung-highlights"', page)

    def test_rejects_unsafe_links_and_broken_citations(self):
        for bad in ['javascript:alert(1)', '//evil.example', '\\evil.example', 'https://example.org/\npage']:
            with self.subTest(url=bad), self.assertRaises(ValueError):
                wiki.conference_link(bad, 'Link')
        self.issue['items'][0]['summary_refs'] = [2]
        self.write()
        with self.assertRaises(ValueError):
            wiki.render_conference_highlights([])

    def test_rejects_duplicate_anchors(self):
        self.issue['items'][0]['id'] = 'esmo-2026'
        self.write()
        with self.assertRaises(ValueError):
            wiki.load_conference_issues()

    def test_missing_data_keeps_navigation_and_clear_empty_state(self):
        (self.root / 'data/conference-highlights.json').unlink()
        page = wiki.render_conference_highlights([])
        self.assertIn('after source verification and independent review', page)
        self.assertIn('href="conference-highlights.html">Conference highlights', page)
        home = wiki.render_home([], [])
        self.assertIn('class="conference-home"', home)

    def test_tracked_conference_inventory_uses_stable_ids_and_portable_audit(self):
        repo = Path(__file__).resolve().parents[1]
        coverage = json.loads((repo / 'data/conference-coverage.json').read_text())
        tracked = []
        for group in coverage['groups'].values():
            if isinstance(group, dict):
                tracked.extend(group.get('included', []))
                tracked.extend(group.get('preserved', []))
            elif isinstance(group, list):
                tracked.extend(item for item in group if str(item.get('status', '')).startswith('included'))
        self.assertTrue(tracked)
        for item in tracked:
            self.assertTrue(item.get('trial_id'), item)
            self.assertTrue(item.get('readout_id'), item)
        self.assertTrue({'dasl-hicap', 'volga', 'pe-pe'}.issubset({item['trial_id'] for item in tracked}))

        audit = (repo / 'data/conference-highlights-audit.json').read_text()
        self.assertNotIn('/Users/', audit)
        self.assertNotIn('/tmp/', audit)


if __name__ == '__main__':
    unittest.main()
