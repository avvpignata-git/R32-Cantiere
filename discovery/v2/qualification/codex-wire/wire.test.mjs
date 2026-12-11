import {test} from 'node:test';
import assert from 'node:assert/strict';
import {makeTurn, readTurn} from './wire.mjs';
const scope = {project:'demo-a', revision:'v2'};
const capsule = {...scope, procedure:'Rileggi il testo letterale.', context:'La nota dice «È qui».', nextStep:'Indica il prossimo confronto.'};
const request = makeTurn(scope, capsule, 't_a', 2);
const row = x => JSON.stringify(x);
const reply = row({id:2,result:{turn:{id:'turn_a'}}});
const event = (method, p, threadId = 't_a') => row({method,params:{threadId,...p}});
const delta = event('item/agentMessage/delta',{turnId:'turn_a',delta:'testo parziale'});
const answer = event('item/completed',{turnId:'turn_a',item:{type:'agentMessage',text:'È qui.'}});
const end = event('turn/completed',{turn:{id:'turn_a',status:'completed'}});
const read = (lines, current = scope) => readTurn(request,lines,scope,current);
test('input carries context, procedure and next step unchanged',()=>{
  assert.equal(request.method,'turn/start');
  assert.equal(request.params.input.length,1);
  assert.deepEqual(JSON.parse(request.params.input[0].text),capsule);
});
test('wrong project, stale revision, extra fields or oversized input create no request',()=>{
  for (const c of [{...capsule,project:'demo-b'},{...capsule,revision:'v1'},
      {...capsule, unrelated:'data'},{...capsule,context:'é'.repeat(2049)}])
    assert.equal(makeTurn(scope,c,'t_a',2),null);
});
test('only completed matching response is returned; never the delta',()=>{
  assert.deepEqual(read([reply,delta,answer,end]),{...scope,turnId:'turn_a',text:'È qui.'});
  for (const x of [[reply,delta],[reply,answer],[reply,delta,end],[reply,answer,answer,end]])
    assert.equal(read(x),null);
});
test('foreign provider thread or turn, or changed R33 state, cannot attach',()=>{
  const foreign = event('item/completed',{turnId:'turn_a',item:{type:'agentMessage',text:'wrong'}},'t_b');
  const stale = event('turn/completed',{turn:{id:'turn_b',status:'completed'}});
  for(const x of [[reply,foreign,end],[reply,answer,stale]]) assert.equal(read(x),null);
  assert.equal(read([reply,answer,end],{...scope,revision:'v3'}),null);
});
test('failure, interruption, approval or command item do not become a result',()=>{
  for (const status of ['failed','interrupted'])
    assert.equal(read([reply,answer,event('turn/completed',{turn:{id:'turn_a',status}})]),null);
  assert.equal(read([reply,row({id:4,method:'item/commandExecution/requestApproval'}),answer,end]),null);
  assert.equal(read([reply,event('item/started',{turnId:'turn_a',item:{type:'commandExecution'}}),answer,end]),null);
});
test('bad framing, mismatched request ID and data after completion are refused',()=>{
  for(const x of [[reply,'{',answer,end],[reply+'\n'+answer,end],
                  [row({id:3,result:{turn:{id:'turn_a'}}}),answer,end],[reply,answer,end,delta]])
    assert.equal(read(x),null);
});
