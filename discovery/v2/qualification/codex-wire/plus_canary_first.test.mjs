import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {plusPreview,acceptsPreview} from './plus_canary_first.mjs';

const capsule=JSON.parse(readFileSync('mock-turn-capsule.json','utf8'));
const scope={project:'demo-a',revision:'v2'};

test('uses the exact synthetic Rust input, including a next step and one eligible source',()=>{
  const preview=plusPreview(scope,capsule);
  assert.ok(preview);
  assert.deepEqual(JSON.parse(preview.prompt.split('\n').at(-1)),capsule);
  assert.equal(preview.expected,'P2|Confronta la nota|OK');
  assert.equal(preview.prompt.includes('NON INOLTRARE'),false);
});
test('refuses other revisions and nonfixture context before preparing a prompt',()=>{
  assert.equal(plusPreview({...scope,revision:'v3'},capsule),null);
  assert.equal(plusPreview({...scope,project:'demo-b'},capsule),null);
  assert.equal(plusPreview(scope,{...capsule,context:'altro testo'}),null);
});
test('accepts only exact result on the original project and revision',()=>{
  const preview=plusPreview(scope,capsule);
  assert.equal(acceptsPreview(preview,scope,preview.expected),true);
  assert.equal(acceptsPreview(preview,scope,'extra '+preview.expected),false);
  assert.equal(acceptsPreview(preview,{...scope,revision:'v3'},preview.expected),false);
});
