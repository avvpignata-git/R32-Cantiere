import assert from 'node:assert/strict';
import {test} from 'node:test';
import {readFileSync} from 'node:fs';
import {execute} from './restart_supervisor.mjs';
const a={project:'demo-a',revision:'v2'};
const context=readFileSync(process.env.R33_PACKET,'utf8').split('\n')[0];
const capsule={...a,procedure:'P2',nextStep:'Riscontra la citazione',context};
const state=()=>({scope:{...a},capsule:{...capsule}});
const A={protocol:'acp',model:'model_a',peer:'peer_a',session:'session_a',id:1,eligible:true,mode:'partial-exit'};
const B={protocol:'codex',model:'model_b',peer:'peer_b',session:'session_b',id:2,eligible:true,mode:'success'};
const expected={...a,text:'Riscontro completo, senza copia-incolla.'};
const run=(opts={})=>execute({candidates:[A,B],readCurrent:state,carriedReadOnly:true,...opts});
const kinds=r=>r.events.map(x=>[x.peer,x.kind,x.checked]);

test('partial output and real nonzero child exit: another child checks identical task',()=>{
  const r=run();assert.deepEqual(r.result,expected);
  assert.deepEqual(kinds(r),[['peer_a','nonzero-exit',true],['peer_b','finished',true]]);
});
test('timeout terminates the first child before another peer accepts the task',()=>{
  const r=run({candidates:[{...A,mode:'partial-timeout'},B]});
  assert.deepEqual(r.result,expected);
  assert.deepEqual(kinds(r),[['peer_a','timeout',true],['peer_b','finished',true]]);
});
test('a normal exit with partial transport data is not a result',()=>{
  const r=run({candidates:[{...A,mode:'invalid-completion'},B]});
  assert.deepEqual(r.result,expected);
  assert.deepEqual(kinds(r),[['peer_a','incomplete-or-invalid',true],['peer_b','finished',true]]);
});
test('exit with a buffered final answer is still abnormal',()=>{
  const r=run({candidates:[{...A,mode:'exit-after-complete'},B]});
  assert.deepEqual(r.result,expected);
  assert.deepEqual(kinds(r),[['peer_a','nonzero-exit',true],['peer_b','finished',true]]);
});
test('ineligible second route is never started',()=>{
  const r=run({candidates:[A,{...B,eligible:false}]});
  assert.equal(r.result,null);
  assert.equal(r.reason,'no-complete-result');
  assert.deepEqual(kinds(r),[['peer_a','nonzero-exit',true]]);
});
test('same revision but altered task bytes after first worker blocks any fallback',()=>{
  let reads=0;
  const r=run({readCurrent:()=>{
    const s=state(); if(++reads>=3) s.capsule.nextStep='Incarico cambiato'; return s;
  }});
  assert.equal(r.result,null);assert.equal(r.reason,'context-changed');
  assert.deepEqual(kinds(r),[['peer_a','nonzero-exit',true]]);
});
test('source scope changes after a complete second result: no answer returned',()=>{
  let reads=0;
  const r=run({readCurrent:()=>{
    const s=state(); if(++reads>=5) {s.scope.revision='v3';s.capsule.revision='v3';} return s;
  }});
  assert.equal(r.result,null);assert.equal(r.reason,'context-changed');
  assert.deepEqual(kinds(r),[['peer_a','nonzero-exit',true],['peer_b','finished',true]]);
});
test('uncertain side effects stop retry; successful primary also leaves second unused',()=>{
  const fail=run({carriedReadOnly:false});
  assert.equal(fail.reason,'retry-not-safe');assert.equal(fail.result,null);
  assert.deepEqual(kinds(fail),[['peer_a','nonzero-exit',true]]);
  const ok=run({candidates:[{...A,mode:'success'},B]});
  assert.deepEqual(ok.result,expected);
  assert.deepEqual(kinds(ok),[['peer_a','finished',true]]);
});
test('incorrect task is rejected by both protocol peers, with no complete result',()=>{
  const r=run({readCurrent:()=>{const s=state();s.capsule.procedure='P99';return s;}});
  assert.equal(r.result,null);assert.equal(r.reason,'no-complete-result');
  assert.deepEqual(kinds(r),[['peer_a','nonzero-exit',false],['peer_b','nonzero-exit',false]]);
});
