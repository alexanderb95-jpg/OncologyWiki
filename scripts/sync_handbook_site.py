#!/usr/bin/env python3
"""Mirror canonical handbook sources to an already registered Sites checkout."""
from pathlib import Path
import argparse
import json
import shutil
from reconcile_cloud_handbook import changes, files, BASELINE, SCOPES
ROOT = Path(__file__).resolve().parent.parent

def sync(destination: Path) -> None:
    destination = destination.resolve()
    if destination == ROOT or ROOT in destination.parents:
        raise SystemExit('Choose a separate Sites checkout outside the canonical repository.')
    manifest = destination / '.openai/hosting.json'
    if not manifest.exists() or not json.loads(manifest.read_text()).get('project_id'):
        raise SystemExit('Register the Site first; the existing hosting identity must be preserved.')
    cloud_changes,_ = changes(destination)
    if cloud_changes:
        raise SystemExit('Cloud source changes exist. Run scripts/reconcile_cloud_handbook.py against the freshly opened Site checkout, review conflicts, then rebuild before syncing. Refusing to overwrite: '+', '.join(cloud_changes))
    ignore = shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store')
    for name in ['pathways', 'inbox', 'scripts', 'tests', 'docs', 'data']:
        source, target = ROOT / name, destination / name
        if source.exists():
            if target.exists() and name != 'scripts':
                shutil.rmtree(target)
            shutil.copytree(source, target, ignore=ignore, dirs_exist_ok=True)
    rules = destination / '.cursor/rules'
    if rules.exists():
        shutil.rmtree(rules)
    shutil.copytree(ROOT / '.cursor/rules', rules)
    for skill_name in ('medical-evidence-search', 'handbook-feedback'):
        skill = ROOT / '.cursor/skills' / skill_name
        if skill.exists():
            shutil.copytree(skill, destination/'.cursor/skills'/skill_name, dirs_exist_ok=True)
    for name in ['AGENTS.md', 'README.md']:
        shutil.copyfile(ROOT / name, destination / name)
    (destination / '.gitignore').write_text('__pycache__/\n*.pyc\n.DS_Store\nnode_modules/\n*.tsbuildinfo\n.sites-runtime/\n.wrangler/\n.vinext/\n.next/\n.env*\ndist/\n', encoding='utf-8')
    full_stack = bool(json.loads(manifest.read_text()).get('d1'))
    if full_stack:
        for name in ['app','lib','db']:
            source = ROOT/'web'/name
            if source.exists():
                shutil.copytree(source, destination/name, dirs_exist_ok=True)
            elif not (destination/name).is_dir():
                raise SystemExit('Missing full-stack application directory: '+name+'; restore the registered Site source before syncing.')
            # Existing Site owns its server when no canonical web mirror is present.
        package_path = destination / 'package.json'
        package = json.loads(package_path.read_text())
        prebuild = package.setdefault('scripts', {}).get('prebuild', '')
        gate = 'python3 scripts/validate_reviews.py'
        if gate not in prebuild:
            package['scripts']['prebuild'] = gate + (' && ' + prebuild if prebuild else '')
        package_path.write_text(json.dumps(package, indent=2) + '\n')
    target = destination / ('public' if full_stack else 'dist')
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(ROOT / 'site', target)
    (destination/BASELINE).write_text(json.dumps({'version':2,'scopes':SCOPES,'files':files(destination)},indent=2)+'\n')
    print('Synced canonical handbook to', destination)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    sync(parser.parse_args().destination)
