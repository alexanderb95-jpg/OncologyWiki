#!/usr/bin/env python3
"""Build the versioned evidence export and relational SQLite database from canonical sources.

Extraction is indexing, not clinical verification. Only explicit source-audit records
receive verified status; legacy paragraphs remain pending source audit.
"""
from __future__ import annotations
import hashlib
import json
import re
import sqlite3
import sys
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0, str(Path(__file__).resolve().parent))
from handbook_structure import chapter_context, is_clinical, validate_structure
from validate_reviews import review_status

ROOT = Path(__file__).resolve().parents[1]

def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

def citation_year(citation, audited):
    """Use an explicit source/citation year, never its retrieval timestamp."""
    explicit = audited.get('source_year') or audited.get('publication_year')
    if explicit and re.fullmatch(r'(19|20)\d{2}', str(explicit)):
        return int(explicit)
    label = citation.split('](', 1)[0]
    years = re.findall(r'\b((?:19|20)\d{2})\b', label)
    return int(years[-1]) if years else None

def nccn_reference_check(root, chapter_id):
    path = root/'data/nccn-reference-coverage.json'
    records = json.loads(path.read_text()).get('chapters', []) if path.exists() else []
    record = next((r for r in records if r.get('chapter_id') == chapter_id), None)
    if record is None:
        return {'status': 'not-checked', 'scope': 'NCCN references have not been reconciled.'}
    if record.get('status') == 'complete':
        raise ValueError('Use explicit scoped NCCN coverage, not unqualified completeness')
    for section in record.get('sections', []):
        if section.get('status') != 'complete':
            continue
        refs = section.get('references', [])
        if not record.get('guideline_version') or not section.get('location') or not refs:
            raise ValueError('Completed NCCN section needs version, location and references')
        if any(not r.get('primary_verified') or not r.get('handbook_location') or not r.get('source_url') for r in refs):
            raise ValueError('Completed NCCN section has an unresolved reference')
    return record


