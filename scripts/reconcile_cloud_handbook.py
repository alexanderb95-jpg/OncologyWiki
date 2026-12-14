#!/usr/bin/env python3
"""Import published cloud source changes without overwriting concurrent local edits."""
from pathlib import Path
import hashlib,json,argparse,shutil
ROOT=Path(__file__).resolve().parent.parent
BASELINE='.openai/handbook-sync.json'
LEGACY_SCOPES=('pathways','docs','scripts/assets','.cursor/rules','data/handbook-structure.json','scripts/validate_reviews.py','scripts/handbook_structure.py')
SCOPES=('AGENTS.md','.cursor/skills/handbook-feedback','.cursor/skills/medical-evidence-search','scripts/reconcile_cloud_handbook.py','scripts/sync_handbook_site.py','pathways','docs','scripts/assets','.cursor/rules','data/handbook-structure.json','scripts/validate_reviews.py','scripts/handbook_structure.py')
def files(root):
    return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for scope in SCOPES for p in ([(root/scope)] if (root/scope).is_file() else (root/scope).rglob('*')) if p.is_file() and '__pycache__' not in str(p)}
def changes(checkout):
    baseline=checkout/BASELINE
    if not baseline.exists():return {},{}
    saved=json.loads(baseline.read_text())
    base=saved['files'];current=files(checkout)
    tracked_scopes=saved.get('scopes',LEGACY_SCOPES)
    current={k:v for k,v in current.items() if k in base or any(k==scope or k.startswith(scope+'/') for scope in tracked_scopes)}
    return {k:current.get(k) for k in base.keys()|current.keys() if base.get(k)!=current.get(k)},base

def reconcile(checkout,root=ROOT):
    remote,base=changes(checkout);local=files(root);conflicts=[]
    for name,digest in remote.items():
        if digest is None or (local.get(name)!=base.get(name) and local.get(name)!=digest):conflicts.append(name)
    if conflicts:raise SystemExit('Cloud/local conflicts require review; nothing copied: '+', '.join(conflicts))
    for name,digest in remote.items():
        target=root/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(checkout/name,target)
        base[name]=digest
    if remote:
        saved=json.loads((checkout/BASELINE).read_text())
        saved['files']=base
        (checkout/BASELINE).write_text(json.dumps(saved,indent=2)+'\n')
    print('Reconciled cloud source files:',len(remote))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('checkout',type=Path);args=parser.parse_args();reconcile(args.checkout.resolve())
