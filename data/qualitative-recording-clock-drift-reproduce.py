"""Fictional DRIFT-R42 arithmetic only. No media, input paths or network."""
from fractions import Fraction as F
import json

ANCHORS = [(0, 5), (3600, '3605.72')]
def fit(anchors):
    (x0,y0),(x1,y1) = [tuple(F(str(v)) for v in p) for p in anchors]
    if x0 < 0 or x1 <= x0 or y0 < 0 or y1 <= y0:
        raise ValueError('ordered, distinct coordinates required')
    a = (y1-y0)/(x1-x0)
    return (a, y0-a*x0, x0, x1)

def mapped(model, t, version='B/V1'):
    if version != 'B/V1': raise ValueError('version not supplied')
    t = F(str(t)); a,b,lo,hi = model
    if not lo <= t <= hi: raise ValueError('outside anchor span')
    return a*t+b

def run():
    checks=[]
    def check(name, condition):
        assert condition, name
        checks.append(name)
    def rejects(name, fn):
        try: fn()
        except (ValueError, ZeroDivisionError): check(name, True)
        else: raise AssertionError(name)
    model=fit(ANCHORS)
    check('declared scale',model[0]==F('1.0002'))
    check('declared intercept',model[1]==5)
    check('first anchor fits',mapped(model,0)==5)
    check('last anchor fits',mapped(model,3600)==F('3605.72'))
    check('offset fits first point',F(0)+5==mapped(model,0))
    check('offset misses last point',mapped(model,3600)-(F(3600)+5)==F('.72'))
    check('independent linear midpoint',mapped(model,1800)==F('1805.36'))
    check('midpoint offset error',mapped(model,1800)-(F(1800)+5)==F('.36'))
    check('mapped interval start',mapped(model,1200)==F('1205.24'))
    check('mapped interval end',mapped(model,1202)==F('1207.2404'))
    check('interval scales',mapped(model,1202)-mapped(model,1200)==F('2.0004'))
    residual=F('1805.60')-mapped(model,1800)
    check('held out bend residual',residual==F('.24'))
    check('declared tolerance rejects bend',abs(residual)>F('.05'))
    check('endpoint fits do not validate middle',mapped(model,0)==5 and mapped(model,3600)==F('3605.72') and abs(residual)>F('.05'))
    rejects('duplicate local anchor',lambda:fit([(0,5),(0,7)]))
    rejects('reversed local anchors',lambda:fit([(2,5),(1,7)]))
    rejects('nonpositive scale',lambda:fit([(0,5),(2,4)]))
    rejects('negative local coordinate',lambda:fit([(-1,5),(2,7)]))
    rejects('no extrapolation',lambda:mapped(model,3601))
    rejects('different version unresolved',lambda:mapped(model,1200,'B/V2'))
    return dict(fixture='DRIFT-R42',scope='Fictional exact rational arithmetic; no audio or synchronization measurement',assertions=len(checks),checks=checks,scale=str(model[0]),intercept=str(model[1]),offsetEndErrorSeconds='0.72',heldOutResidualSeconds='0.24',declaredToleranceSeconds='0.05',audioReviewed=False)

if __name__=='__main__': print(json.dumps(run(),indent=2))
