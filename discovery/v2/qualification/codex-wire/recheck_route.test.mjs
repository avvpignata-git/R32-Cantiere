import assert from 'node:assert/strict';
import {test} from 'node:test';
import {readFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {execute} from './restart_supervisor.mjs';
const a={project:'demo-a',revision:'v2'};
const context=readFileSync(process.env.R33_PACKET,'utf8').split('\n')[0];
const capsule={...a,procedure:'P2',nextStep:'Riscontra la citazione',context};
const state=()=>({scope:{...a},capsule:{...capsule}});
const A={protocol:'acp',model:'model_a',peer:'peer_a',session:'session_a',id:1,eligible:true,mode:'partial-exit'};
const B={protocol:'codex',model:'model_b',peer:'peer_b',session:'session_b',id:2,eligible:true,mode:'success'};
const expected={...a,text:'Riscontro completo, senza copia-incolla.'};
const events=r=>r.events.map(({peer,kind,checked})=>[peer,kind,checked]);
const active='cloud:20:25:available', reserve='desktop:20:23:available';
function lab(reportAt,{candidates=[A,B],bin=process.env.R33_QUOTA_GATE}={}){
  const checks=[];
  const eligibility=c=>{
    const route=c.peer==='peer_a'?'cloud':'desktop';
    const {now,reports}=reportAt(route);
    const child=spawnSync(bin,[route,String(now),...reports],{env:{},encoding:'utf8',timeout:1000,maxBuffer:256});
    let status=child.error||child.status!==0?'GateUnavailable':child.stdout.trim();
    checks.push([route,now,status]);
    return status==='Ready';
  };
  return {...execute({candidates,readCurrent:state,carriedReadOnly:true,recheckCandidate:eligibility}),checks};
}
test('available initially, fallback proof expires exactly at the boundary before dispatch',()=>{
  const r=lab(route=>({now:route==='cloud'?20:23,reports:[active,reserve]}));
  assert.deepEqual(r.checks,[['cloud',20,'Ready'],['desktop',23,'Stale']]);
  assert.deepEqual(events(r),[['peer_a','nonzero-exit',true]]);
  assert.equal(r.result,null);
});
test('fresh replacement on the correct profile allows the same complete task',()=>{
  const r=lab(route=>route==='cloud'?{now:20,reports:[active,reserve]}:
    {now:23,reports:[active,reserve,'desktop:22:28:available']});
  assert.deepEqual(r.checks,[['cloud',20,'Ready'],['desktop',23,'Ready']]);
  assert.deepEqual(events(r),[['peer_a','nonzero-exit',true],['peer_b','finished',true]]);
  assert.deepEqual(r.result,expected);
});
test('no account-plan guess, no metered fallback or evidence from a different profile or bucket',()=>{
  for(const [reports,reason] of [
    [[], 'Missing'],[['desktop:22:28:metered'],'Metered'],
    [['desktop:22:28:empty'],'NoQuota'],[['desktop:22:28:unverified'],'Unverified'],
    [['other-profile:22:28:available'],'Missing'],[['other-bucket:22:28:available'],'Missing'],
  ]){
    const r=lab(route=>route==='cloud'?{now:20,reports:[active]}:{now:23,reports});
    assert.deepEqual(r.checks,[['cloud',20,'Ready'],['desktop',23,reason]]);
    assert.equal(r.result,null);
    assert.deepEqual(events(r),[['peer_a','nonzero-exit',true]]);
  }
});
test('conflicting same-time or future evidence prevents starting the second process',()=>{
  for(const [reports,reason] of [
    [['desktop:22:28:available','desktop:22:28:empty'],'Conflicting'],
    [['desktop:24:28:available'],'FutureOrInvalid'],
  ]){
    const r=lab(route=>route==='cloud'?{now:20,reports:[active]}:{now:23,reports});
    assert.deepEqual(r.checks,[['cloud',20,'Ready'],['desktop',23,reason]]);
    assert.equal(r.result,null);
    assert.deepEqual(events(r),[['peer_a','nonzero-exit',true]]);
  }
});
test('failed verifier and its malformed input never start a connection',()=>{
  const t=()=>({now:20,reports:['bad']});
  const malformed=lab(t);
  const missing=lab(t,{bin:'/not-a-real-fixture-verifier'});
  for(const r of [malformed,missing]){
    assert.equal(r.result,null);assert.deepEqual(r.events,[]);
    assert.deepEqual(r.checks,[['cloud',20,'GateUnavailable'],['desktop',20,'GateUnavailable']]);
  }
});
test('only the primary is ever checked when it succeeds',()=>{
  const r=lab(()=>({now:20,reports:[active,reserve]}),{candidates:[{...A,mode:'success'},B]});
  assert.deepEqual(r.checks,[['cloud',20,'Ready']]);
  assert.deepEqual(events(r),[['peer_a','finished',true]]);
  assert.deepEqual(r.result,expected);
});
