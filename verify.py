"""Verify a frozen aggregate-only company-registration publication, offline."""
from datetime import date,datetime,timedelta
from pathlib import Path
from urllib.parse import urlsplit
import csv,hashlib,json,re

root=Path(__file__).resolve().parent
for entry in (root/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
 expected,name=entry.split('  ',1);path=(root/name).resolve()
 assert path.is_relative_to(root) and path.is_file()
 assert hashlib.sha256(path.read_bytes()).hexdigest()==expected,name

paths=list((root/'snapshots').glob('*/company-registrations.json'))
assert paths
for path in paths:
 data=json.loads(path.read_text(encoding='utf-8'))
 assert set(data)=={'as_of_utc','retention_start','definition','excluded_countries','countries'}
 asof=datetime.fromisoformat(data['as_of_utc']);retention=date.fromisoformat(data['retention_start'])
 assert asof.utcoffset()==timedelta(0) and path.parent.name==asof.strftime('%Y%m%dT%H%M%SZ')
 assert data['excluded_countries']==['DK']
 assert len(data['countries'])==len({r['code'] for r in data['countries']})==15
 fields={'code','country','source','source_url','source_cutoff','last_import_utc','import_error','period_start','period_end','records','period_complete_in_retention','previous_start','previous_end','previous_records','retained_records','with_activity_or_codes'}
 for row in data['countries']:
  assert set(row)==fields and re.fullmatch('[A-Z]{2}',row['code']) and row['code'] not in data['excluded_countries']
  parsed=urlsplit(row['source_url']);assert parsed.scheme=='https' and parsed.hostname and not parsed.username and not parsed.password
  start=date.fromisoformat(row['period_start']);end=date.fromisoformat(row['period_end'])
  prev_start=date.fromisoformat(row['previous_start']);prev_end=date.fromisoformat(row['previous_end'])
  assert end-start==prev_end-prev_start==timedelta(days=6) and prev_end+timedelta(days=1)==start
  assert end<asof.date() and row['period_complete_in_retention']==(start>=retention)
  assert type(row['period_complete_in_retention']) is bool and type(row['import_error']) is bool
  if row['source_cutoff']:assert date.fromisoformat(row['source_cutoff'])==end
  if row['last_import_utc']:
   imported=datetime.fromisoformat(row['last_import_utc']);assert imported.utcoffset()==timedelta(0) and imported<=asof
  for key in ['records','retained_records','with_activity_or_codes']:assert type(row[key]) is int and row[key]>=0
  assert row['records']<=row['retained_records'] and row['with_activity_or_codes']<=row['retained_records']
  if row['previous_records'] is None:assert prev_start<retention
  else:
   assert prev_start>=retention and type(row['previous_records']) is int and row['previous_records']>=0
   assert row['records']+row['previous_records']<=row['retained_records']
 with (path.parent/'company-registrations.csv').open(encoding='utf-8',newline='') as stream:
  reader=csv.DictReader(stream);columns=reader.fieldnames;actual=list(reader)
 assert set(columns)==fields-{'import_error','period_complete_in_retention'}
 expected=[{key:'' if row[key] is None else str(row[key]) for key in columns} for row in data['countries']]
 assert actual==expected,'CSV/JSON agreement'
 print('PASS',path.parent.name,': 15 aggregate-only rows, hashes, UTC dates, source windows, retention boundaries, count relationships and CSV agreement')
