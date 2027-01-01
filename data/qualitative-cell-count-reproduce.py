"""COUNT-R56: authored matrix records; no files, audio or network input.

Python 3 + pandas. Explicit object dtype; one complete topic grouping key.
The declared source wording and states are supplied, never inferred by count.
"""
import json
import platform
from copy import deepcopy
import pandas as pd

rows = [
    dict(case='A', topic='delivery', source='A/G1', state='prompt_not_asked', words=None, cell=None),
    dict(case='B', topic='delivery', source='B/V1', state='transcription_pending', words=None, cell=None),
    dict(case='C', topic='delivery', source='C/V1/T08', state='charting_pending', words='The parcel arrived late.', cell=''),
    dict(case='D', topic='delivery', source='D/V1/T03', state='negative_statement_charted', words='I had no delivery problem.', cell='I had no delivery problem.'),
]
original = deepcopy(rows)
df = pd.DataFrame(rows, dtype=object)
before = df.copy(deep=True)
group = df.groupby('topic', sort=False, dropna=False)
row_total = int(group.size().iloc[0])
cell_count = int(group['cell'].count().iloc[0])
source_count = int(group['words'].count().iloc[0])
cell_ids = df.loc[df['cell'].notna(), 'case'].tolist()
source_ids = df.loc[df['words'].notna(), 'case'].tolist()
negative_ids = df.loc[df['state'].eq('negative_statement_charted'), 'case'].tolist()
filled = df.copy(deep=True)
filled['cell'] = filled['cell'].fillna('')
filled_count = int(filled.groupby('topic', sort=False, dropna=False)['cell'].count().iloc[0])
checks = []
def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)
check('four_unique_declared_cases', len(set(df['case'])) == len(df) == 4)
check('explicit_object_cell_dtype', str(df['cell'].dtype) == 'object')
check('complete_single_topic_key', df['topic'].notna().all() and df['topic'].nunique() == 1)
check('size_counts_four_rows', row_total == 4)
check('cell_count_counts_two_nonmissing_values', cell_count == 2)
check('nonmissing_cell_members_C_D', cell_ids == ['C', 'D'])
check('empty_string_is_nonmissing', not pd.isna(df.loc[2, 'cell']))
check('two_none_cells_are_missing', df['cell'].isna().tolist() == [True, True, False, False])
check('source_word_count_two', source_count == 2 and source_ids == ['C', 'D'])
check('only_D_declared_negative', negative_ids == ['D'])
check('cell_count_not_negative_count', cell_count != len(negative_ids))
check('fillna_changes_count_to_four', filled_count == 4)
check('fillna_preserves_ids', filled['case'].tolist() == df['case'].tolist())
check('fillna_does_not_add_source_words', filled['words'].equals(df['words']))
check('fillna_does_not_change_states', filled['state'].equals(df['state']))
check('source_dataframe_unchanged', df.equals(before))
check('source_python_rows_unchanged', rows == original)
print(json.dumps(dict(exercise='COUNT-R56', fictional=True, python=platform.python_version(), pandas=pd.__version__, construction='DataFrame(rows, dtype=object); groupby topic sort=False dropna=False; no missing grouping key', input=rows, results=dict(size=row_total, cell_count=cell_count, cell_count_members=cell_ids, source_word_count=source_count, source_word_members=source_ids, declared_negative_members=negative_ids, filled_cell_count=filled_count), ledger=[dict(case=r['case'], source=r['source'], raw_cell=r['cell'], cell_is_missing=bool(pd.isna(r['cell'])), included_in_cell_count=r['case'] in cell_ids, declared_state=r['state']) for r in rows], checks=len(checks), passed=checks, limits='No CSV import, QDA application, source recording, listening, response detection, participant count or population inference. States and words authored.'), indent=2))
