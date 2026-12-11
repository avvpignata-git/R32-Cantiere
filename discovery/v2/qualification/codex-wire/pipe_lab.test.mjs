import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runLab} from './pipe_lab.mjs';
const capsule = JSON.parse(readFileSync('capsule.json','utf8'));
const expected = {project:'demo-a',revision:'v2'};
test('Rust output flows over a pipe to the fixture and back as the complete matching answer',()=>{
  const metrics={writes:0};
  assert.deepEqual(runLab(capsule,expected,()=>expected,metrics),{
    ...expected,turnId:'fixture_turn',text:'È qui. Prossimo passo: confronta la nota.'
  });
  assert.equal(metrics.writes,1);
  assert.equal(metrics.receivedFrames,4);
  const sent = JSON.parse(JSON.parse(metrics.sent).params.input[0].text);
  assert.deepEqual(sent,capsule);
  assert.equal(metrics.sent.includes('NON INOLTRARE'),false);
});
test('wrong project and revision cause no writes or child execution',()=>{
  for (const scope of [{...expected,project:'demo-b'},{...expected,revision:'v1'}]) {
    const metrics={writes:0};
    assert.equal(runLab(capsule,scope,()=>assert.fail('read current scope'),metrics),null);
    assert.deepEqual(metrics,{writes:0});
  }
});
test('a later revision cannot use the previous response',()=>{
  const metrics={writes:0};
  assert.equal(runLab(capsule,expected,()=>({...expected,revision:'v3'}),metrics),null);
  assert.equal(metrics.writes,1);
  assert.equal(metrics.receivedFrames,4);
});
