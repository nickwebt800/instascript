import copy,json
CONVENTIONS={'C1':['wording','speaker_labels'],'C2':['wording','speaker_labels','fillers','restarts']}
DOCS=[{'reference':'A','version':'V1','convention':'C1','text':'I filed the form.','review_scope':['wording','speaker_labels']},{'reference':'B','version':'V1','convention':'C1','text':'Um, I filed the form.','review_scope':['wording','speaker_labels','fillers']},{'reference':'C','version':'V1','convention':'C1','text':'I, I filed the form.','review_scope':['wording','speaker_labels','restarts']},{'reference':'D','version':'V1','convention':'C1','text':'I filed the form.','review_scope':[]}]
def pending(doc,target):
 if target not in CONVENTIONS: raise ValueError('Unknown target convention')
 return sorted(set(CONVENTIONS[target])-set(doc['review_scope']))
def run():
 checks=0;before=copy.deepcopy(DOCS);results=[]
 expected=[['fillers','restarts'],['restarts'],['fillers'],['fillers','restarts','speaker_labels','wording']]
 for doc,exp in zip(DOCS,expected):
  result=pending(doc,'C2');assert result==exp;checks+=1
  assert doc==before[len(results)];checks+=1
  results.append({'reference':doc['reference'],'target':'C2','pending':result,'source_truth':'not evaluated'})
 relabel=copy.deepcopy(DOCS[0]);relabel['convention']='C2'
 assert pending(relabel,'C2')==expected[0];checks+=1
 assert relabel['text']==DOCS[0]['text'];checks+=1
 assert relabel['review_scope']==DOCS[0]['review_scope'];checks+=1
 hypothetical=copy.deepcopy(DOCS[0]);hypothetical['review_scope'].append('fillers')
 assert pending(hypothetical,'C2')==['restarts'];checks+=1
 assert pending(DOCS[0],'C1')==[];checks+=1
 assert pending(DOCS[1],'C1')==[];checks+=1
 assert DOCS==before;checks+=1
 try: pending(DOCS[0],'unknown')
 except ValueError: checks+=1
 else: raise AssertionError('Unknown target accepted')
 return {'fixture':'SPEC-R32','fictional':True,'audioExists':False,'humanReviewPerformed':False,'conventions':CONVENTIONS,'documents':DOCS,'results':results,'relabelControl':{'pending':pending(relabel,'C2'),'textUnchanged':True,'scopeUnchanged':True},'hypotheticalScopeControl':{'pending':pending(hypothetical,'C2'),'notCompletedReview':True},'assertions':checks,'scope':'Authored set-difference recordkeeping exercise; not speech, source verification, research validity or review-quality testing.'}
if __name__=='__main__':print(json.dumps(run(),indent=2))
