#!/usr/bin/env python3
"""Validate package integrity/results structure. Does NOT execute application tests."""
import argparse,collections,csv,hashlib,json,re,sys
from pathlib import Path
P=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(ok,message):
    if not ok:raise ValueError(message)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--results',type=Path,help='Optional current results.jsonl; paths in evidence are relative to its directory')
    args=ap.parse_args()
    for line in (P/'CHECKSUMS.sha256').read_text().splitlines():
        digest,name=line.split('  ',1)
        check((P/name).is_file(),'Missing frozen file: '+name)
        check(sha(P/name)==digest,'Frozen file changed: '+name)
    m=json.loads((P/'manifest.json').read_text());data=json.loads((P/'all_tests.json').read_text());ts=data['tests']
    ids=[t['id'] for t in ts];expected=[f'CFE3-{i:03d}' for i in range(1,m['cua_test_count']+1)]
    check(ids==expected,'Case IDs/count/order mismatch')
    check(data['test_count']==m['cua_test_count']==len(ts)==m['cua_test_count'],'Count mismatch')
    check(data['source_sha256']==sha(P/'SOURCE_REQUIREMENTS_V3.txt'),'Source mismatch')
    check(sha(P/'all_tests.json')==m['files_sha256']['all_tests.json'],'Canonical test hash mismatch')
    check(len({t['title'].casefold() for t in ts})==len(ts),'Duplicate title')
    check(len({json.dumps([t['steps'],t['acceptance_criteria']],sort_keys=True) for t in ts})==len(ts),'Duplicate action/criteria body')
    check(all(t['initial_status']=='NOT_RUN' and t['scope']=='required' and t['steps'] and t['acceptance_criteria'] for t in ts),'Malformed case')
    source=(P/'SOURCE_REQUIREMENTS_V3.txt').read_text()
    refs=set(re.findall(r'\*\*((?:V3-A\d+|V3-\d+|C-\d+))\.',source));refs.update(re.findall(r'\| (A-\d+) \|',source))
    check(len(refs)==100,'Unexpected source requirement inventory')
    check(all(set(t['requirement_refs'])<=refs for t in ts),'Unknown requirement reference')
    with (P/'test_index.csv').open(newline='') as f: index=list(csv.DictReader(f))
    check([x['id'] for x in index]==ids,'Index ID mismatch')
    check(all(r['title']==t['title'] and r['difficulty']==t['difficulty'] for r,t in zip(index,ts)),'Index content mismatch')
    with (P/'coverage_matrix.csv').open(newline='') as f: coverage=list(csv.DictReader(f))
    check({x['requirement'] for x in coverage}==refs,'Coverage inventory mismatch')
    check(all(x['cua_case_ids'] or x['technical_reference_only'] for x in coverage),'Unmapped requirement')
    doc=(P/'TESTS.md').read_text()
    check(re.findall(r'^## (CFE3-\d+) —',doc,re.M)==ids,'Readable test list mismatch')
    print(f'Package PASS: {len(ts)} fixed cases; source, hashes, index, coverage and readable list match.')
    print('Difficulty:',dict(collections.Counter(t['difficulty'] for t in ts)))
    audit=json.loads((P/'requirement_audit.json').read_text())['requirements']
    check({r['requirement_id'] for r in audit}==refs,'Facet audit inventory mismatch')
    check(all(r['reviewed_facets'] for r in audit),'Empty manual facet audit row')
    jp=json.loads((P/'JOURNEY_PLAN.json').read_text())['journeys']
    check({j['id'] for j in jp}=={f'A-{i:02d}' for i in range(1,15)},'Journey inventory mismatch')
    check(all(set(j['main_chain']+j['additional_cases_or_branches'])<=set(ids) for j in jp),'Unknown journey case ID')
    check(all(j['required_for_ui_scope'] and not j['counts_as_additional_test'] for j in jp),'Journey counting/scope mismatch')
    with (P/'migration_map.csv').open(newline='') as f: migration=list(csv.DictReader(f))
    check([r['id'] for r in migration]==ids,'Migration IDs mismatch')
    check(sum(r['change_class']=='ADDED' for r in migration)==m['added_cases'],'Addition count mismatch')
    check(sum(r['change_class']=='STRENGTHENED' for r in migration)==m['strengthened_original_cases'],'Strengthened count mismatch')
    print('Facet audit, required journey plan and migration map match.')
    if args.results:
        rows=[json.loads(x) for x in args.results.read_text().splitlines() if x.strip()]
        check(len(rows)==len(ts) and {x['test_id'] for x in rows}==set(ids),'Results must contain exactly the manifest count of unique known IDs')
        byid={t['id']:t for t in ts}; counts=collections.Counter()
        for r in rows:
            cid=r['test_id']; status=r['status'];counts[status]+=1
            check(r.get('case_revision')==byid[cid]['case_revision'],cid+': case revision mismatch; follow migration_map.csv')
            check(status in {'NOT_RUN','IN_PROGRESS','PASS','FAIL','BLOCKED'},cid+': invalid status')
            ac=[x['id'] for x in byid[cid]['acceptance_criteria']]
            check([x['criterion_id'] for x in r['criteria']]==ac,cid+': criterion IDs/order mismatch')
            check(all(x['status'] in {'PASS','FAIL','UNVERIFIED'} for x in r['criteria']),cid+': invalid criterion status')
            if status=='NOT_RUN':
                check(not r['attempt_ids'] and r['latest_attempt_id'] is None and all(x['status']=='UNVERIFIED' for x in r['criteria']),cid+': NOT_RUN has executed data')
            else:
                check(bool(r['attempt_ids']) and r['latest_attempt_id'] in r['attempt_ids'],cid+': attempt provenance missing')
                check(bool(r['updated_at']),cid+': updated timestamp missing')
            if status=='PASS':check(all(x['status']=='PASS' for x in r['criteria']),cid+': PASS requires every criterion')
            if status=='FAIL':check(bool(r['failure_reason']) and any(x['status']=='FAIL' for x in r['criteria']),cid+': FAIL reason/criterion missing')
            if status=='BLOCKED':check(bool(r['blocker_code']) and bool(r['blocker_detail']) and not any(x['status']=='FAIL' for x in r['criteria']),cid+': blocked reason missing or observable failure should be FAIL')
            for c in r['criteria']:
                if c['status']!='UNVERIFIED':check(bool(c['actual_observation']) and bool(c['evidence_paths']),cid+': observed criterion lacks observation/evidence')
                for ep in c['evidence_paths']:
                    check((args.results.parent/ep).is_file(),cid+': missing evidence '+ep)
        print('Results structure PASS:',dict(counts))
        print('This validates structure and referenced-file existence, not screenshot authenticity or application behavior.')
    else:print('No application test has been executed by this validator.')
if __name__=='__main__':
    try:main()
    except (ValueError,KeyError,OSError,json.JSONDecodeError) as e:
        print('VALIDATION FAILED:',e,file=sys.stderr);sys.exit(1)
