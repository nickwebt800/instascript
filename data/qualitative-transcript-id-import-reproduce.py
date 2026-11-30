"""ID-R30: wholly fictional CSV component exercise; no file inputs or network."""
import csv
import io
import json
import re
import hashlib

FIXTURE = '''transcript_ref,version,passage,text
007,V1,P1,The paper gate stayed shut.
7,V1,P1,The wooden gate opened.
000,V1,P1,The blue shelf was empty.
0,V1,P1,The green shelf was full.
'''

def parse(value):
    return list(csv.DictReader(io.StringIO(value, newline='')))

def serialize(rows, quoting=csv.QUOTE_MINIMAL):
    target = io.StringIO(newline='')
    writer = csv.DictWriter(target, fieldnames=list(rows[0]), quoting=quoting, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return target.getvalue()

def numeric_policy(value):
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]+', value):
        raise ValueError('Only nonempty ASCII digit strings belong to this authored policy')
    return str(int(value))

def lookup(rows, ref, version=None, passage=None):
    hits = [row for row in rows if row['transcript_ref'] == ref
            and (version is None or row['version'] == version)
            and (passage is None or row['passage'] == passage)]
    return {'status': 'missing' if not hits else 'unique' if len(hits) == 1 else 'ambiguous',
            'candidates': len(hits), 'texts': [row['text'] for row in hits]}

def run():
    checks = []
    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)
    rows = parse(FIXTURE)
    refs = [r['transcript_ref'] for r in rows]
    check('four distinct literal source references', len(set(refs)) == len(rows) == 4)
    check('CSV preserves leading zeros as text in this reader', refs == ['007', '7', '000', '0'])
    check('all source wording and fields survive CSV roundtrip', parse(serialize(rows)) == rows)
    quoted = serialize(rows, csv.QUOTE_ALL)
    check('quote-all produces different CSV bytes', quoted != FIXTURE)
    check('quote-all read preserves complete source table', parse(quoted) == rows)
    converted = [{**r, 'transcript_ref': numeric_policy(r['transcript_ref'])} for r in rows]
    changed = [r['transcript_ref'] for r in converted]
    check('authored conversion produces declared keys', changed == ['7', '7', '0', '0'])
    check('four source keys collapse to two', len(set(changed)) == 2)
    check('gate references collide', changed[0] == changed[1] and refs[0] != refs[1])
    check('shelf references collide', changed[2] == changed[3] and refs[2] != refs[3])
    check('original exact 007 lookup becomes missing', lookup(converted, '007', 'V1', 'P1')['status'] == 'missing')
    check('numeric 7 lookup is ambiguous', lookup(converted, '7', 'V1', 'P1')['candidates'] == 2)
    check('collision retains conflicting fictional wording', len(set(lookup(converted, '7')['texts'])) == 2)
    check('quoted fields do not defeat a later explicit conversion',
          [numeric_policy(r['transcript_ref']) for r in parse(quoted)] == changed)
    padded = [s.zfill(3) for s in changed]
    check('fixed padding does not recover variable-width source IDs', padded != refs and len(set(padded)) == 2)
    for label, invalid in [('empty', ''), ('spaces', ' 007 '), ('sign', '+7'), ('alphanumeric', 'A07')]:
        refused = False
        try:
            numeric_policy(invalid)
        except ValueError:
            refused = True
        check('refuse ' + label, refused)
    version_control = rows + [{**rows[0], 'version': 'V2', 'text': 'An invented later version.'}]
    check('same literal ref without version can remain ambiguous', lookup(version_control, '007')['status'] == 'ambiguous')
    check('full supplied scope resolves original record', lookup(version_control, '007', 'V1', 'P1')['texts'] == [rows[0]['text']])
    return {'exercise': 'ID-R30', 'scope': 'Fictional standard-library CSV and authored conversion only; no external application or audio test',
            'assertions': len(checks), 'checks': checks, 'source': rows, 'converted': converted,
            'quotedCSV': quoted, 'paddedReferences': padded,
            'lookupOriginal': lookup(converted, '007', 'V1', 'P1'), 'lookupConverted': lookup(converted, '7', 'V1', 'P1'),
            'fixtureUTF8SHA256': hashlib.sha256(FIXTURE.encode('utf-8')).hexdigest(),
            'destinationApplication': 'NOT TESTED', 'recordingReview': 'No recording exists', 'result': 'PASS'}

if __name__ == '__main__':
    print(json.dumps(run(), indent=2, ensure_ascii=False))
