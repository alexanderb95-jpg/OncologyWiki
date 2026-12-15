"""Fail closed for publishing clinical chapters without independent, current reviews.

Records are auditable attestations from separate agent executions, not proof of
clinical correctness. The coordinator must never manufacture reviewer records.
"""
import argparse
import hashlib
import json
from pathlib import Path
from datetime import datetime
from handbook_structure import is_clinical

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SECTIONS = ('Diagnosis', 'Staging and risk classification', 'Workup', 'Commercial tests',
                     'Approved drugs and regimens', 'Counseling, toxicity, and monitoring',
                     'Surveillance and treatment de-escalation', 'Landmark evidence',
                     'Upcoming research', 'Guideline references', 'Sources', 'Changelog')
ROLES = ('disease-specialist', 'journal-editor')


def content_hash(folder, names=('evidence.md', 'dotphrase.md', 'source-audit.json')):
    h = hashlib.sha256()
    for name in names:
        p = Path(folder) / name
        h.update(name.encode() + b'\0' + (p.read_bytes() if p.exists() else b'') + b'\0')
    return h.hexdigest()


def review_status(folder, names=None, review_name='review.json'):
    folder = Path(folder)
    path = folder / review_name
    current = content_hash(folder, names) if names is not None else content_hash(folder)
    if not path.exists():
        return {'status': 'review-required', 'content_hash': current, 'reviews': [], 'errors': ['Missing independent reviews']}
    try:
        record = json.loads(path.read_text())
    except (ValueError, OSError):
        return {'status': 'review-required', 'content_hash': current, 'reviews': [], 'errors': ['Invalid review record']}
    errors = []
    authors = set(record.get('author_ids', []))
    if not authors:
        errors.append('Missing author identities')
    records = record.get('reviews', [])
    reviewers = set()
    for role in ROLES:
        items = [r for r in records if r.get('role') == role]
        if len(items) != 1:
            errors.append('Exactly one final review required: ' + role)
            continue
        r = items[0]
        reviewer = r.get('reviewer_id')
        if not reviewer or reviewer in authors or reviewer in reviewers:
            errors.append('Review must be independent: ' + role)
        reviewers.add(reviewer)
        if r.get('content_hash') != current:
            errors.append('Stale review: ' + role)
        if r.get('status') != 'approved':
            errors.append('Review not approved: ' + role)
        if not r.get('scope') or not r.get('checks'):
            errors.append('Missing review scope/checks: ' + role)
        try:
            stamp = datetime.fromisoformat(r.get('reviewed_at', '').replace('Z', '+00:00'))
            if not stamp.tzinfo:
                raise ValueError('timezone required')
            if stamp > datetime.now(stamp.tzinfo):
                errors.append('Review timestamp is in the future: ' + role)
        except ValueError:
            errors.append('Invalid review timestamp: ' + role)
        for finding in r.get('findings', []):
            if finding.get('severity') in ('critical', 'major') and finding.get('status') not in ('resolved', 'dismissed-with-evidence'):
                errors.append('Unresolved consequential finding: ' + str(finding.get('id', role)))
            if finding.get('status') == 'dismissed-with-evidence' and not finding.get('resolution'):
                errors.append('Dismissed finding lacks rationale: ' + role)
    return {'status': 'approved' if not errors else 'review-required', 'content_hash': current,
            'reviews': records, 'author_ids': sorted(authors), 'errors': errors}


def glossary_review_errors(root=ROOT):
    """The abbreviation glossary needs one independent journal-editor approval of its exact bytes."""
    glossary = Path(root) / 'data/glossary.json'
    if not glossary.exists():
        return []
    current = hashlib.sha256(glossary.read_bytes()).hexdigest()
    path = glossary.with_name('glossary-review.json')
    if not path.exists():
        return ['Glossary: missing journal-editor review']
    try:
        r = json.loads(path.read_text())
    except ValueError:
        return ['Glossary: invalid review record']
    errors = []
    if r.get('role') != 'journal-editor':
        errors.append('Glossary: review role must be journal-editor')
    if not r.get('reviewer_id'):
        errors.append('Glossary: missing reviewer identity')
    if r.get('content_hash') != current:
        errors.append('Glossary: stale review')
    if r.get('status') != 'approved':
        errors.append('Glossary: review not approved')
    if not r.get('scope') or not r.get('checks'):
        errors.append('Glossary: missing review scope/checks')
    try:
        stamp = datetime.fromisoformat(r.get('reviewed_at', '').replace('Z', '+00:00'))
        if not stamp.tzinfo:
            raise ValueError('timezone required')
        if stamp > datetime.now(stamp.tzinfo):
            errors.append('Glossary: review timestamp is in the future')
    except ValueError:
        errors.append('Glossary: invalid review timestamp')
    for finding in r.get('findings', []):
        if finding.get('severity') in ('critical', 'major') and finding.get('status') not in ('resolved', 'dismissed-with-evidence'):
            errors.append('Glossary: unresolved consequential finding ' + str(finding.get('id')))
    return errors


def validate(root=ROOT):
    errors = []
    count = 0
    for path in sorted((Path(root) / 'pathways').glob('*/*/*/evidence.md')):
        chapter = str(path.parent.relative_to(Path(root) / 'pathways'))
        if not is_clinical(chapter):
            continue
        count += 1
        text = path.read_text()
        for section in REQUIRED_SECTIONS:
            if '\n## ' + section + '\n' not in text:
                errors.append(chapter + ': missing section ' + section)
        if not any("\n## " + h + "\n" in text for h in ("Treatment selection and sequencing", "Treatment selection")):
            errors.append(chapter + ": missing treatment selection")
        if not path.with_name("dotphrase.md").exists() or not path.with_name("dotphrase.md").read_text().strip():
            errors.append(chapter + ": missing paired clinic phrase")
        if not path.with_name("source-audit.json").exists():
            errors.append(chapter + ": missing claim-to-source ledger")
        status = review_status(path.parent)
        errors.extend(chapter + ': ' + error for error in status['errors'])
    conference = Path(root) / 'data/conference-highlights.json'
    if conference.exists():
        names = ('conference-highlights.json', 'conference-highlights-audit.json')
        if not conference.with_name(names[1]).exists():
            errors.append('Conference highlights: missing claim-to-source ledger')
        status = review_status(conference.parent, names, 'conference-highlights-review.json')
        errors.extend('Conference highlights: ' + error for error in status['errors'])
    errors.extend(glossary_review_errors(root))
    if errors:
        raise ValueError('Clinical publication held:\n' + '\n'.join(errors))
    return count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(f'Independent specialist/editor review gate passed for {validate(args.root)} clinical chapters.')
    except ValueError as error:
        raise SystemExit(str(error))
