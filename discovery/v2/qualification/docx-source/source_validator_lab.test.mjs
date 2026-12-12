import assert from 'node:assert/strict';
import {test} from 'node:test';
import {createHash} from 'node:crypto';
import {mkdtempSync,writeFileSync,rmSync,readFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {select,examine} from './source_validator_lab.mjs';
const sha=raw=>createHash('sha256').update(raw,'utf8').digest('hex');
const current='2026-01-03T00:00:00.000Z';
const source1={key:'lab-citations',revision:'r2',use:'current',body:'Nome, revisione, estratto e posizione della fonte fittizia.'};
const source2={key:'lab-review',revision:'r4',use:'current',body:'Non convalidare anche solo un elemento non verificato.'};
const record=s=>({key:s.key,revision:s.revision,use:s.use,digest:sha(s.body),effective:'2026-01-02T00:00:00.000Z'});
const input={role:'source-validator',manifest:[record(source1),record(source2)],loaded:[source1,source2],asOf:current};
const text='quindici giorni';
const expected={project:'demo-a',revision:'r1',source:{document:'fixture-word',origin:'note/0',
  archive_sha256:sha('fixture only'),start:0,end:Buffer.byteLength(text),literal:text}};
const correct={...expected,kind:'quote'};
function trial(candidate,fixture=input){
  const folder=mkdtempSync(join(tmpdir(),'r33-validator-'));
  const path=join(folder,'reply.json');
  try{
    if(candidate!==null)writeFileSync(path,JSON.stringify(candidate),{mode:0o600});
    const result=examine(fixture,{path,expected});
    if(candidate!==null) assert.equal(readFileSync(path,'utf8'),JSON.stringify(candidate));
    return result;
  }finally{rmSync(folder,{recursive:true,force:true});}
}
test('expected current synthetic sources and exact citation pass with reference identities',()=>{
  const result=trial(correct);
  assert.equal(result.status,'verified-fixture');
  assert.deepEqual(result.references.map(r=>[r.key,r.revision]),[['lab-citations','r2'],['lab-review','r4']]);
  assert.ok(result.references.every(r=>!('body' in r)));
});
test('wrong role is refused even when the answer is exact',()=>{
  assert.equal(trial(correct,{...input,role:'writer'}).reason,'wrong-role');
});
test('missing, foreign-only, or duplicated sources are not substituted',()=>{
  for(const loaded of [[source1],[source1,{...source2,key:'other-project'}],
                       [source1,source2,{...source2}]]){
    assert.equal(select({...input,loaded}).reason,'missing-or-ambiguous-source');
  }
});
test('stale or draft source is not equivalent to current',()=>{
  for(const loaded of [[source1,{...source2,revision:'r3'}],[source1,{...source2,use:'draft'}]]){
    assert.equal(trial(correct,{...input,loaded}).reason,'not-current-source');
  }
});
test('same id and revision do not validate changed bytes',()=>{
  assert.equal(trial(correct,{...input,loaded:[source1,{...source2,body:'modificato'}]}).reason,
    'not-current-source');
});
test('cannot use a future-dated pinned source',()=>{
  assert.equal(trial(correct,{...input,asOf:'2026-01-01T00:00:00.000Z'}).reason,'not-current-source');
  assert.equal(trial(correct,{...input,asOf:'2026-02-31T00:00:00.000Z'}).reason,'invalid-input');
});
test('valid method cannot compensate equal words from wrong source or no artifact',()=>{
  const wrong=trial({...correct,source:{...correct.source,origin:'body/0'}});
  assert.equal(wrong.status,'not-verified');
  assert.equal(wrong.gates.verbatim,true);
  assert.equal(wrong.gates.exactSource,false);
  assert.equal(trial(null).gates.deliverable,false);
});
