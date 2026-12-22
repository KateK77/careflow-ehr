"""Persist CUA observations only. Never calls the application or executes tests."""
import json,sys,os
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
R=Path(__file__).resolve().parents[1]
S=R.parents[1]/'evaluation-input/CareFlow_EHR_V3_Independent_CUA_288_v1_1'
T={x['id']:x for x in json.loads((S/'all_tests.json').read_text())['tests']}
def atomic(p,d,jsonl=False):
 q=p.with_suffix(p.suffix+'.tmp');q.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in d) if jsonl else json.dumps(d,indent=2,ensure_ascii=False)+'\n');q.replace(p)
def now():return datetime.now(ZoneInfo('America/Chicago')).isoformat()
def run(data):
 rows=[json.loads(x) for x in (R/'results.jsonl').read_text().splitlines()];lookup={x['test_id']:x for x in rows}
 for change in data['cases']:
  tid=change['id']; row=lookup[tid];folder=R/'attempts'/tid;folder.mkdir(exist_ok=True,parents=True);ts=now()
  if change['action']=='start':
   if row['status']!='NOT_RUN':raise ValueError('Case already started; reconcile instead of redoing: '+tid)
   aid='attempt-001';a=json.loads((S/'attempt_template.json').read_text());a.update(run_id=R.name,test_id=tid,attempt_id=aid,started_at=ts,actor_aliases=change.get('actors',[]),roles=change.get('roles',[]),before_state=change.get('before'),fixture_urls=change.get('urls',[]),tool_name='mcp__codex_apps__browser_js',interaction_mode='mixed',status='STARTED');atomic(folder/(aid+'.started.json'),a);row.update(status='IN_PROGRESS',latest_attempt_id=aid,attempt_ids=[aid],updated_at=ts)
  else:
   aid=row['latest_attempt_id'];a=json.loads((folder/(aid+'.started.json')).read_text())
   if change['action']=='finish' and (folder/(aid+'.json')).exists():raise ValueError('Immutable attempt already exists')
   criteria=change.get('criteria',row['criteria']);assert len(criteria)==len(T[tid]['acceptance_criteria'])
   if change.get('status')=='PASS':assert all(c['status']=='PASS' for c in criteria)
   for c in criteria:
    for p in c.get('evidence_paths',[]):assert (R/p).is_file(),p
   a.update(actual_actions=change.get('actions',[]),criteria=criteria,screenshots=change.get('screenshots',[]),after_state=change.get('after'),fixture_urls=change.get('urls',a['fixture_urls']),safe_next_step=change.get('next'),failure_reason=change.get('reason'),blocker_code=change.get('blocker'))
   if change['action']=='finish':
    a.update(status=change['status'],finished_at=ts);atomic(folder/(aid+'.json'),a);row.update(status=change['status'],criteria=criteria,failure_reason=change.get('reason') if change['status']=='FAIL' else None,blocker_code=change.get('blocker'),blocker_detail=change.get('reason') if change['status']=='BLOCKED' else None,updated_at=ts)
   else:atomic(folder/(aid+'.progress.json'),a);row.update(criteria=criteria,updated_at=ts)
 atomic(R/'results.jsonl',rows,True)
 cp=json.loads((R/'checkpoint.json').read_text());cp['counts']={k:sum(x['status']==k for x in rows) for k in ['PASS','FAIL','BLOCKED','NOT_RUN','IN_PROGRESS']};cp['last_saved_at']=now()
 closed=[x for x in data['cases'] if x['action']=='finish']
 if closed:cp['last_closed_case']=closed[-1]['id']
 atomic(R/'checkpoint.json',cp);print(cp['counts'])
if __name__=='__main__':run(json.load(sys.stdin))
