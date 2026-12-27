"""CONF-R52: authored fiction, not ASR or listening evidence. Python stdlib only."""
import json
from fractions import Fraction

def select(rows, cutoff):
    if not 0 <= cutoff <= 1:
        raise ValueError('Invalid fixture threshold')
    for word, score in rows:
        if not word or score is None or not 0 <= score <= 1:
            raise ValueError('Invalid fixture row')
    return [word for word, score in rows if score < cutoff]

def mean(rows):
    if not rows:
        raise ValueError('No supplied scores')
    select(rows, Fraction(0))
    return sum((score for word, score in rows), Fraction(0)) / len(rows)

def main():
    checks = []
    def check(name, condition):
        assert condition, name
        checks.append(name)
    def refuses(name, fn):
        try: fn()
        except ValueError: checks.append(name)
        else: raise AssertionError(name)
    rows = [(w, Fraction(99,100)) for w in 'we waited outside'.split()]
    original = list(rows)
    a = 'we waited outside'.split()
    b = 'we waited outside the bell never rang'.split()
    cutoff = Fraction(80,100)
    check('three emitted rows', len(rows)==3)
    check('reference A exact token match', [w for w,s in rows]==a)
    check('reference B has seven words',len(b)==7)
    check('B adds four authored words',b[3:]==['the','bell','never','rang'])
    check('empty low-score list', select(rows,cutoff)==[])
    check('mean is 99/100 over emitted rows', mean(rows)==Fraction(99,100))
    check('cutoff one selects only emitted words',select(rows,Fraction(1))==a)
    check('selected rows cannot include missing passage',not set(b[3:]) & set(select(rows,Fraction(1))))
    low=[(w,Fraction(40,100) if w=='waited' else s) for w,s in rows]
    check('positive low-score control',select(low,cutoff)==['waited'])
    boundary=[('waited',cutoff)]
    check('strict threshold boundary',select(boundary,cutoff)==[])
    check('empty input has empty selection',select([],cutoff)==[])
    refuses('empty mean refused',lambda:mean([]))
    refuses('missing score refused',lambda:select([('we',None)],cutoff))
    refuses('out-of-range score refused',lambda:select([('we',Fraction(101,100))],cutoff))
    refuses('invalid threshold refused',lambda:select(rows,Fraction(-1)))
    check('input rows unchanged',rows==original)
    check('references preserve shared prefix',b[:3]==a)
    return dict(id='CONF-R52',scope='Authored fictional rows and references; no recognition, recording or listening',assertions=len(checks),checks=checks,output=[dict(word=w,score=str(s)) for w,s in rows],referenceA=a,referenceB=b,lowScoreSelection=select(rows,cutoff),emittedMean=str(mean(rows)),listening='not performed')

if __name__ == '__main__':
    print(json.dumps(main(),indent=2))
