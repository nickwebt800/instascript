"""BYTE-R43: authored text only; no input files, network or recordings."""
import json
checks=[]
def check(name, condition):
    assert condition, name
    checks.append(name)
source='P-A: The caf\u00e9 closed.'
raw=source.encode('utf-8')
correct=raw.decode('utf-8','strict')
wrong=raw.decode('cp1252','strict')
check('declared UTF8 returns original',correct==source)
check('wrong strict codec completes with changed text',wrong!=source)
check('UTF8 accent bytes explicit',b'\xc3\xa9' in raw)
check('wrong character pair explicit','\u00c3\u00a9' in wrong)
check('wrong text has no replacement marker','\ufffd' not in wrong)
check('wrong codec roundtrip restores same bytes',wrong.encode('cp1252')==raw)
saved=wrong.encode('utf-8')
check('saving wrong text as UTF8 changes bytes',saved!=raw)
check('valid UTF8 can retain wrong characters',saved.decode('utf-8','strict')==wrong)
check('UTF8 save alone does not recover source',saved.decode('utf-8')!=source)
check('reverse exact known path recovers fixture',wrong.encode('cp1252').decode('utf-8')==source)
ascii_raw=b'P-B: The gate closed.'
check('ASCII control fits both codecs',ascii_raw.decode('utf-8')==ascii_raw.decode('cp1252'))
bad_a=b'P-C: \xff end.'
bad_b=b'P-C: \xfe end.'
for name,value in [('FF',bad_a),('FE',bad_b)]:
    try:value.decode('utf-8','strict')
    except UnicodeDecodeError:check(name+' strict rejects',True)
    else:raise AssertionError(name+' should fail')
replaced_a=bad_a.decode('utf-8','replace')
replaced_b=bad_b.decode('utf-8','replace')
check('different invalid bytes are distinct',bad_a!=bad_b)
check('replace maps distinct inputs to same string',replaced_a==replaced_b)
check('replace inserts marker','\ufffd' in replaced_a)
check('resaving replacement does not restore bytes',replaced_a.encode('utf-8')!=bad_a)
check('ignore drops invalid byte',bad_a.decode('utf-8','ignore')=='P-C:  end.')
check('ignore also collapses distinct inputs',bad_a.decode('utf-8','ignore')==bad_b.decode('utf-8','ignore'))
check('all authored labels preserved in wrong decode',wrong.startswith('P-A: '))
print(json.dumps(dict(fixture='BYTE-R43',scope='Authored text and codec component checks only; no transcript approval or encoding detector',assertions=len(checks),checks=checks,source=source,utf8_hex=raw.hex(),wrong_codec=wrong,wrong_utf8_hex=saved.hex(),replacement=replaced_a,invalid_hex=[bad_a.hex(),bad_b.hex()]),indent=2,ensure_ascii=True))
