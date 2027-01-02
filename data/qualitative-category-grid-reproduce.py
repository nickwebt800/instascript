"""Authored CATEGORY-R57 fixture; no study files, media or network input."""
import json, platform
import pandas as pd

rows = [
    dict(turn='T01', speaker='A', topic='door', text='The side door was open.'),
    dict(turn='T02', speaker='B', topic='ramp', text='The ramp was steep.'),
]
frame = pd.DataFrame(rows)
frame['speaker'] = pd.Categorical(frame['speaker'], categories=['A', 'B'])
frame['topic'] = pd.Categorical(frame['topic'], categories=['door', 'ramp'])
before = frame.copy(deep=True)
keys = ['speaker', 'topic']

def summarize(data, observed):
    values = data.groupby(keys, observed=observed, dropna=False, sort=True).size()
    return [dict(speaker=a, topic=b, rows=int(n), members=data.loc[
        (data.speaker == a) & (data.topic == b), 'turn'].tolist())
        for (a, b), n in values.items()]

expanded = summarize(frame, False)
observed = summarize(frame, True)
default = frame.groupby(keys, dropna=False, sort=True).size()
ordinary = pd.DataFrame(rows).groupby(keys, observed=False, dropna=False).size()
extended = frame.copy(deep=True)
extended['speaker'] = extended.speaker.cat.add_categories(['C'])
extended_result = summarize(extended, False)
ledger = [dict(x, origin='source-backed' if x['members'] else 'category-grid-only',
               answer_state='not inferred') for x in expanded]
checks = []
def check(name, value):
    assert value, name
    checks.append(dict(name=name, passed=True))

check('two authored source turns', len(frame) == 2)
check('explicit categorical keys', all(str(frame[k].dtype) == 'category' for k in keys))
check('no missing grouping keys', not frame[keys].isna().any().any())
check('expanded four combinations', len(expanded) == 4)
check('expanded exact sizes', [x['rows'] for x in expanded] == [1, 0, 0, 1])
check('zero combinations have no source members', all(not x['members'] for x in expanded if x['rows'] == 0))
check('source backed pairs', [(x['speaker'], x['topic']) for x in observed] == [('A', 'door'), ('B', 'ramp')])
check('observed two combinations', len(observed) == 2)
check('all source IDs retained once', sorted(t for x in observed for t in x['members']) == ['T01', 'T02'])
check('both totals conserve source rows', sum(x['rows'] for x in expanded) == sum(x['rows'] for x in observed) == 2)
check('original frame unchanged', frame.equals(before))
check('current default matches observed true', default.to_dict() == frame.groupby(keys, observed=True, dropna=False).size().to_dict())
check('ordinary string keys do not expand', len(ordinary) == 2)
check('adding unused category creates six pairs', len(extended_result) == 6)
check('unused C has two zero rows', len([x for x in extended_result if x['speaker'] == 'C' and x['rows'] == 0]) == 2)
check('added category adds no source rows or words', len(extended) == len(frame) and extended.text.tolist() == frame.text.tolist())
check('ledger leaves answer state uninferred', all(x['answer_state'] == 'not inferred' for x in ledger))
print(json.dumps(dict(id='CATEGORY-R57',fictional=True,python=platform.python_version(),pandas=pd.__version__,
    construction='embedded two turns; two explicit categorical groupers; size; dropna=False; sort=True',
    source=rows,expanded=expanded,observed=observed,ledger=ledger,
    ordinaryStringPairs=len(ordinary),extended=extended_result,checks=checks),indent=2))
