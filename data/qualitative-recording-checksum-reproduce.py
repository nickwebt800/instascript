"""HASH-R38: synthetic in-memory PCM WAV exercise; no files or network read."""
import io, wave, struct, hashlib, json
def wav(samples, rate=8000):
    out=io.BytesIO()
    with wave.open(out,'wb') as w:
        w.setparams((1,2,rate,0,'NONE','not compressed'))
        w.writeframes(struct.pack('<'+'h'*len(samples),*samples))
    return out.getvalue()
def unpack(data):
    with wave.open(io.BytesIO(data),'rb') as w:
        params=[w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes()]
        return params,w.readframes(w.getnframes())
def digest(data): return hashlib.sha256(data).hexdigest()
samples=[0,1000,-1000,0]*2000
a=wav(samples)
# Insert a valid even-length RIFF JUNK chunk; update the declared RIFF size.
junk=b'JUNK'+struct.pack('<I',4)+b'R38!'
tagged=a[:4]+struct.pack('<I',len(a)+len(junk)-8)+a[8:36]+junk+a[36:]
changed=list(samples);changed[4000]=2000
files={'base':a,'exact_copy':bytes(bytearray(a)),'junk_chunk':tagged,
       'one_sample_changed':wav(changed),'rate_label_changed':wav(samples,16000)}
rows={}
for name,data in files.items():
    params,frames=unpack(data)
    rows[name]={'file_bytes':len(data),'file_sha256':digest(data),'pcm_sha256':digest(frames),
                'parameters':params,'duration_seconds':params[3]/params[2],
                'file_bytes_equal_base':data==a,'pcm_bytes_equal_base':frames==unpack(a)[1],
                'parameters_equal_base':params==unpack(a)[0],
                'listening_review':'not performed','speech_equivalence':'not assessed'}
tests=[len(samples)==8000,len(a)==16044,len(tagged)==16056,
       files['exact_copy']==a,rows['exact_copy']['file_sha256']==rows['base']['file_sha256'],
       tagged!=a,rows['junk_chunk']['file_sha256']!=rows['base']['file_sha256'],
       rows['junk_chunk']['pcm_bytes_equal_base'],rows['junk_chunk']['parameters_equal_base'],
       rows['junk_chunk']['duration_seconds']==1,
       not rows['one_sample_changed']['pcm_bytes_equal_base'],rows['one_sample_changed']['parameters_equal_base'],
       rows['one_sample_changed']['duration_seconds']==1,
       rows['rate_label_changed']['pcm_bytes_equal_base'],not rows['rate_label_changed']['parameters_equal_base'],
       rows['rate_label_changed']['duration_seconds']==0.5,
       rows['rate_label_changed']['file_sha256']!=rows['base']['file_sha256'],
       all(x['speech_equivalence']=='not assessed' for x in rows.values()),
       all(x['listening_review']=='not performed' for x in rows.values()),
       all(len(x['file_sha256'])==64 for x in rows.values())]
assert all(tests)
print(json.dumps({'exercise':'HASH-R38','scope':'Synthetic non-speech PCM; Python wave parser, not browser playback or ASR',
                  'assertions':len(tests),'rows':rows},indent=2))
