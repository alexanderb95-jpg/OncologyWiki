import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from validate_reviews import content_hash, review_status, validate, REQUIRED_SECTIONS


class ReviewGateTest(unittest.TestCase):
    def fixture(self, root):
        folder = root / 'pathways/gu/prostate/test'
        folder.mkdir(parents=True)
        (folder/'evidence.md').write_text('# Test\n' + '\n'.join('\n## '+s+'\nClinical text.[^1]\n' for s in REQUIRED_SECTIONS) + '\n## Treatment selection and sequencing\nClinical text.[^1]\n')
        (folder/'dotphrase.md').write_text('# TEST\n- Counseling.[^1]\n')
        (folder/'source-audit.json').write_text('{}')
        h = content_hash(folder)
        record = {'author_ids': ['author'], 'reviews': [
            {'role': role, 'reviewer_id': reviewer, 'status': 'approved', 'content_hash': h,
             'scope': 'Changed clinical sections', 'checks': ['Sources', 'Applicability'],
             'reviewed_at': '2026-10-21T18:00:00-04:00', 'findings': []}
            for role,reviewer in [('disease-specialist','specialist'),('journal-editor','editor')]]}
        return folder,record

    def save(self, folder, record):
        (folder/'review.json').write_text(json.dumps(record))

    def test_missing_review_blocks_publish(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);folder,_=self.fixture(root)
            self.assertEqual(review_status(folder)['status'],'review-required')
            with self.assertRaisesRegex(ValueError,'Missing independent'):validate(root)

    def test_lung_clinical_and_testing_chapters_fail_closed(self):
        for chapter in ('nsclc/egfr', 'sclc/limited-stage', 'reference/diagnosis-staging-testing'):
            with self.subTest(chapter=chapter), tempfile.TemporaryDirectory() as d:
                root = Path(d)
                folder, _ = self.fixture(root)
                target = root / 'pathways/lung' / chapter
                target.parent.mkdir(parents=True, exist_ok=True)
                folder.rename(target)
                with self.assertRaisesRegex(ValueError, 'Missing independent'):
                    validate(root)

    def test_two_independent_reviews_pass_and_ui_changes_do_not_stale(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);folder,record=self.fixture(root);self.save(folder,record)
            (root/'style.css').write_text('body { color: black; }')
            self.assertEqual(validate(root),1)

    def test_future_review_timestamp_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);folder,record=self.fixture(root)
            record['reviews'][0]['reviewed_at']='2999-01-01T00:00:00-05:00';self.save(folder,record)
            self.assertEqual(review_status(folder)['status'],'review-required')
            self.assertIn('Review timestamp is in the future: disease-specialist', review_status(folder)['errors'])

    def test_author_or_same_reviewer_cannot_self_approve(self):
        for identity in ('author','specialist'):
            with tempfile.TemporaryDirectory() as d:
                root=Path(d);folder,record=self.fixture(root)
                record['reviews'][1]['reviewer_id']=identity;self.save(folder,record)
                with self.assertRaisesRegex(ValueError,'independent'):validate(root)

    def test_each_evidence_surface_invalidates_approval(self):
        for filename in ('evidence.md','dotphrase.md','source-audit.json'):
            with tempfile.TemporaryDirectory() as d:
                root=Path(d);folder,record=self.fixture(root);self.save(folder,record)
                with (folder/filename).open('a') as f:f.write('\n')
                with self.assertRaisesRegex(ValueError,'Stale'):validate(root)

    def test_failed_review_and_unresolved_major_findings_block(self):
        for mutation in ('status','finding'):
            with tempfile.TemporaryDirectory() as d:
                root=Path(d);folder,record=self.fixture(root)
                if mutation=='status':record['reviews'][0]['status']='changes-requested'
                else:record['reviews'][0]['findings']=[{'id':'dose','severity':'major','status':'open'}]
                self.save(folder,record)
                with self.assertRaises(ValueError):validate(root)

    def test_minor_followup_does_not_imply_full_review_or_block(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);folder,record=self.fixture(root)
            record['reviews'][0]['findings']=[{'id':'style','severity':'minor','status':'open'}]
            self.save(folder,record);self.assertEqual(validate(root),1)

    def test_missing_required_section_blocks_even_with_matching_reviews(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);folder,record=self.fixture(root)
            (folder/'evidence.md').write_text('# Test\n## Diagnosis\nOnly diagnosis.')
            for r in record['reviews']:r['content_hash']=content_hash(folder)
            self.save(folder,record)
            with self.assertRaisesRegex(ValueError,'missing section Workup'):validate(root)


class ConferenceReviewGateTest(unittest.TestCase):
    def test_conference_requires_ledger_and_independent_current_reviews(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            data = root / 'data'
            data.mkdir()
            (data/'conference-highlights.json').write_text('{"issues": []}')
            with self.assertRaisesRegex(ValueError, 'Conference highlights'):
                validate(root)
            (data/'conference-highlights-audit.json').write_text('{}')
            names = ('conference-highlights.json', 'conference-highlights-audit.json')
            record = {'author_ids': ['author'], 'reviews': [
                {'role': role, 'reviewer_id': reviewer, 'status': 'approved',
                 'content_hash': content_hash(data, names), 'scope': 'Conference issue',
                 'checks': ['Primary sources'], 'reviewed_at': '2026-10-27T16:00:00-04:00'}
                for role, reviewer in [('disease-specialist','specialist'),('journal-editor','editor')]]}
            (data/'conference-highlights-review.json').write_text(json.dumps(record))
            self.assertEqual(validate(root), 0)
            (data/'conference-highlights.json').write_text('{"issues": [{"id":"changed"}]}')
            with self.assertRaisesRegex(ValueError, 'Stale review'):
                validate(root)


if __name__=='__main__':unittest.main()
