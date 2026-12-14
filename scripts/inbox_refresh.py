#!/usr/bin/env python3
"""Paginated, deduplicated PubMed intake. Candidates never become clinical claims automatically."""
from __future__ import annotations
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import time
from urllib.parse import urlencode
import requests
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
TOPICS={
 'prostate':'prostatic neoplasms[MeSH Terms] OR prostate cancer[Title/Abstract]',
 'bladder':'urinary bladder neoplasms[MeSH Terms] OR bladder cancer[Title/Abstract] OR urothelial carcinoma[Title/Abstract]',
 'utuc':'upper tract urothelial[Title/Abstract] OR renal pelvis cancer[Title/Abstract] OR ureteral cancer[Title/Abstract]',
 'kidney':'carcinoma, renal cell[MeSH Terms] OR renal cell carcinoma[Title/Abstract]',
 'testis':'testicular neoplasms[MeSH Terms] OR germ cell tumor[Title/Abstract] OR germ cell tumour[Title/Abstract]',
 'penile':'penile neoplasms[MeSH Terms] OR penile cancer[Title/Abstract]',
 'urethra':'urethral neoplasms[MeSH Terms] OR urethral carcinoma[Title/Abstract]',
 'supportive':'(prostate OR urothelial OR renal cell OR testicular) AND (toxicity OR survivorship OR germline OR biomarker OR supportive care)'
}

def get(endpoint,params):
    # Public documented Entrez endpoints; no journal-prestige exclusion.
    url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'+endpoint+'.fcgi?'+urlencode(params)
    for attempt in range(3):
        try:
            time.sleep(.38)
            response=requests.get(url,headers={'User-Agent':'Alex-MedOnc-Handbook/2.0'},timeout=40)
            response.raise_for_status()
            return response.content
        except Exception:
            if attempt==2:raise
            time.sleep(2**attempt)

def search(query,start,end,max_pages=20):
    term=f'({query}) AND (("{start}"[Date - Publication] : "{end}"[Date - Publication]) OR ("{start}"[Entrez Date] : "{end}"[Entrez Date]))'
    ids=[];count=None
    for page in range(max_pages):
        result=json.loads(get('esearch',{'db':'pubmed','term':term,'retmode':'json','retmax':100,'retstart':page*100,'sort':'pub_date'}))['esearchresult']
        if 'errorlist' in result or 'ERROR' in result:raise RuntimeError(str(result.get('errorlist') or result.get('ERROR')))
        count=int(result['count']);ids.extend(result.get('idlist',[]))
        if len(ids)>=count or not result.get('idlist'):break
    return {'query':term,'count':count,'ids':list(dict.fromkeys(ids)),'status':'complete' if len(ids)>=count else 'partial-page-limit'}

def fetch(ids):
    root=ET.fromstring(get('efetch',{'db':'pubmed','id':','.join(ids),'retmode':'xml'}))
    records=[]
    for article in root.findall('.//PubmedArticle'):
        pmid=article.findtext('.//MedlineCitation/PMID');title=''.join(article.find('.//ArticleTitle').itertext())
        abstract=[{'section':e.get('Label','Abstract'),'text':''.join(e.itertext())} for e in article.findall('.//AbstractText')]
        identifiers={e.get('IdType'):e.text for e in article.findall('.//ArticleId')}
        records.append({'id':'pubmed:'+pmid,'pmid':pmid,'title':title,'url':'https://pubmed.ncbi.nlm.nih.gov/'+pmid+'/',
                        'doi':identifiers.get('doi'),'pmcid':identifiers.get('pmc'),'abstract':abstract,
                        'access':'abstract-retrieved' if abstract else 'metadata-only','verification':'unreviewed-candidate',
                        'publication_types':[e.text for e in article.findall('.//PublicationType')],
                        'journal':article.findtext('.//Journal/Title'),'source_location':'PubMed abstract (not yet claim-checked)'})
    return records

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--days',type=int,default=30);parser.add_argument('--json',action='store_true');parser.add_argument('--no-build',action='store_true');parser.add_argument('--topic',choices=list(TOPICS));args=parser.parse_args()
    stamp=datetime.now(timezone.utc);today=stamp.date().isoformat();start=(stamp-timedelta(days=args.days)).date().isoformat()
    out=ROOT/'inbox';out.mkdir(exist_ok=True);database=out/'evidence-candidates.json'
    old=json.loads(database.read_text()) if database.exists() else {'records':[]};records={r['id']:r for r in old['records']}
    report={'date':today,'window_start':start,'window_end':today,'topics':{},'failures':[],'new_records':0,'status':'completed'}
    topics={args.topic:TOPICS[args.topic]} if args.topic else TOPICS
    id_topics={}
    for topic,query in topics.items():
        try:
            result=search(query,start,today);report['topics'][topic]=result
            if result['status']!='complete':report['status']='partial'
            for pmid in result['ids']:id_topics.setdefault(pmid,[]).append(topic)
        except Exception as error:
            report['topics'][topic]={'query':query,'status':'failed','error':str(error)};report['failures'].append({'topic':topic,'error':str(error)});report['status']='partial'
    ids=list(id_topics)
    for offset in range(0,len(ids),50):
        try:
            for record in fetch(ids[offset:offset+50]):
                previous=records.get(record['id']);record.update(topics=sorted(set(id_topics[record['pmid']]+(previous or {}).get('topics',[]))),retrieved_at=stamp.isoformat(),first_seen=(previous or {}).get('first_seen',today))
                if not previous:report['new_records']+=1
                records[record['id']]=record
        except Exception as error:report['failures'].append({'fetch_batch':ids[offset:offset+50],'error':str(error)});report['status']='partial'
    payload={'schema_version':1,'last_run':report,'records':list(records.values())};temp=database.with_suffix('.tmp');temp.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n');temp.replace(database)
    lines=[f'# Evidence intake {today}','',f'Status: {report["status"]}. Window: {start} through {today}. No journal filter. Records are unreviewed candidates; source passages must be checked before clinical publication.','']
    for topic,result in report['topics'].items():lines.extend([f'## {topic}',f'- Search status: {result["status"]}; matches: {result.get("count","unknown")}.',''])
    for pmid in ids:
        r=records.get('pubmed:'+pmid)
        if r:lines.append(f'- [{r["title"]}]({r["url"]}) — {r["access"]}; PMID {pmid}; topics: {", ".join(r["topics"])}.')
    if report['failures']:lines.extend(['','## Retrieval failures',json.dumps(report['failures'],ensure_ascii=False)])
    (out/f'evidence-intake-{today}.md').write_text('\n'.join(lines)+'\n')
    (out/f'evidence-intake-{today}.json').write_text(json.dumps(report,indent=2)+'\n')
    if not args.no_build:
        from build_wiki import main as build
        build()
    print(json.dumps(report if args.json else {'status':report['status'],'new_records':report['new_records'],'total_records':len(records),'receipt':str(out/f'evidence-intake-{today}.json')},ensure_ascii=False))
    return 1 if report['failures'] else 0
if __name__=='__main__':raise SystemExit(main())