def build(root=ROOT):
    data = {name: [] for name in ['chapters', 'sources', 'claims', 'readouts', 'regimens', 'coverage', 'changes']}
    for path in sorted((root/'pathways').glob('*/*/*/evidence.md')):
        text = path.read_text()
        setting = str(path.parent.relative_to(root/'pathways'))
        domain, disease, slug = setting.split('/')
        fields = dict((k.lower(),v.strip()) for k,v in re.findall(r'^([A-Za-z ]+): (.*)$', text, re.M))
        title = re.search(r'^# (.+)', text).group(1)
        audit_path = path.with_name('source-audit.json')
        audit = json.loads(audit_path.read_text()) if audit_path.exists() else {}
        audited_sources = {str(s.get('citation_number')):s for s in audit.get('sources',[])}
        chapter = {'id':setting,'domain':domain,'disease':disease,'title':title,
                   'href':f'{domain}/{disease}/{slug.lower()}.html','source_path':str(path.relative_to(root)),
                   'last_reviewed':fields.get('last reviewed',''),'next_review':fields.get('next review',''),
                   'status':fields.get('status',''),'content_hash':digest(text),
                   'verification':'scoped-source-audit' if audit else 'legacy-audit-pending',
                   'review_scope':audit.get('review_scope','Preserved chapter; legacy claims have not been independently reverified in this release.'),
                   'last_searched':audit.get('searched_at',''), 'limitations':audit.get('limitations',[]),
                   'markdown':text,'phrase':path.with_name('dotphrase.md').read_text() if path.with_name('dotphrase.md').exists() else ''}
        data['chapters'].append(chapter)
        chapter['hierarchy'] = chapter_context(root, setting)
        chapter['independent_review'] = review_status(path.parent) if is_clinical(setting) else {'status': 'reference-module', 'reviews': []}
        local_ids = {}
        source_section = text.split('## Sources',1)[-1].split('## Changelog',1)[0] if '## Sources' in text else ''
        for num, citation in re.findall(r'^(\d+)\. (.+)$',source_section,re.M):
            sid=f'{setting}:ref-{num}'
            verified=audited_sources.get(num,{})
            link=re.search(r'\[[^\]]+\]\((https?://[^)]+)\)',citation)
            record={'id':sid,'chapter_id':setting,'citation_number':int(num),'citation':citation,
                    'title':verified.get('title',citation),'url':verified.get('url',link.group(1) if link else ''),
                    'access':verified.get('access','legacy-unverified'),'retrieved_at':verified.get('retrieved_at',''),
                    'location':verified.get('location',''),'pmid':verified.get('pmid',''),'doi':verified.get('doi','')}
            record['source_year'] = citation_year(citation, verified)
            data['sources'].append(record)
            if verified.get('id'): local_ids[verified['id']]=sid
        # Keep source records not assigned a numbered chapter reference, with honest provenance.
        for source in audit.get('sources',[]):
            if source.get('id') not in local_ids:
                sid=f"{setting}:source-{source.get('id',len(local_ids))}"
                local_ids[source.get('id')]=sid
                data['sources'].append({**source,'id':sid,'chapter_id':setting})
        def normalized_claim(value):
            return re.sub(r'\s+', ' ', re.sub(r'\[\^\d+\]', '', value)).strip(' -|\t')
        audited_texts={normalized_claim(c.get('text','')) for c in audit.get('claims',[]) if c.get('verification')=='verified'}
        section=''
        for line_no,line in enumerate(text.splitlines(),1):
            if line.startswith('## '): section=line[3:]
            refs=re.findall(r'\[\^(\d+)\]',line)
            if refs and section not in ['Sources','Changelog']:
                data['claims'].append({'id':f'{setting}:line-{line_no}','chapter_id':setting,'section':section,
                                       'text':line.strip(),'source_ids':[f'{setting}:ref-{n}' for n in sorted(set(refs),key=int)],
                                       'verification':'indexed-with-audited-match' if normalized_claim(line) in audited_texts else 'indexed-not-reverified','source_line':line_no,'location':''})
        for claim in audit.get('claims',[]):
            source_ids=[local_ids.get(s,s) for s in claim.get('source_ids',[])]
            if claim.get('verification')=='verified' and (not source_ids or not claim.get('location')):
                raise ValueError(f'Verified claim lacks sources/location: {setting} {claim.get("id")}')
            data['claims'].append({**claim,'id':f"{setting}:audit-{claim.get('id',len(data['claims']))}",
                                   'chapter_id':setting,'source_ids':source_ids})
        for readout in audit.get('readouts',[]):
            data['readouts'].append({**readout,'id':f"{setting}:readout-{readout.get('id',len(data['readouts']))}",
                                    'chapter_id':setting,'source_ids':[local_ids.get(s,s) for s in readout.get('source_ids',[])]})
        for regimen in audit.get('regimens',[]):
            data['regimens'].append({**regimen,'id':f"{setting}:regimen-{regimen.get('id',len(data['regimens']))}",
                                    'chapter_id':setting,'source_ids':[local_ids.get(s,s) for s in regimen.get('source_ids',[])]})
        for entry in text.split('## Changelog',1)[-1].splitlines() if '## Changelog' in text else []:
            m=re.match(r'- (\d{4}-\d{2}-\d{2}): (.*)',entry)
            if m: data['changes'].append({'id':digest(setting+entry)[:24],'chapter_id':setting,'date':m[1],'text':m[2],'kind':'published-clinical-change'})
        data['coverage'].append({'id':setting,'disease':disease,'title':title,'href':chapter['href'],
                                 'status':'scoped-review' if audit else 'existing-needs-audit','review_scope':chapter['review_scope'],
                                 'independent_review':chapter['independent_review'],
                                 'nccn_reference_check':nccn_reference_check(root, setting)})
    validate_structure(root, {c['id'] for c in data['chapters']})
    planned=root/'data/coverage-plan.json'
    if planned.exists():
        existing={c['id'] for c in data['coverage']}
        for row in json.loads(planned.read_text()):
            if row['id'] not in existing: data['coverage'].append({**row,'status':'missing','href':''})
    source_records={s['id']:s for s in data['sources']}
    for collection in ['claims','readouts','regimens']:
        for record in data[collection]:
            linked=[source_records[s] for s in record.get('source_ids',[]) if s in source_records]
            primary=[s for s in linked if s.get('pmid') or 'pubmed.ncbi.nlm.nih.gov/' in s.get('url','')]
            years=[s['source_year'] for s in (primary or linked) if s.get('source_year')]
            record['source_year']=record.get('source_year') or (max(years) if years else None)
    sources=set(source_records)
    for collection in ['claims','readouts','regimens']:
        for record in data[collection]:
            missing=set(record.get('source_ids',[]))-sources
            if missing: raise ValueError(f'Broken source links in {record["id"]}: {missing}')
    # No changing build timestamp in the content hash; idempotent hosted imports.
    payload={'schema_version':1, 'content_hash':digest(json.dumps(data,sort_keys=True,ensure_ascii=False)), **data}
    out=root/'data';out.mkdir(exist_ok=True)
    (out/'handbook.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    dbpath=out/'handbook.sqlite'
    connection=sqlite3.connect(dbpath)
    with connection:
        for name, rows in data.items():
            connection.execute(f'CREATE TABLE IF NOT EXISTS {name} (id TEXT PRIMARY KEY, chapter_id TEXT, payload TEXT NOT NULL)')
            connection.execute(f'DELETE FROM {name}')
            connection.executemany(f'INSERT INTO {name} VALUES (?,?,?)',[(r['id'],r.get('chapter_id'),json.dumps(r,ensure_ascii=False)) for r in rows])
    connection.close()
    print(json.dumps({name:len(rows) for name,rows in data.items()}))
    return payload

if __name__=='__main__': build()
