'use strict';
// Authored fictional COPY-R29. No file reads, network requests or deletions.
const assert = require('node:assert/strict');
const source = {id:'T1',version:'V1',passage:'P2'};
const marker = 'The evening desk opens on Fridays.';
const current = {id:'T1',version:'V2',text:'[passage omitted in this practice version]'};
const copies = [
 {id:'Q1',text:marker,parent:{...source},status:'pending'},
 {id:'S1',text:'Friday evening access is available.',parent:{artifact:'Q1'},status:'pending'},
 {id:'D1',text:'Weekly evening availability',parent:{artifact:'S1'},status:'pending'},
 {id:'Q2',text:'I used the morning service.',parent:{id:'T1',version:'V1',passage:'P3'},status:'pending'},
 {id:'U1',text:'Friday opening',parent:null,status:'pending'},
 {id:'X1',text:marker,parent:{id:'UNRELATED',version:'V1',passage:'P1'},status:'pending'}
];
function inventory(records,target) {
 const ids=records.map(r=>r.id);
 if(new Set(ids).size!==ids.length) throw Error('duplicate artifact ID');
 const byId=new Map(records.map(r=>[r.id,r]));
 function trace(id,path=new Set()) {
  if(path.has(id)) return 'unknown';
  const row=byId.get(id); if(!row || !row.parent) return 'unknown';
  const next=new Set(path);next.add(id);
  if(row.parent.artifact) return trace(row.parent.artifact,next);
  const p=row.parent;
  if(!p.id || !p.version || !p.passage) return 'unknown';
  return p.id===target.id && p.version===target.version && p.passage===target.passage ? 'descendant' : 'other-supplied-source';
 }
 return records.map(r=>({id:r.id,relationship:trace(r.id),inspection:r.status}));
}
const rows=inventory(copies,source);
const descendants=rows.filter(r=>r.relationship==='descendant').map(r=>r.id);
const unknown=rows.filter(r=>r.relationship==='unknown').map(r=>r.id);
const literal=copies.filter(r=>r.text.includes(marker)).map(r=>r.id);
let assertions=0;function check(fn){fn();assertions++;}
check(()=>assert.deepEqual(descendants,['Q1','S1','D1']));
check(()=>assert.deepEqual(literal,['Q1','X1']));
check(()=>assert.equal(current.text.includes(marker),false));
check(()=>assert.equal(copies[0].text,marker));
check(()=>assert.equal(copies[1].text.includes(marker),false));
check(()=>assert.equal(copies[2].text.includes(marker),false));
check(()=>assert.deepEqual(unknown,['U1']));
check(()=>assert.equal(rows.find(r=>r.id==='Q2').relationship,'other-supplied-source'));
check(()=>assert.equal(rows.find(r=>r.id==='X1').relationship,'other-supplied-source'));
check(()=>assert.ok(rows.every(r=>r.inspection==='pending')));
check(()=>assert.equal(inventory([{id:'orphan',parent:{artifact:'missing'}}],source)[0].relationship,'unknown'));
check(()=>assert.ok(inventory([{id:'a',parent:{artifact:'b'}},{id:'b',parent:{artifact:'a'}}],source).every(r=>r.relationship==='unknown')));
check(()=>assert.equal(inventory([{id:'bad',parent:{id:'T1',version:'V1'}}],source)[0].relationship,'unknown'));
check(()=>assert.throws(()=>inventory([copies[0],copies[0]],source),/duplicate/));
check(()=>assert.equal(inventory([{id:'v2',parent:{id:'T1',version:'V2',passage:'P2'}}],source)[0].relationship,'other-supplied-source'));
check(()=>assert.deepEqual(inventory([...copies].reverse(),source).filter(r=>r.relationship==='descendant').map(r=>r.id).sort(),[...descendants].sort()));
console.log(JSON.stringify({fictional:true,practice:'COPY-R29',scope:'embedded objects and explicitly supplied provenance only; no filesystem discovery or deletion',source,marker,current,copies,rows,descendants,unknown,literal,assertions,allActionDecisions:'pending'},null,2));
