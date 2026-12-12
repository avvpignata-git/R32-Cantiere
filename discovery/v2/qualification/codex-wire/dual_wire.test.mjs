import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import {preview,collect} from './dual_wire.mjs';
const bundle=readFileSync(process.env.R33_PACKET,'utf8').split('\n')[0];
const a={project:'demo-a',revision:'v2'};
const capsule={...a,procedure:'P2',nextStep:'Riscontra la citazione',context:bundle};
const answer='Riscontro: «quindici giorni».';
const A={protocol:'codex',model:'modelo_a',peer:'peer_codex',session:'fixture_codex',id:1};
const B={protocol:'acp',model:'modelo_b',peer:'peer_acp',session:'fixture_acp',id:2};
const request=(t,x=capsule)=>preview(t,a,x);
const now=(t,x=capsule)=>({...t,scope:a,capsule:x});
const enc=xs=>xs.map(x=>JSON.stringify(x));
const chunk=(text, overrides={})=>({jsonrpc:'2.0',method:'session/update',params:{
  sessionId:B.session,update:{sessionUpdate:'agent_message_chunk',content:{type:'text',text}},...overrides,
}});
const finish=(stopReason='end_turn',id=B.id)=>({jsonrpc:'2.0',id,result:{stopReason}});
const cr=(threadId=A.session)=>enc([
  {id:A.id,result:{turn:{id:'fixture_turn'}}},
  {method:'item/completed',params:{threadId,turnId:'fixture_turn',item:{type:'agentMessage',text:answer}}},
  {method:'turn/completed',params:{threadId,turn:{id:'fixture_turn',status:'completed'}}},
]);
const ar=(...o)=>enc(o.length?o:[chunk('Riscontro: '),chunk('«quindici giorni».'),finish()]);
const accept=(p,t,lines,x=capsule)=>collect(p,now(t,x),{peer:t.peer,lines});

test('same projected context and final receipt in two different wire lifecycles',()=>{
 const x=request(A),y=request(B);
 const ca=JSON.parse(x.frame),acp=JSON.parse(y.frame);
 assert.equal(ca.method,'turn/start'); assert.equal(acp.method,'session/prompt');
 assert.equal(ca.params.input[0].text,acp.params.prompt[0].text);
 assert.equal(JSON.parse(acp.params.prompt[0].text).context,bundle);
 assert.deepEqual(accept(x,A,cr()),{...a,text:answer});
 assert.deepEqual(accept(y,B,ar()),{...a,text:answer});
});
test('switches model with the same project data but rejects the old receipt',()=>{
 const x=request(A),y=request(B);
 assert.equal(collect(x,now(B),{peer:A.peer,lines:cr()}),null);
 assert.equal(accept(x,{...A,model:'other_model'},cr()),null);
 assert.equal(collect(y,now(B),{peer:A.peer,lines:ar()}),null);
 assert.equal(accept(y,B,ar()).text,answer);
 assert.equal(collect(y,{...now(B),scope:{...a,revision:'v3'}},{peer:B.peer,lines:ar()}),null);
});
test('same revision but altered projected bytes cannot reuse in-flight work',()=>{
 const altered=JSON.parse(bundle);altered.layers[0].text+=' cambiate';
 const newCapsule={...capsule,context:JSON.stringify(altered)};
 for(const [t,lines] of [[A,cr()],[B,ar()]]){
   assert.equal(accept(request(t),t,lines,newCapsule),null);
 }
 const foreign=JSON.parse(bundle);foreign.project='demo-b';
 assert.equal(request(B,{...capsule,context:JSON.stringify(foreign)}),null);
});
test('wrong session or request is refused, whatever the text',()=>{
 const x=request(A), y=request(B);
 assert.equal(accept(x,A,cr('other_session')),null);
 assert.equal(accept(y,B,ar(chunk(answer,{sessionId:'other_session'}),finish())),null);
 assert.equal(accept(y,B,ar(chunk(answer),finish('end_turn',3))),null);
});
test('only an allowed text-only, completed ACP turn becomes a receipt',()=>{
 const p=request(B);
 for (const lines of [
   ar(chunk(answer)),ar(chunk(answer),finish('cancelled')),
   ar(chunk(answer),finish('max_tokens')),ar(finish()),
   ar(chunk(answer),finish(),chunk('late')),
   ar(chunk(answer,{update:{sessionUpdate:'tool_call'}}),finish()),
   ar(chunk('x'.repeat(4097)),finish()),
   ar(chunk(answer),{...finish(),error:{code:-1}}),
 ]) assert.equal(accept(p,B,lines),null);
});
test('new ACP message id during the same text-only sample is not concatenated',()=>{
 const p=request(B);
 const first=chunk('first'),second=chunk('second');
 first.params.update.messageId='alpha';
 second.params.update.messageId='beta';
 assert.equal(accept(p,B,ar(first,second,finish())),null);
});
