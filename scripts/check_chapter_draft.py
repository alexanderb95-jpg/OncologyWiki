"""Structural pre-review check for one chapter folder (draft or published).

Checks required sections, citation integrity between evidence.md, dotphrase.md
and source-audit.json, and prints the current content hash. Passing this check
says nothing about clinical accuracy; independent review remains required.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_reviews import REQUIRED_SECTIONS, content_hash  # noqa: E402

EXTRA_SECTIONS = ('Disease-state definition', 'Treatment selection and sequencing', 'Epic phrase')


def check(folder):
    folder = Path(folder)
    errors = []
    evidence = (folder / 'evidence.md').read_text()
    phrase = (folder / 'dotphrase.md').read_text()
    audit = json.loads((folder / 'source-audit.json').read_text())
    for section in REQUIRED_SECTIONS + EXTRA_SECTIONS:
        if '\n## ' + section + '\n' not in evidence:
            errors.append('missing section: ' + section)
    if not phrase.startswith('#'):
        errors.append('dotphrase.md line 1 must be an Epic trigger starting with #')
    sources_block = evidence.split('\n## Sources\n', 1)[-1].split('\n## ', 1)[0]
    defined = {int(n) for n in re.findall(r'^(\d+)\. ', sources_block, re.M)}
    if defined != set(range(1, len(defined) + 1)):
        errors.append('Sources list is not numbered 1..n without gaps')
    cited = {int(n) for n in re.findall(r'\[\^(\d+)\]', evidence + phrase)}
    if cited - defined:
        errors.append('citations without a Sources entry: ' + str(sorted(cited - defined)))
    if defined - cited:
        errors.append('Sources entries never cited: ' + str(sorted(defined - cited)))
    audited = {s.get('citation_number') for s in audit.get('sources', [])}
    if defined - audited:
        errors.append('Sources missing from source-audit.json: ' + str(sorted(defined - audited)))
    ids = {s.get('id') for s in audit.get('sources', [])}
    for collection in ('claims', 'readouts', 'regimens'):
        for item in audit.get(collection, []):
            missing = set(item.get('source_ids', [])) - ids
            if missing or not item.get('source_ids'):
                errors.append(f'{collection} {item.get("id")}: unknown or empty source_ids {sorted(missing)}')
    if not audit.get('claims'):
        errors.append('source-audit.json has no claims')
    return errors, content_hash(folder)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder')
    args = parser.parse_args()
    errors, digest = check(args.folder)
    print('content_hash', digest)
    if errors:
        raise SystemExit('Draft check failed:\n' + '\n'.join(errors))
    print('Draft structure check passed. Clinical accuracy still requires independent review.')
