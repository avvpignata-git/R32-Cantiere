// Fixed offline peer. Does not launch commands, use files, or emulate a model.
let raw = '';
for await (const chunk of process.stdin) {
  raw += chunk;
  if (Buffer.byteLength(raw) > 16000) process.exit(2);
}
if (!raw.endsWith('\n') || raw.split('\n').length !== 2) process.exit(3);
const row = JSON.parse(raw);
const scope = JSON.parse(row.params.input[0].text);
if (row.method !== 'turn/start' || !Number.isSafeInteger(row.id)
    || row.params.threadId !== 'fixture_thread'
    || scope.project !== 'demo-a' || scope.revision !== 'v2'
    || scope.procedure !== 'P2' || scope.nextStep !== 'Confronta la nota'
    || !scope.context.includes('Nota di prova') || scope.context.includes('NON INOLTRARE')) process.exit(4);
const send = o => process.stdout.write(JSON.stringify(o)+'\n');
const params = {threadId:'fixture_thread'};
const turn = {id:'fixture_turn',items:[],status:'inProgress'};
send({id:row.id,result:{turn}});
send({method:'item/agentMessage/delta',params:{...params,turnId:turn.id,itemId:'fixture_item',delta:'Parziale'}});
send({method:'item/completed',params:{...params,turnId:turn.id,completedAtMs:0,
  item:{type:'agentMessage',id:'fixture_item',text:'È qui. Prossimo passo: confronta la nota.'}}});
send({method:'turn/completed',params:{...params,turn:{...turn,status:'completed'}}});
