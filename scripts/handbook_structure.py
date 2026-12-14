"""Navigation metadata independent of stable chapter IDs and source directories."""
import json
from pathlib import Path


def load_structure(root):
    path = Path(root) / 'data/handbook-structure.json'
    return json.loads(path.read_text()) if path.exists() else {'version': 1, 'diseases': []}


def chapter_context(root, chapter_id):
    for disease in load_structure(root)['diseases']:
        for group in disease['groups']:
            if chapter_id in group['chapters']:
                return {'disease_title': disease['title'], 'disease_href': disease['id'] + '/index.html',
                        'group_id': group['id'], 'group_title': group['title'],
                        'group_href': disease['id'] + '/overview-' + group['id'] + '.html'}
    return {}


def is_clinical(chapter_id):
    return chapter_id.startswith('lung/') or (chapter_id.startswith('gu/') and not chapter_id.startswith('gu/supportive/') and chapter_id != 'gu/prostate/commercial-tests')


def validate_structure(root, chapter_ids):
    structure = load_structure(root)
    if not structure['diseases']:
        return
    seen = set()
    for disease in structure['diseases']:
        groups = set()
        for group in disease['groups']:
            if group['id'] in groups:
                raise ValueError('Duplicate navigation group: ' + group['id'])
            groups.add(group['id'])
            for chapter in group['chapters']:
                if chapter not in chapter_ids:
                    raise ValueError('Navigation points to missing chapter: ' + chapter)
                if chapter in seen:
                    raise ValueError('Chapter has multiple primary parents: ' + chapter)
                seen.add(chapter)
    missing = {c for c in chapter_ids if c.startswith(('gu/', 'lung/'))} - seen
    if missing:
        raise ValueError('Clinical chapters missing from hierarchy: ' + ', '.join(sorted(missing)))
