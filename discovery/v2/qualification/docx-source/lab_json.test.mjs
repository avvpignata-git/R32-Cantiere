import {test} from 'node:test';
import assert from 'node:assert/strict';
import {parseLabResponse,maxResponseBytes} from './lab_json.mjs';
import {score,generate,counterScenario} from './studio_fixture.mjs';

test('duplicated keys are rejected regardless of apparent agreement',()=>{
 for(const raw of ['{"a":1,"a":2}','{"a":1,"a":1}', '{"constructor":0,"constructor":1}']){
  assert.equal(parseLabResponse(raw).reason,'duplicate-json-key');
 }
});
test('equivalent escapes for keys compare by decoded string including astral Unicode',()=>{
 for(const raw of [
  '{"unresolved":false,"\\u0075nresolved":true}',
  '{"x":[{"😀":1,"\\ud83d\\ude00":2}]}',
  '{"a\\/b":1,"a/b":2}'
 ])assert.equal(parseLabResponse(raw).reason,'duplicate-json-key');
});
test('syntax-like text, strings with escapes and sibling key reuse are accepted',()=>{
 const value=[{'x':'{"x":0,"x":1}', 'q"':874},{x:'slash\\ and quote"','q"':null}];
 assert.deepEqual(parseLabResponse(JSON.stringify(value)),{value});
});
test('different spellings stay distinct absent JSON equivalence',()=>{
 const raw='{"é":2,"e\\u0301":3}';
 assert.deepEqual(parseLabResponse(raw).value,{'é':2,'é':3});
});
test('invalid grammar is not accepted by the extra check',()=>{
 for(const raw of ['{"x":0,}', '{"x":"\\uZZZZ"}', '{"x":01}', '[0] [1]',
  '{"x":false', '\ufeff{"x":false}', 'not JSON','{a:1}'])
  assert.equal(parseLabResponse(raw).reason,'invalid-output');
});
test('depth and UTF-8 bytes have explicit inclusive boundaries',()=>{
 const pad=n=>'['.repeat(n)+'0'+']'.repeat(n);
 assert.equal(parseLabResponse(pad(32)).reason,undefined);
 assert.equal(parseLabResponse(pad(33)).reason,'output-depth');
 const at='"'+'é'.repeat((maxResponseBytes-2)/2)+'"';
 assert.equal(parseLabResponse(at).reason,undefined);
 assert.equal(parseLabResponse(at+' ').reason,'invalid-output');
});
test('duplicate nested citation kind does not reach semantic grading',()=>{
 const raw=JSON.stringify(generate({extended:true}).oracle.at(-1))
   .replace('"kind":"counter-observation"','"kind":"documented","kind":"counter-observation"');
 assert.deepEqual(score(raw,counterScenario),{eligible:false,reason:'duplicate-json-key'});
});
test('valid JSON returns exactly the native result across representative serialization shapes',()=>{
 const values=[null,false,1e-8,'[a "b"]',{a:[],b:{},c:{'a:b':'"}'}}];
 for(let i=0;i<80;i++) {
   values.push({['a'+i]:[{a:i},{a:[i, {nested:'{ "a":'+i+', "a":0 }'}]}]});
 }
 for(const v of values)assert.deepEqual(parseLabResponse(JSON.stringify(v,null,2)),{value:v});
});
