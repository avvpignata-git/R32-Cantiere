// Disposable synthetic protocol peer. No model, account, tools or effects.
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
const [protocol,mode,expectedDigest,profile]=process.argv.slice(2);
const request=JSON.parse(readFileSync(0,'utf8'));
const acp=protocol==='acp';
const codex=protocol==='codex';
if (!(acp||codex)||request.method!==(acp?'session/prompt':'turn/start')) process.exit(44);
const item=acp?request.params.prompt[0]:request.params.input[0];
const value=item?.text;
if (item.type!=='text'||typeof value!=='string') process.exit(44);
const digest=createHash('sha256').update(value,'utf8').digest('hex');
const task=JSON.parse(value);
const context=JSON.parse(task.context);
if(digest!==expectedDigest||task.project!=='demo-a'||
   task.procedure!=='P2'||task.nextStep!=='Riscontra la citazione'||
   context.project!==task.project||context.layers.length!==7) process.exit(44);
let expected='Riscontro completo, senza copia-incolla.';
if(profile === undefined){
  if(task.revision!=='v2') process.exit(44);
}else if(profile==='word-note'){
  const quotes=context.layers.filter(x=>x.kind==='evidence_refs');
  if(task.revision!=='v1'||quotes.length!==1||quotes[0].scope!==task.project||
     quotes[0].revision!==task.revision) process.exit(44);
  const evidence=JSON.parse(quotes[0].text);
  if(evidence.schema!=='r33-word-citation-lab-1'||evidence.document!=='fixture-word'||
     evidence.origin!=='body/0/linked-footnote/0'||evidence.start!==0||evidence.end!==15||
     evidence.literal!=='quindici giorni'||!/^[a-f0-9]{64}$/u.test(evidence.archive_sha256)) process.exit(44);
  expected=JSON.stringify(evidence);
}else process.exit(44);
const id=request.id, session=acp?request.params.sessionId:request.params.threadId;
const turnId='synthetic_turn';
const chunk=text=>acp?{jsonrpc:'2.0',method:'session/update',params:{sessionId:session,update:{
  sessionUpdate:'agent_message_chunk',content:{type:'text',text}
}}}:{method:'item/agentMessage/delta',params:{threadId:session,turnId,delta:text}};
const begin={id,result:{turn:{id:turnId}}};
const receipt=(part=expected)=>acp?[chunk(part),{jsonrpc:'2.0',id,result:{stopReason:'end_turn'}}]:
  [begin,{method:'item/completed',params:{threadId:session,turnId,
   item:{type:'agentMessage',text:part}}},{method:'turn/completed',params:{threadId:session,
   turn:{id:turnId,status:'completed'}}}];
const send=xs=>process.stdout.write(xs.map(x=>JSON.stringify(x)).join('\n')+'\n');
process.stderr.write('fixture-input-sha256 '+digest+'\n');
switch(mode) {
  case 'success': send(receipt()); break;
  case 'exit-after-complete': send(receipt()); process.exitCode=9; break;
  case 'partial-exit': send(acp?[chunk('Frammento da scartare')]:[begin,chunk('Frammento da scartare')]); process.exitCode=9; break;
  case 'partial-timeout': send(acp?[chunk('Frammento da scartare')]:[begin,chunk('Frammento da scartare')]); setTimeout(()=>{},10000); break;
  case 'invalid-completion': send(acp?[chunk('Frammento da scartare')]:[begin,chunk('Frammento da scartare')]); break;
  default: process.exitCode=44;
}
