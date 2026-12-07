"""MERGE-R40: fictional stable-cue text comparisons; no files, audio or network."""
import json

def reconcile(base, left, right):
    if set(base) != set(left) or set(base) != set(right):
        raise ValueError('Changed cue set requires an explicit mapping')
    rows = []
    for cue, original in base.items():
        a, b = left[cue], right[cue]
        if a == b:
            status, candidate = ('unchanged' if a == original else 'same_change'), a
        elif a == original:
            status, candidate = 'right_only', b
        elif b == original:
            status, candidate = 'left_only', a
        else:
            status, candidate = 'conflict', None
        rows.append(dict(cue=cue, base=original, left=a, right=b,
                         status=status, candidate=candidate, listening='not_performed', approval='pending'))
    return rows

base = {'C01':'We waited by the board.', 'C02':'I left at six.', 'C03':'The door was open.'}
left = dict(base, C01='We waited by the noticeboard.')
right = dict(base, C02='I left at seven.')
disjoint = reconcile(base, left, right)
clash = reconcile(base, left, dict(base, C01='We waited by the message board.'))
same = reconcile(base, left, left)
deletion = reconcile(base, dict(base, C03=''), base)
delete_edit = reconcile(base, dict(base, C03=''), dict(base, C03='The door was closed.'))
checks = 0
def check(condition):
    global checks
    assert condition
    checks += 1
check([r['status'] for r in disjoint] == ['left_only','right_only','unchanged'])
check(disjoint[0]['candidate'] == left['C01'])
check(disjoint[1]['candidate'] == right['C02'])
check(disjoint[2]['candidate'] == base['C03'])
check(right['C01'] == base['C01'] and right['C01'] != left['C01'])
check(left['C02'] == base['C02'] and left['C02'] != right['C02'])
check(clash[0]['status'] == 'conflict')
check(clash[0]['candidate'] is None)
check(clash[0]['left'] == left['C01'] and clash[0]['right'].endswith('message board.'))
check(same[0]['status'] == 'same_change')
check(same[0]['approval'] == 'pending')
check(all(r['listening'] == 'not_performed' for r in disjoint + clash + same))
check(deletion[2]['status'] == 'left_only' and deletion[2]['candidate'] == '')
check(delete_edit[2]['status'] == 'conflict' and delete_edit[2]['candidate'] is None)
check(reconcile(base, base, base)[0]['status'] == 'unchanged')
check(reconcile(base, right, left)[0]['candidate'] == left['C01'])
try:
    reconcile(base, {k:v for k,v in left.items() if k != 'C03'}, right)
except ValueError:
    check(True)
else:
    check(False)
check(base == {'C01':'We waited by the board.', 'C02':'I left at six.', 'C03':'The door was open.'})
print(json.dumps(dict(exercise='MERGE-R40', assertions=checks, scope='Fictional text; not a Git implementation or listening test',
                     base=base, left=left, right=right, disjoint=disjoint, conflict=clash,
                     same_change=same, deletion=deletion, deletion_vs_edit=delete_edit), indent=2))
