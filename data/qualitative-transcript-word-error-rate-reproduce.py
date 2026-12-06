"""SCORE-R39. Authored text only; no recording, ASR, network or external file input."""
import json
from fractions import Fraction
def distance(reference,hypothesis):
    a=reference.split();b=hypothesis.split();row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        nxt=[i]
        for j,y in enumerate(b,1):nxt.append(min(row[j]+1,nxt[j-1]+1,row[j-1]+(x!=y)))
        row=nxt
    return row[-1]
def score(reference,hypothesis):
    n=len(reference.split())
    if not n:raise ValueError('Empty reference: WER undefined in this exercise')
    e=distance(reference,hypothesis)
    return {'reference':reference,'hypothesis':hypothesis,'reference_tokens':n,'minimum_edits':e,'wer_fraction':str(Fraction(e,n)),'wer_percent':100*e/n}
ref='well i did not enjoy the long journey home yesterday'
rows={'delete_well':score(ref,ref.removeprefix('well ')),
      'delete_not':score(ref,ref.replace('not ','')),
      'exact':score(ref,ref)}
short=score('i did not agree','i did agree')
longref='we discussed the route and the timetable before walking back to the station together after lunch'
long=score(longref,longref)
pooled=Fraction(short['minimum_edits']+long['minimum_edits'],short['reference_tokens']+long['reference_tokens'])
mean=(Fraction(short['minimum_edits'],short['reference_tokens'])+Fraction(long['minimum_edits'],long['reference_tokens']))/2
raw=score('We agreed.','we agreed')
def normal(s):return s.lower().replace('.','')
normalized=score(normal('We agreed.'),normal('we agreed'))
tests=[len(ref.split())==10,rows['delete_well']['minimum_edits']==1,rows['delete_not']['minimum_edits']==1,
       rows['delete_well']['wer_fraction']=='1/10',rows['delete_not']['wer_percent']==10,
       rows['exact']['minimum_edits']==0,short['reference_tokens']==4,short['wer_percent']==25,
       long['reference_tokens']==16,long['minimum_edits']==0,pooled==Fraction(1,20),mean==Fraction(1,8),
       pooled!=mean,raw['minimum_edits']==2,normalized['minimum_edits']==0,
       distance('a b','a x b')==1,distance('a b','a')==1,distance('a b','a c')==1,
       distance('a b','a b')==0,distance('a','a b c')==2]
empty_rejected=False
try:score('','a')
except ValueError:empty_rejected=True
tests.append(empty_rejected)
assert all(tests)
print(json.dumps({'exercise':'SCORE-R39','scope':'Fictional text comparison, not recognition accuracy or human listening',
 'token_rule':'case-sensitive whitespace split; punctuation retained unless explicit normalization control',
 'assertions':len(tests),'equal_score_rows':rows,'aggregation':{'short':short,'long':long,'pooled_fraction':str(pooled),'pooled_percent':float(pooled*100),'mean_fraction':str(mean),'mean_percent':float(mean*100)},
 'normalization':{'raw':raw,'normalized':normalized},'listening_review':'not performed','research_approval':'not assessed'},indent=2))
