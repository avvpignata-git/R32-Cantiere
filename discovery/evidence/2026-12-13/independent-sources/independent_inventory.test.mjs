import assert from 'node:assert/strict';
import {test} from 'node:test';
import {analyst,validator} from './evidence_handoff_lab.mjs';

const project='synthetic-inventory';
const revision='r1';
const positive={id:'a',scope:project,revision,type:'direct-receipt',
  date:'11 marzo',origin:'fixture-a',text:'Ricevuta sintetica: avvenuta consegna l’11 marzo.'};
const contrary={...positive,id:'b',origin:'fixture-b',type:'negative-register',
  text:'Registro sintetico: nessuna consegna risulta l’11 marzo.'};
const selected={project,revision,sources:[positive]};
const independent={project,revision,sources:[positive,contrary]};
const artifact=x=>JSON.parse(JSON.stringify(analyst(x)));

test('selection shared by both roles does not reveal the omitted contrary register',()=>{
  const result=validator(artifact(selected),selected);
  assert.equal(result.status,'verified-fixture');
  assert.equal(result.unresolved,false);
});
test('same handoff against the independent inventory identifies the omission',()=>{
  assert.deepEqual(validator(artifact(selected),independent),{
    status:'not-verified',reason:'missing-relevant-evidence'});
});
test('full handoff leaves the conflict unresolved',()=>{
  const result=validator(artifact(independent),independent);
  assert.equal(result.status,'verified-fixture');
  assert.equal(result.unresolved,true);
  assert.deepEqual(result.disputedDates,['11 marzo']);
});
