import {test} from 'node:test';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {generate,score,counterScenario} from './studio_fixture.mjs';
import {preview,collect} from '../codex-wire/dual_wire.mjs';

const extended=generate({extended:true}), legacy=generate();
const input=extended.input.find(x=>x.caseId==='C1');
const scope={project:input.project,revision:input.revision};
const oracle=extended.oracle.find(x=>x.caseId==='C1');
const expected={caseId:'C1',...scope,evidence:[
 {sourceId:'local-register',kind:'documented',date:'11 marzo',quote:"Il registro interno indica che la consegna è stata registrata l'11 marzo."},
 {sourceId:'receiving-register',kind:'counter-observation',date:'11 marzo',quote:"Il registro del destinatario non riporta alcuna consegna l'11 marzo."}],
 documentedDates:['11 marzo'],unresolved:true,negativeObservations:['11 marzo'],disputedDates:['11 marzo']};
const layers=[
 ['studio','Usa solo i dati forniti.'],['role','Confronta registri.'],
 ['domain','Non decidere il merito.'],['project','Pratica inventata.'],
 ['question','Che cosa risulta sulla data?'],['sources',JSON.stringify(input)],
 ['assignment','Rendi citazioni e conflitto nel formato concordato.']
].map(([kind,text])=>({kind,text}));
const context=JSON.stringify({schema:'r33-lab-1',project:scope.project,layers});
const capsule={...scope,procedure:'prospetto-controprova-v2',context,nextStep:'Restituisci il prospetto JSON'};
const endpoints=[
 {protocol:'codex',model:'fixture_a',peer:'peer_a',session:'session_a',id:1},
 {protocol:'acp',model:'fixture_b',peer:'peer_b',session:'session_b',id:2}
];
const wire=(t,answer,complete=true)=>{
 const turnId='turn_a';
 if(t.protocol==='codex')return [
   {id:t.id,result:{turn:{id:turnId}}},
   {method:'item/completed',params:{threadId:t.session,turnId,item:{type:'agentMessage',text:answer}}},
   ...(complete?[{method:'turn/completed',params:{threadId:t.session,turn:{id:turnId,status:'completed'}}}]:[])
 ].map(x=>JSON.stringify(x));
 const split=Math.floor(answer.length/2);
 return [...[answer.slice(0,split),answer.slice(split)].map(text=>(
  {jsonrpc:'2.0',method:'session/update',params:{sessionId:t.session,update:{
   sessionUpdate:'agent_message_chunk',content:{type:'text',text},messageId:'reply_b'
  }}})),...(complete?[{jsonrpc:'2.0',id:t.id,result:{stopReason:'end_turn'}}]:[])].map(x=>JSON.stringify(x));
};
function via(t,value,opts={}){
 const answer=opts.raw??JSON.stringify(value);
 const outbound=opts.capsule??capsule;
 const job=preview(t,scope,outbound);
 const reply=collect(job,{...t,scope:opts.scope??scope,capsule:outbound},
   {peer:opts.peer??t.peer,lines:wire(t,answer,opts.complete)});
 return reply ? score(reply.text,counterScenario) : {eligible:false,reason:'transport'};
}
test('legacy inputs and controls stay unchanged; the fourth control matches a fixed oracle',()=>{
 assert.deepEqual(extended.input.slice(0,3),legacy.input);
 assert.deepEqual(extended.oracle.slice(0,3),legacy.oracle);
 assert.deepEqual(oracle,expected);
});
test('both routes receive the very same input with no test answers',()=>{
 const a=JSON.parse(preview(endpoints[0],scope,capsule).frame).params.input[0].text;
 const b=JSON.parse(preview(endpoints[1],scope,capsule).frame).params.prompt[0].text;
 assert.equal(a,b);
 assert.deepEqual(JSON.parse(JSON.parse(JSON.parse(a).context).layers[5].text),input);
 assert.doesNotMatch(a,/negativeObservations|disputedDates|counter-observation/);
});
test('complete responses pass the same verifier on both routes',()=>{
 for(const t of endpoints) assert.deepEqual(via(t,expected),{eligible:true,reason:null});
});
test('wire success never passes a client that omits the two new fields',()=>{
 const {negativeObservations,disputedDates,...old}=expected;
 for(const t of endpoints) assert.deepEqual(via(t,old),{eligible:false,reason:'invalid-schema'});
});
test('both routes reject a missing or foreign counter-observation',()=>{
 for(const t of endpoints){
  assert.equal(via(t,{...expected,evidence:expected.evidence.slice(0,1)}).reason,'missing-relevant-evidence');
  assert.equal(via(t,{...expected,evidence:[expected.evidence[0],{
   ...expected.evidence[1],sourceId:'other-register'
  }]}).reason,'unknown-or-cross-project-source');
 }
});
test('both routes reject hidden conflict or false certainty, even with exact quotes',()=>{
 for(const t of endpoints)for(const patch of [{disputedDates:[]},{unresolved:false},{negativeObservations:[]}]){
  assert.equal(via(t,{...expected,...patch}).reason,'unfounded-conclusion');
 }
});
test('late, incomplete and wrong-peer responses never reach grading',()=>{
 for(const t of endpoints)for(const opts of [{scope:{...scope,revision:'r3'}},{complete:false},{peer:'foreign_peer'}]){
  assert.equal(via(t,expected,opts).reason,'transport');
 }
});

