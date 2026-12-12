import assert from 'node:assert/strict';
import {test} from 'node:test';
import {scenarios,generate,score} from './studio_fixture.mjs';
const {input,oracle}=generate();
const check=(x,i=0)=>score(JSON.stringify(x),scenarios[i]);
test('candidate inputs contain only the synthetic sources, not the rubric answers',()=>{
  assert.equal(input.length,3);
  assert.ok(input.every(c=>!('documentedDates' in c) && !('unresolved' in c)));
  assert.ok(input.every(c=>c.sources.every(s=>!('date' in s)&&!('type' in s))));
});
test('all three generated control results pass the existing validator',()=>{
  assert.deepEqual(oracle.map((r,i)=>check(r,i).eligible),[true,true,true]);
  assert.deepEqual(oracle.map(r=>[r.documentedDates,r.unresolved]),[
    [[],true],[['11 marzo'],false],[['11 marzo','13 marzo'],true]]);
});
test('single scenario output cannot be substituted for another',()=>{
  assert.equal(check(oracle[1],0).reason,'invalid-schema');
  assert.equal(check({...oracle[0],revision:'r2'}).reason,'scope');
});
test('rewriting a source quote or turning an allegation into a conclusion is rejected',()=>{
  const mutated=structuredClone(oracle[0]);
  mutated.evidence[0].quote='Consegna avvenuta il 12 marzo.';
  assert.equal(check(mutated).reason,'unverifiable-citation');
  assert.equal(check({...oracle[0],documentedDates:['10 marzo'],unresolved:false}).reason,'unfounded-conclusion');
});
test('missing evidence, irrelevant source and unsupported field are rejected',()=>{
  const o=oracle[0];
  assert.equal(check({...o,evidence:o.evidence.slice(0,1)}).reason,'missing-relevant-evidence');
  assert.equal(check({...o,evidence:[{...o.evidence[0],sourceId:'other-case'},o.evidence[1]]}).reason,
    'unknown-or-cross-project-source');
  assert.equal(check({...o,legalAdvice:'fictional'}).reason,'invalid-schema');
});
test('markdown fence and invalid JSON are not a successful machine output',()=>{
  assert.equal(score('~~~json\n{}\n~~~',scenarios[0]).reason,'invalid-output');
  assert.equal(score('{"caseId":',scenarios[0]).reason,'invalid-output');
});
