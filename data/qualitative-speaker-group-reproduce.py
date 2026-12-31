"""GROUP-R55: authored fiction, actual pandas, no file/network input.

Run with Python 3 and pandas installed. JSON goes to stdout.
Only the explicitly constructed object-dtype, single-key route is tested.
"""
import json
import platform
from copy import deepcopy
import pandas as pd

rows = [
    {'turn': 'T01', 'speaker': 'A', 'text': 'The side door was open.'},
    {'turn': 'T02', 'speaker': None, 'text': 'The ramp was blocked.'},
    {'turn': 'T03', 'speaker': 'B', 'text': 'I waited near the gate.'},
    {'turn': 'T04', 'speaker': None, 'text': 'The bell did not ring.'},
    {'turn': 'T05', 'speaker': '', 'text': 'The notice was small.'},
]
original = deepcopy(rows)
df = pd.DataFrame(rows, dtype=object)
before = df.copy(deep=True)
checks = []

def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

def grouped(dropna):
    result = df.groupby('speaker', sort=False, dropna=dropna)['turn'].agg(list)
    return [{'key_is_na': bool(pd.isna(key)),
             'key': None if pd.isna(key) else key,
             'turns': ids} for key, ids in result.items()]

excluded = grouped(True)
retained = grouped(False)
def membership(groups):
    return sorted(t for g in groups for t in g['turns'])

expected = [r['turn'] for r in rows]
default = df.groupby('speaker', sort=False)['turn'].agg(list)
check('five_unique_source_turns', len(set(expected)) == len(rows) == 5)
check('speaker_dtype_object', str(df['speaker'].dtype) == 'object')
check('default_equals_explicit_dropna_true', default.to_dict() == df.groupby('speaker', sort=False, dropna=True)['turn'].agg(list).to_dict())
check('excluded_members_exact', membership(excluded) == ['T01', 'T03', 'T05'])
check('lost_members_exact', sorted(set(expected) - set(membership(excluded))) == ['T02', 'T04'])
check('retained_members_exact', membership(retained) == expected)
check('na_bucket_has_both_unassigned_turns', next(g['turns'] for g in retained if g['key_is_na']) == ['T02', 'T04'])
check('empty_string_is_not_na', not bool(pd.isna(df.loc[4, 'speaker'])))
check('empty_string_turn_survives_dropna_true', next(g['turns'] for g in excluded if g['key'] == '') == ['T05'])
check('none_values_are_na', df['speaker'].isna().tolist() == [False, True, False, True, False])
check('group_size_total_true_three', int(df.groupby('speaker', dropna=True).size().sum()) == 3)
check('group_size_total_false_five', int(df.groupby('speaker', dropna=False).size().sum()) == 5)
check('no_duplicate_members_after_retention', len(membership(retained)) == len(set(membership(retained))))
check('source_dataframe_unchanged', df.equals(before))
check('source_python_rows_unchanged', rows == original)
# A deliberately wrong result keeps the expected total but swaps one ID.
wrong_same_total = ['T01', 'T02', 'T03', 'T04', 'T99']
check('equal_total_does_not_prove_membership', len(wrong_same_total) == len(expected) and set(wrong_same_total) != set(expected))
ledger = [{'turn': r['turn'], 'raw_speaker': r['speaker'],
           'raw_python_type': type(r['speaker']).__name__,
           'key_is_na': bool(pd.isna(r['speaker'])),
           'included_dropna_true': r['turn'] in membership(excluded),
           'included_dropna_false': r['turn'] in membership(retained),
           'speaker_review': 'unresolved' if r['speaker'] in (None, '') else 'authored local label only'} for r in rows]
print(json.dumps({'exercise': 'GROUP-R55', 'fictional': True,
    'python': platform.python_version(), 'pandas': pd.__version__,
    'construction': 'pd.DataFrame(embedded_rows, dtype=object); single speaker key; sort=False',
    'input': rows, 'dropna_true': excluded, 'dropna_false': retained,
    'ledger': ledger, 'checks': len(checks), 'passed': checks,
    'limits': 'No CSV import, multi-key group, participant identity, audio, ASR, QDA product or speed test.'}, indent=2))
