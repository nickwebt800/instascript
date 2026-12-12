"""Fictional review-policy checks; no spreadsheet import, evaluation or study input."""
import json
from copy import deepcopy

SOURCE = {'turn':'T01','version':'V1','text':'=1+1'}
def review(source, observed):
    reasons=[]
    for key in ('turn','version'):
        if observed.get(key)!=source[key]: reasons.append(key+' mismatch')
    if observed.get('stored_type')!='text': reasons.append('literal text not established')
    if observed.get('stored_text')!=source['text']: reasons.append('wording mismatch')
    if observed.get('reopened') is not True: reasons.append('saved copy not checked')
    return {'decision':'hold' if reasons else 'accept fixture handoff','reasons':reasons}

def main():
    checks=[]
    def check(name,condition):
        assert condition,name
        checks.append(name)
    good=dict(turn='T01',version='V1',stored_type='text',stored_text='=1+1',reopened=True)
    cases={
      'literal':good,
      'formula_with_same_characters':dict(good,stored_type='formula'),
      'result_only':dict(good,stored_type='number',stored_text='2'),
      'display_matches_but_type_unknown':dict(good,stored_type=None),
      'literal_prefix_added':dict(good,stored_text="'=1+1"),
      'first_view_only':dict(good,reopened=False),
      'wrong_turn':dict(good,turn='T02'),
      'wrong_version':dict(good,version='V2'),
      'missing_stored_text':{k:v for k,v in good.items() if k!='stored_text'},
    }
    before=deepcopy(cases)
    results={k:review(SOURCE,v) for k,v in cases.items()}
    check('literal text and checked saved copy accepted',results['literal']['decision']=='accept fixture handoff')
    for k in cases:
        if k!='literal':check(k+' held',results[k]['decision']=='hold')
    check('same characters do not establish text type',cases['literal']['stored_text']==cases['formula_with_same_characters']['stored_text'])
    check('a prefix changes literal source characters',cases['literal_prefix_added']['stored_text']!=SOURCE['text'])
    check('review does not modify observations',cases==before)
    check('unknown observation stays held',review(SOURCE,{})['decision']=='hold')
    check('missing reopen evidence stays held',review(SOURCE,{k:v for k,v in good.items() if k!='reopened'})['decision']=='hold')
    check('JSON literal roundtrip preserves the equals sign',json.loads(json.dumps(SOURCE))==SOURCE)
    print(json.dumps({'fixture':'LITERAL-R46','scope':'Authored observations and policy only; no formula evaluation or spreadsheet trial','source':SOURCE,'observations':cases,'decisions':results,'checks':checks,'assertions':len(checks)},indent=2))
if __name__=='__main__':main()
