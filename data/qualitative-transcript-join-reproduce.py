"""JOIN-R50: authored fiction. No files, network, interviews or QDA imports."""
import json,sqlite3,sys
db=sqlite3.connect(':memory:');db.row_factory=sqlite3.Row
db.executescript('''
CREATE TABLE passages(case_ref TEXT, version TEXT, passage TEXT, words TEXT);
CREATE TABLE codes(code_id TEXT, case_ref TEXT, version TEXT, passage TEXT, label TEXT);
INSERT INTO passages VALUES ('F01','V1','T01','The signs were small.'),('F01','V2','T01','The signs were small.');
INSERT INTO codes VALUES ('C1','F01','V2','T01','navigation'),('C2','F01','V2','T01','accessibility');
''')
checks=[]
def check(name,condition):
    if not condition: raise AssertionError(name)
    checks.append(name)
def rows(sql):return [dict(r) for r in db.execute(sql)]
columns='c.code_id,p.case_ref,p.version AS source_version,c.version AS coding_version,p.passage,p.words,c.label'
loose='SELECT '+columns+' FROM codes c JOIN passages p ON c.case_ref=p.case_ref AND c.passage=p.passage ORDER BY c.code_id,p.version'
exact=loose.replace('ORDER BY','AND c.version=p.version ORDER BY')
a=rows(loose); b=rows(exact)
check('two source-version records',db.execute('SELECT count(*) FROM passages').fetchone()[0]==2)
check('two coding records',db.execute('SELECT count(*) FROM codes').fetchone()[0]==2)
check('loose join returns four rows',len(a)==4)
check('each code has two loose matches',all(sum(r['code_id']==c for r in a)==2 for c in ['C1','C2']))
check('two loose matches have wrong version',sum(r['source_version']!=r['coding_version'] for r in a)==2)
check('exact join returns two code attachments',len(b)==2)
check('both coding IDs survive',{r['code_id'] for r in b}=={'C1','C2'})
check('exact version matches',all(r['source_version']==r['coding_version']=='V2' for r in b))
check('one source passage behind exact attachments',len({(r['case_ref'],r['source_version'],r['passage']) for r in b})==1)
check('text-only distinct loses a code attachment',len({r['words'] for r in b})==1 and len(b)==2)
def resolve(case,version,passage):
    if not all(isinstance(x,str) and x for x in [case,version,passage]):raise ValueError('Incomplete source key')
    found=[dict(r) for r in db.execute('SELECT * FROM passages WHERE case_ref=? AND version=? AND passage=?',(case,version,passage))]
    if len(found)!=1:raise ValueError('Expected exactly one source record')
    return found[0]
check('declared complete key resolves',resolve('F01','V2','T01')['words']=='The signs were small.')
for name,args in [('missing version',('F01','','T01')),('unknown version',('F01','V9','T01'))]:
    try:resolve(*args)
    except ValueError:check(name+' refused',True)
    else:raise AssertionError(name)
db.execute("INSERT INTO passages SELECT * FROM passages WHERE version='V2'")
try:resolve('F01','V2','T01')
except ValueError:check('duplicate full key refused',True)
else:raise AssertionError('duplicate full key')
out=dict(exercise='JOIN-R50',fiction=True,python=sys.version.split()[0],sqlite=sqlite3.sqlite_version,loose_query=loose,exact_query=exact,loose_rows=a,exact_rows=b,assertions=len(checks),checks=checks,limits='Constructed SQLite join only; not a study finding, listening check or application import.')
print(json.dumps(out,indent=2));db.close()
