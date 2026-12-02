import json, math

def average(channels):
    if not channels or len({len(c) for c in channels}) != 1:
        raise ValueError("Nonempty equal-length channels required")
    return [sum(frame)/len(channels) for frame in zip(*channels)]

def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))

def run():
    x=[0.0,0.5,1.0,0.5,0.0,-0.5,-1.0,-0.5]
    cases={"identical":[x,x],"opposite":[x,[-v for v in x]],"right_silent":[x,[0.0]*8],"partial_opposite":[x,[-0.5*v for v in x]],"mono":[x]}
    checks=[]
    def check(name,ok):
        if not ok: raise AssertionError(name)
        checks.append(name)
    result={}
    for name,c in cases.items():
        y=average(c)
        result[name]={"channels":c,"mean":y,"input_rms":[rms(a) for a in c],"mean_rms":rms(y)}
        check(name+" preserves frame count",len(y)==8)
        check(name+" finite output",all(math.isfinite(v) for v in y))
    check("identical unchanged",result["identical"]["mean"]==x)
    check("opposite exactly zero",all(v==0 for v in result["opposite"]["mean"]))
    check("silent right halves left",result["right_silent"]["mean"]==[v/2 for v in x])
    check("partial inverse quarters left",result["partial_opposite"]["mean"]==[v/4 for v in x])
    check("mono unchanged",result["mono"]["mean"]==x)
    check("opposite inputs nonzero",all(v>0 for v in result["opposite"]["input_rms"]))
    return {"fixture":"MIX-R34","scope":"Authored numeric samples only. No recording, speech, decoding, browser component execution, listening or ASR measurement.","cases":result,"assertions":len(checks),"passed":checks}
if __name__=="__main__":print(json.dumps(run(),indent=2))
