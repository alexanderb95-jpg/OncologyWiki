import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from handbook_structure import validate_structure, chapter_context, is_clinical
from build_wiki import md_block_to_html


class StructureTest(unittest.TestCase):
    def fixture(self, root, chapters):
        (root/'data').mkdir()
        (root/'data/handbook-structure.json').write_text(json.dumps({'version':1,'diseases':[{'id':'gu/prostate','title':'Prostate cancer','groups':[{'id':'metastatic','title':'Metastatic disease','chapters':chapters}]}]}))

    def test_hierarchy_preserves_mixed_case_stable_id(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root,['gu/prostate/mHSPC'])
            validate_structure(root,{'gu/prostate/mHSPC'})
            self.assertEqual(chapter_context(root,'gu/prostate/mHSPC')['group_href'],'gu/prostate/overview-metastatic.html')

    def test_missing_duplicate_and_unassigned_chapters_rejected(self):
        for listed,available in [(['gu/prostate/nope'],{'gu/prostate/mHSPC'}),(['gu/prostate/mHSPC']*2,{'gu/prostate/mHSPC'}),([] ,{'gu/prostate/mHSPC'})]:
            with tempfile.TemporaryDirectory() as d:
                root=Path(d);self.fixture(root,listed)
                with self.assertRaises(ValueError):validate_structure(root,available)

    def test_lung_chapters_require_review_and_navigation(self):
        self.assertTrue(is_clinical('lung/nsclc/egfr'))
        self.assertTrue(is_clinical('lung/reference/diagnosis-staging-testing'))
        self.assertTrue(is_clinical('lung/sclc/limited-stage'))
        self.assertFalse(is_clinical('gu/supportive/biomarker-testing'))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.fixture(root, ['gu/prostate/mHSPC'])
            with self.assertRaisesRegex(ValueError, 'lung/nsclc/egfr'):
                validate_structure(root, {'gu/prostate/mHSPC', 'lung/nsclc/egfr'})

    def test_lung_hub_links_to_settings_molecular_paths_and_highlights(self):
        from unittest.mock import patch
        import build_wiki as wiki
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/'data').mkdir()
            (root/'data/handbook-structure.json').write_text(json.dumps({'version':1,'diseases':[{'id':'lung/nsclc','title':'NSCLC','groups':[{'id':'molecular','title':'Molecular pathways','chapters':['lung/nsclc/egfr']}]}]}))
            article = wiki.Article(domain='lung', disease='nsclc', setting='egfr', title='EGFR NSCLC', purpose='Variant-specific sequencing')
            with patch.object(wiki, 'ROOT', root):
                page = wiki.render_lung_home([article])
                rows = json.loads(wiki.search_index_json([article], 2))
            self.assertIn('href="../lung/nsclc/egfr.html"', page)
            self.assertIn('href="../conference-highlights.html#lung-highlights"', page)
            self.assertIn('Variant-specific sequencing', page)
            self.assertTrue(any(r['domain']=='lung' and r['href']=='../../lung/index.html' for r in rows))

    def test_planned_lung_chapters_need_no_files_and_show_as_in_preparation(self):
        from unittest.mock import patch
        import build_wiki as wiki
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root/'data').mkdir()
            (root/'data/handbook-structure.json').write_text(json.dumps({'version':1,'diseases':[{'id':'lung/nsclc','title':'NSCLC','groups':[{'id':'molecular','title':'Molecular pathways','chapters':['lung/nsclc/ros1'],'planned':['lung/nsclc/egfr']}]}]}))
            validate_structure(root, {'lung/nsclc/ros1'})
            with self.assertRaisesRegex(ValueError, 'lung/nsclc/egfr'):
                validate_structure(root, {'lung/nsclc/ros1', 'lung/nsclc/egfr'})
            article = wiki.Article(domain='lung', disease='nsclc', setting='ros1', title='ROS1 NSCLC', purpose='ROS1 sequencing')
            with patch.object(wiki, 'ROOT', root):
                page = wiki.render_lung_home([article])
            self.assertIn('href="../lung/nsclc/ros1.html"', page)
            self.assertIn('Egfr<p class="meta">Chapter in preparation.', page)

    def test_renamed_headings_preserve_bookmarked_anchors(self):
        output=md_block_to_html('## Diagnosis\nText.\n## Treatment selection\nText.\n## Counseling, toxicity, and monitoring\nText.')
        for anchor in ('who-this-applies-to','disease-state-definition','standard-options','toxicity'):
            self.assertEqual(output.count('id="'+anchor+'"'),1)

    def test_existing_definition_heading_is_not_duplicated(self):
        output=md_block_to_html('## Diagnosis\n### Disease-state definition\nText.')
        self.assertEqual(output.count('id="disease-state-definition"'),1)

    def test_source_numbering_survives_separate_markdown_lists(self):
        output=md_block_to_html('## Sources\n1. First\n\n13. Later added source\n')
        self.assertIn('id="ref-13" value="13"',output)

    def test_combined_treatment_heading_preserves_standard_options_link(self):
        output=md_block_to_html('## Treatment selection and sequencing\nOptions.')
        self.assertIn('id="standard-options"',output)


if __name__=='__main__':unittest.main()
