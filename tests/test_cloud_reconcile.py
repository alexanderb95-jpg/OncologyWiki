import unittest,tempfile,json,importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('reconcile',Path(__file__).parents[1]/'scripts/reconcile_cloud_handbook.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class CloudReconcileTest(unittest.TestCase):
 def test_import_and_conflict_do_not_lose_local_edits(self):
  with tempfile.TemporaryDirectory() as tmp:
   local=Path(tmp)/'local';remote=Path(tmp)/'remote'
   for root in [local,remote]:
    (root/'pathways').mkdir(parents=True);(root/'pathways/a.md').write_text('base');(root/'pathways/b.md').write_text('base')
   (remote/'.openai').mkdir();(remote/m.BASELINE).write_text(json.dumps({'files':m.files(remote)}))
   (remote/'pathways/a.md').write_text('cloud');(remote/'pathways/b.md').write_text('cloud');(local/'pathways/b.md').write_text('local')
   with self.assertRaises(SystemExit):m.reconcile(remote,local)
   self.assertEqual((local/'pathways/a.md').read_text(),'base')
   self.assertEqual((local/'pathways/b.md').read_text(),'local')
   (local/'pathways/b.md').write_text('base');m.reconcile(remote,local)
   self.assertEqual((local/'pathways/a.md').read_text(),'cloud');self.assertFalse(m.changes(remote)[0])

 def test_feedback_roundtrip_and_conflict(self):
  with tempfile.TemporaryDirectory() as tmp:
   local=Path(tmp)/'local';remote=Path(tmp)/'remote'
   names=['docs/EDITORIAL_PREFERENCES.md','.cursor/skills/handbook-feedback/SKILL.md','AGENTS.md']
   for root in [local,remote]:
    for name in names:
     p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('base')
   (remote/'.openai').mkdir();(remote/m.BASELINE).write_text(json.dumps({'version':2,'scopes':m.SCOPES,'files':m.files(remote)}))
   for name in names:(remote/name).write_text('cloud')
   (local/names[0]).write_text('local')
   with self.assertRaises(SystemExit):m.reconcile(remote,local)
   self.assertEqual((local/names[1]).read_text(),'base')
   (local/names[0]).write_text('base');m.reconcile(remote,local)
   for name in names:self.assertEqual((local/name).read_text(),'cloud')
   self.assertFalse(m.changes(remote)[0])
   self.assertEqual(json.loads((remote/m.BASELINE).read_text())['version'],2)

 def test_legacy_baseline_does_not_import_untracked_skill(self):
  with tempfile.TemporaryDirectory() as tmp:
   remote=Path(tmp);(remote/'.openai').mkdir()
   (remote/m.BASELINE).write_text(json.dumps({'version':1,'files':{}}))
   skill=remote/'.cursor/skills/handbook-feedback/SKILL.md';skill.parent.mkdir(parents=True);skill.write_text('old untracked copy')
   self.assertFalse(m.changes(remote)[0])
   p=remote/'docs/EDITORIAL_PREFERENCES.md';p.parent.mkdir();p.write_text('new cloud preferences')
   self.assertIn('docs/EDITORIAL_PREFERENCES.md',m.changes(remote)[0])


class SyncExistingServerTest(unittest.TestCase):
 def test_sync_preserves_site_server_without_local_web_mirror(self):
  import sys
  from unittest.mock import patch
  scripts = Path(__file__).parents[1] / 'scripts'
  sys.path.insert(0, str(scripts))
  import sync_handbook_site as sync_module
  with tempfile.TemporaryDirectory() as tmp:
   root = Path(tmp) / 'canonical'; dest = Path(tmp) / 'site'
   for name in ['site', '.cursor/rules', 'scripts']:
    (root/name).mkdir(parents=True, exist_ok=True)
   for name in ['AGENTS.md', 'README.md']:
    (root/name).write_text('canonical')
   (root/'site/index.html').write_text('new lung pages')
   (dest/'.openai').mkdir(parents=True)
   (dest/'.openai/hosting.json').write_text(json.dumps({'project_id':'existing','d1':{'DB':'existing-db'}}))
   (dest/'package.json').write_text(json.dumps({'scripts':{}}))
   for name in ['app','lib','db']:
    (dest/name).mkdir();(dest/name/'keep.txt').write_text('existing server')
   with patch.object(sync_module, 'ROOT', root):
    sync_module.sync(dest)
   self.assertEqual((dest/'lib/keep.txt').read_text(), 'existing server')
   self.assertEqual((dest/'public/index.html').read_text(), 'new lung pages')
   self.assertEqual(json.loads((dest/'.openai/hosting.json').read_text())['project_id'], 'existing')
