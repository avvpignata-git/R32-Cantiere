import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {makeTurn} from './wire.mjs';
const scope={project:'demo-a',revision:'v2'};
const rows=new Map();
for(const line of readFileSync(process.argv[2],'utf8').trimEnd().split('\n')){
  const [name,packetS,msgS,frameS,context] = line.split('\t');
  const outgoing=makeTurn(scope,{...scope,procedure:'P2',context,nextStep:'Riscontra la citazione'},'fixture_thread',1);
  assert.ok(outgoing);
  const msg=outgoing.params.input[0].text;
  const frame=JSON.stringify(outgoing)+'\n';
  assert.equal(Buffer.byteLength(context),Number(packetS));
  assert.equal(Buffer.byteLength(msg),Number(msgS));
  assert.equal(Buffer.byteLength(frame),Number(frameS));
  assert.equal(JSON.parse(msg).context,context);
  assert.equal(JSON.parse(context).project,scope.project);
  rows.set(name,[Number(packetS),Number(msgS),Number(frameS)]);
}
assert.equal(rows.size,4);
assert.ok(rows.get('escaped')[0]<4096);
assert.ok(rows.get('escaped')[1]<8192);
assert.ok(rows.get('escaped')[2]>8192);
assert.ok(rows.get('multibyte')[2]<8192);
for(const [name,s] of rows) console.log(name,...s);
console.log('Node oracle: all 12 Rust byte counts matched the real laboratory frame builder.');
