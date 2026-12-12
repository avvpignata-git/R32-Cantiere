// Independent OOXML fixture observation + existing simulated adapter, no IO except inputs.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {makeTurn,readTurn} from './wire.mjs';
const [oracle,results,archive] = process.argv.slice(2).map(p=>readFileSync(p));
const lines=oracle.toString('utf8').trim().split('\n');
const digest=createHash('sha256').update(archive).digest('hex');
assert.equal(lines[0],'ZIP SHA-256: '+digest);
const body=lines.find(l=>l.startsWith('Corpo dopo: ')).slice('Corpo dopo: '.length);
const note=lines.find(l=>l.startsWith('Nota 1: ')).slice('Nota 1: '.length);
const candidates=results.toString('utf8').split('\n').filter(l=>l.startsWith('R33_WORD_PACKET '));
assert.equal(candidates.length,2);
const scope={project:'demo-a',revision:'v1'};
const seen=new Set();
for (const row of candidates) {
  const match=row.match(/^R33_WORD_PACKET (body|note) (.+)$/u);
  assert.ok(match);
  const [,kind,context]=match;
  assert.ok(!seen.has(kind)); seen.add(kind);
  const p=JSON.parse(context);
  assert.equal(p.project,scope.project);
  assert.equal(p.layers.length,7);
  for (const l of p.layers.slice(3)) assert.deepEqual([l.scope,l.revision],['demo-a','v1']);
  assert.deepEqual(p.sources,[]);
  const evidence=p.layers.find(l=>l.kind==='evidence_refs').text;
  const quote=JSON.parse(evidence);
  const isNote=kind==='note';
  assert.equal(quote.schema,'r33-word-citation-lab-1');
  assert.equal(quote.document,'fixture-word');
  assert.equal(quote.origin,isNote?'body/0/linked-footnote/0':'body/0/after');
  assert.equal(quote.archive_sha256,digest);
  const end=Buffer.byteLength(isNote?note:body);
  const start=isNote?0:Buffer.byteLength(body.slice(0,-note.length));
  assert.deepEqual([quote.start,quote.end],[start,end]);
  assert.equal(Buffer.from(isNote?note:body).subarray(start,end).toString('utf8'),quote.literal);
  assert.equal(quote.literal,note);
  assert.ok(!context.includes('trenta giorni'));
  const requestId=isNote?2:1;
  const request=makeTurn(scope,{...scope,procedure:'P2',context,nextStep:'Riscontra la citazione'},'fixture_thread',requestId);
  assert.equal(JSON.parse(request.params.input[0].text).context,context);
  const threadId='fixture_thread', turnId='fixture_turn';
  const reply=[
    {id:requestId,result:{turn:{id:turnId}}},
    {method:'item/completed',params:{threadId,turnId,item:{type:'agentMessage',text:'FINE TEST'}}},
    {method:'turn/completed',params:{threadId,turn:{id:turnId,status:'completed'}}},
  ].map(x=>JSON.stringify(x));
  assert.equal(readTurn(request,reply,scope,scope)?.text,'FINE TEST');
  assert.equal(readTurn(request,reply,scope,{...scope,revision:'v2'}),null);
  console.log(kind+' | '+quote.origin+' | '+start+'..'+end+' | '+quote.literal+' | identica nel messaggio');
}
console.log('Oracolo: 2 origini e intervalli, stesso testo; esito simulato scartato su revisione diversa.');
