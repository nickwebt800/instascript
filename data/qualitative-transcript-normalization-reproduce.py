"""Authored fictional Unicode offset experiment; no study input or network."""
import unicodedata as u
import json,sys,hashlib

def run():
    source='P-A: Cafe\u0301 opens. The door stays shut.'
    derived=u.normalize('NFC',source)
    quote='The door stays shut.'
    start=source.index(quote);end=start+len(quote)
    newstart=derived.index(quote);newend=newstart+len(quote)
    repeated=source+' '+quote
    normalized_repeated=u.normalize('NFC',repeated)
    matches=[i for i in range(len(normalized_repeated)) if normalized_repeated.startswith(quote,i)]
    checks={
      'source_quote':source[start:end]==quote,
      'different_sequences':source!=derived,
      'canonical_equivalence':u.normalize('NFC',source)==u.normalize('NFC',derived),
      'one_fewer_code_point':len(source)==len(derived)+1,
      'stale_span_fails':derived[start:end]!=quote,
      'new_span_matches':derived[newstart:newend]==quote,
      'offset_moves_one':start==newstart+1 and end==newend+1,
      'NFC_idempotent':u.normalize('NFC',derived)==derived,
      'original_unchanged':source=='P-A: Cafe\u0301 opens. The door stays shut.',
      'NFD_restores_this_fixture':u.normalize('NFD',derived)==source,
      'utf8_both_strict_roundtrip':all(s.encode('utf-8').decode('utf-8')==s for s in [source,derived]),
      'utf8_hashes_differ':hashlib.sha256(source.encode()).hexdigest()!=hashlib.sha256(derived.encode()).hexdigest(),
      'repeated_quote_ambiguous':len(matches)==2,
      'ascii_control_unchanged':u.normalize('NFC','P-A: The door stays shut.')=='P-A: The door stays shut.',
      'normalization_not_accent_removal':u.normalize('NFC','cafe')!=u.normalize('NFC','caf\u00e9'),
      'normalization_not_typographic_folding':u.normalize('NFC',"can't")!=u.normalize('NFC','can\u2019t'),
    }
    assert all(checks.values()),checks
    return dict(fixture='NORM-R47',scope='Authored fictional Python string operations; no audio/QDA import or font-rendering trial',python=sys.version.split()[0],unicodeDatabase=u.unidata_version,unit='zero-based Unicode code points; end-exclusive',source=source,derived=derived,sourceCodePoints=[f'U+{ord(c):04X}' for c in source],derivedCodePoints=[f'U+{ord(c):04X}' for c in derived],quote=quote,oldSpan=[start,end],newSpan=[newstart,newend],staleSelection=derived[start:end],repeatedMatches=matches,assertions=len(checks),checks=checks)
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=True,indent=2))
