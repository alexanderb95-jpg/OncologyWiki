#!/usr/bin/env python3
"""Write data/glossary-review.json from an actual journal-editor agent execution.

The glossary hash and reviewed_at are computed here at write time, never typed.
Pass the reviewer's returned JSON verdict on stdin and its real agent id.
Findings may carry a "status" (open, resolved, dismissed-with-evidence) and
"resolution" added by the coordinator after the fix is re-checked.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reviewer-id', required=True)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    verdict = json.load(sys.stdin)
    glossary = args.root / 'data/glossary.json'
    target = glossary.with_name('glossary-review.json')
    history = glossary.with_name('glossary-review-history.json')
    if target.exists():
        past = json.loads(history.read_text()) if history.exists() else []
        past.append(json.loads(target.read_text()))
        history.write_text(json.dumps(past, indent=2, ensure_ascii=False) + '\n')
    record = {
        'role': 'journal-editor',
        'reviewer_id': args.reviewer_id,
        'status': verdict['status'],
        'content_hash': hashlib.sha256(glossary.read_bytes()).hexdigest(),
        'reviewed_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'scope': verdict['scope'],
        'checks': verdict['checks'],
        'findings': verdict.get('findings', []),
    }
    target.write_text(json.dumps(record, indent=2, ensure_ascii=False) + '\n')
    print('Recorded glossary review', record['status'], record['content_hash'][:12], record['reviewed_at'])


if __name__ == '__main__':
    main()
