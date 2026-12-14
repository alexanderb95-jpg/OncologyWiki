#!/usr/bin/env python3
"""Rebuild the handbook and stage static assets for its private Site."""
from pathlib import Path
import shutil
import subprocess
import sys
import json
ROOT = Path(__file__).resolve().parent.parent
if __name__ == '__main__':
    subprocess.run([sys.executable, str(ROOT / 'scripts/validate_reviews.py')], cwd=ROOT, check=True)
    subprocess.run([sys.executable, str(ROOT / 'scripts/build_wiki.py')], cwd=ROOT, check=True)
    manifest = ROOT / '.openai/hosting.json'
    full_stack = manifest.exists() and bool(json.loads(manifest.read_text()).get('d1'))
    target = ROOT / ('public' if full_stack else 'dist')
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(ROOT / 'site', target)
    print('Handbook deployment assets staged in', target)
    if full_stack:
        print('Run the supported Sites build-site.mjs next to compile the Worker and package assets.')