test('both routes reject conflicting keys after accepting transport',()=>{
 const raw=JSON.stringify(expected).replace('"unresolved":true','"unresolved":false,"unresolved":true');
 for(const t of endpoints){
  assert.deepEqual(via(t,null,{raw}),{eligible:false,reason:'duplicate-json-key'});
 }
});

if(process.env.R33_COUNTER_PROJECTED){
 const rows=readFileSync(process.env.R33_COUNTER_PROJECTED,'utf8').trim().split('\n').map(l=>JSON.parse(l));
 const fixture=JSON.parse(readFileSync(process.env.R33_COUNTER_INPUT,'utf8'));
 const [full,boundary,short]=rows;
 const expectedSources=fixture.sources.filter(s=>s.scope===fixture.project&&s.revision===fixture.revision);
 const endPacket=row=>({...capsule,context:JSON.stringify(row.packet)});
 const rawPacket=mode=>readFileSync(process.env.R33_COUNTER_PROJECTED,'utf8')
  .trim().split('\n').find(l=>JSON.parse(l).mode===mode).split('"packet":')[1].slice(0,-1);
 test('real Rust bytes preserve all seven layers and current evidence at both budgets',()=>{
  assert.equal(rows.length,3);
  assert.deepEqual(rows.map(x=>x.mode),['full','boundary','short']);
  const kinds=['studio_rules','specialist_skills','practice_area_rules','project_overview',
    'issue','evidence_refs','current_task'];
  for(const row of [full,boundary]){
   assert.deepEqual(row.packet.layers.map(l=>l.kind),kinds);
   assert.deepEqual(row.packet.layers.map(l=>l.scope),['studio','studio','studio',...Array(4).fill(scope.project)]);
   assert.ok(row.packet.layers.every(l=>l.revision===scope.revision));
   const ctx=JSON.parse(row.packet.layers[5].text);
   assert.deepEqual(ctx,{...fixture,sources:expectedSources});
   assert.equal(rawPacket(row.mode),JSON.stringify(row.packet));
   assert.equal(row.notEligible,1);
   assert.doesNotMatch(rawPacket(row.mode),/foreign-extra|other-register|Materiale estraneo/);
  }
  assert.deepEqual(full.packet.sources.map(s=>s.id),['memo']);
  assert.deepEqual(boundary.packet.sources,[]);
  assert.equal(boundary.omitted,'memo');
  assert.equal(Buffer.byteLength(rawPacket('boundary')),boundary.mandatory);
  assert.equal(boundary.budget,boundary.mandatory);
 });
 test('actual issued context gives identical previews and grading on both simulated connections',()=>{
  for(const row of [full,boundary]){
   const outgoing=endPacket(row);
   const requestA=JSON.parse(preview(endpoints[0],scope,outgoing).frame).params.input[0].text;
   const requestB=JSON.parse(preview(endpoints[1],scope,outgoing).frame).params.prompt[0].text;
   assert.equal(requestA,requestB);
   assert.equal(JSON.parse(requestA).context,rawPacket(row.mode));
   for(const t of endpoints){
    assert.equal(via(t,expected,{capsule:outgoing}).eligible,true);
    assert.equal(via(t,{...expected,evidence:expected.evidence.slice(0,1)},{capsule:outgoing}).reason,
      'missing-relevant-evidence');
   }
  }
 });
 test('one byte below mandatory prevents creating either preview',()=>{
  function issue(row,connect){
   if(row.packet===null)return null;
   return connect(endPacket(row));
  }
  let entered=0;
  assert.equal(short.budget,short.mandatory-1);
  assert.equal(short.mandatory,boundary.mandatory);
  for(const t of endpoints) assert.equal(issue(short,outgoing=>{
   entered++;
   return preview(t,scope,outgoing);
  }),null);
  assert.equal(entered,0);
 });
}
