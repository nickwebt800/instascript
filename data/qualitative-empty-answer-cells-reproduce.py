"""CELL-R49: authored fiction; no files, audio, network or semantic classifier."""
import json

cards = [
    dict(case='A', version='G1', source='A/G1', state='prompt_not_asked', words=None, cell=''),
    dict(case='B', version='V1', source='B/V1', state='transcription_pending', words=None, cell=''),
    dict(case='C', version='V1', source='C/V1/T08', state='charting_pending', words='The parcel arrived late.', cell=''),
    dict(case='D', version='V1', source='D/V1/T03', state='negative_statement_omitted', words='I had no delivery problem.', cell=''),
]

def negative_statement(case, version):
    matches = [c for c in cards if c['case'] == case]
    if len(matches) != 1:
        raise ValueError('Unknown or ambiguous case')
    c = matches[0]
    if c['version'] != version:
        raise ValueError('Version mismatch')
    if c['state'] != 'negative_statement_omitted' or c['words'] != 'I had no delivery problem.':
        raise ValueError('No declared negative statement')
    return dict(source=c['source'], words=c['words'])

checks = 0
def check(condition):
    global checks
    assert condition
    checks += 1

check(len(cards) == 4)
check(len({c['state'] for c in cards}) == 4)
projection = [c['cell'] for c in cards]
check(projection == ['', '', '', ''])
check(len(set(projection)) == 1)
check(sum(c['state'] == 'negative_statement_omitted' for c in cards) == 1)
check(negative_statement('D', 'V1')['source'] == 'D/V1/T03')
check(negative_statement('D', 'V1')['words'] == cards[3]['words'])
check(cards[2]['words'] == 'The parcel arrived late.')
for case, version in [('A', 'G1'), ('B', 'V1'), ('C', 'V1'), ('D', 'V2'), ('X', 'V1')]:
    try:
        negative_statement(case, version)
    except ValueError:
        check(True)
    else:
        raise AssertionError('Expected refusal')
print(json.dumps(dict(fixture='CELL-R49',fictional=True,cards=cards,lossyProjection=projection,assertions=checks,limit='Declared records only; no listening, classification, application import or population inference.'),indent=2))
