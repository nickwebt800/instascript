import json, math
def run():
    def clip(x): return max(-1,min(1,x))
    a=[0,.4,1.2,.4,0,-.4,-1.2,-.4]
    b=[0,.4,1.8,.4,0,-.4,-1.8,-.4]
    ca=list(map(clip,a)); cb=list(map(clip,b)); reduced=[x/2 for x in ca]
    checks={'different_sources':a!=b,'same_clipped_output':ca==cb,'positive_limit':ca[2]==1,'negative_limit':ca[6]==-1,'reduction_not_source_a':reduced!=a,'reduction_not_source_b':reduced!=b,'frames_preserved':len(reduced)==8,'bounded':all(abs(x)<=.5 for x in reduced),'linear_control':list(map(clip,[x/2 for x in a]))==[x/2 for x in a],'zero_control':clip(0)==0,'small_control':clip(.4)==.4,'finite':all(math.isfinite(x) for x in reduced)}
    assert all(checks.values()),checks
    return {'fixture':'CLIP-R35','scope':'Authored numeric arrays; no recording, listening review, repair software, browser component or ASR measurement','a':a,'b':b,'clipped_a':ca,'clipped_b':cb,'reduced':reduced,'pre_reduced_a':[x/2 for x in a],'assertions':len(checks),'checks':checks}
if __name__=='__main__':print(json.dumps(run(),indent=2))
