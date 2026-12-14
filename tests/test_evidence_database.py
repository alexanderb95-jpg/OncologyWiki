import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location('evidence_database',Path(__file__).resolve().parents[1]/'scripts/build_evidence_database.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class EvidenceDatabaseTest(unittest.TestCase):
    def fixture(self,root):
        folder=root/'pathways/gu/bladder/example';folder.mkdir(parents=True)
        (folder/'evidence.md').write_text('# Example\nLast reviewed: 2026-10-19\n\n## Standard options\n- A claim.[^1]\n\n## Sources\n1. [Primary source](https://pubmed.ncbi.nlm.nih.gov/32945632/)\n')
        return folder
    def test_indexing_does_not_certify_a_claim(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root);data=module.build(root)
            self.assertEqual(data['chapters'][0]['verification'],'legacy-audit-pending')
            self.assertEqual(data['claims'][0]['verification'],'indexed-not-reverified')
            self.assertEqual(data['sources'][0]['access'],'legacy-unverified')
            self.assertEqual(data['content_hash'],module.build(root)['content_hash'])
    def test_verified_claim_must_have_exact_location(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);f=self.fixture(root)
            audit={'sources':[{'id':'s','citation_number':1}], 'claims':[{'id':'c','text':'Claim','source_ids':['s'],'verification':'verified'}]}
            (f/'source-audit.json').write_text(json.dumps(audit))
            with self.assertRaisesRegex(ValueError,'lacks sources/location'):module.build(root)
    def test_original_and_updated_readouts_remain_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);f=self.fixture(root)
            audit={'sources':[{'id':'s','citation_number':1}], 'readouts':[{'id':'original','source_ids':['s'],'result':'21.4 vs 14.3'}, {'id':'update','source_ids':['s'],'result':'23.8 vs 15.0'}]}
            (f/'source-audit.json').write_text(json.dumps(audit));data=module.build(root)
            self.assertEqual(len(data['readouts']),2)
            self.assertNotEqual(data['readouts'][0]['id'],data['readouts'][1]['id'])
            self.assertEqual(data['readouts'][0]['source_ids'],['gu/bladder/example:ref-1'])

    def test_nccn_coverage_does_not_imply_completeness(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'data').mkdir()
            self.assertEqual(module.nccn_reference_check(root,'x')['status'],'not-checked')
            path=root/'data/nccn-reference-coverage.json'
            path.write_text(json.dumps({'chapters':[{'chapter_id':'x','status':'complete'}]}))
            with self.assertRaisesRegex(ValueError,'unqualified completeness'):
                module.nccn_reference_check(root,'x')
            record={'chapter_id':'x','status':'partially-reconciled','guideline_version':'1.2027','sections':[{'status':'complete','location':'MS-64','references':[{'source_url':'https://pubmed.ncbi.nlm.nih.gov/30099821/','primary_verified':False,'handbook_location':'#trials'}]}]}
            path.write_text(json.dumps({'chapters':[record]}))
            with self.assertRaisesRegex(ValueError,'unresolved reference'):
                module.nccn_reference_check(root,'x')
            record['sections'][0]['references'][0]['primary_verified']=True
            path.write_text(json.dumps({'chapters':[record]}))
            self.assertEqual(module.nccn_reference_check(root,'x')['status'],'partially-reconciled')

if __name__=='__main__':unittest.main()
