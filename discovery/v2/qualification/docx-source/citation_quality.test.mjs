import assert from 'node:assert/strict';
import {test} from 'node:test';
import {createHash} from 'node:crypto';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {readFileSync,writeFileSync,mkdtempSync,rmSync} from 'node:fs';
import {evaluate} from './citation_quality.mjs';

const [oracle, results,archive]=process.argv.slice(2).map(p=>readFileSync(p));
const lines=oracle.toString('utf8').trim().split('\n');
const actualHash=createHash('sha256').update(archive).digest('hex');
assert.equal(lines[0],'ZIP SHA-256: '+actualHash);
const text=lines.find(l=>l.startsWith('Nota 1: ')).slice('Nota 1: '.length);
const expected={project:'demo-a',revision:'v1',
  source:{document:'fixture-word',origin:'body/0/linked-footnote/0',
    archive_sha256:actualHash,start:0,end:Buffer.byteLength(text),literal:text}};
const rows=results.toString('utf8').split('\n').filter(l=>l.startsWith('R33_WORD_PACKET '));
assert.equal(rows.length,2);
const extracted=Object.fromEntries(rows.map(row=>{
  const [,kind,content]=row.match(/^R33_WORD_PACKET (body|note) (.+)$/u);
  const packet=JSON.parse(content);
  const evidence=packet.layers.find(x=>x.kind==='evidence_refs');
  return [kind,{project:evidence.scope,revision:evidence.revision,
    kind:'quote',source:JSON.parse(evidence.text)}];
}));
function score(candidate,metrics={elapsedMs:1,costUnits:0}){
  const d=mkdtempSync(join(tmpdir(),'r33-quality-'));
  const path=join(d,'quote.json');
  try{
    if(candidate!==undefined) writeFileSync(path,JSON.stringify(candidate),{mode:0o600});
    return evaluate({path,expected,...metrics});
  }finally{rmSync(d,{recursive:true,force:true});}
}

test('the slower, costlier fixture with the exact source qualifies',()=>{
  const result=score(extracted.note,{elapsedMs:120,costUnits:9});
  assert.equal(result.eligible,true);
  assert.deepEqual(result.efficiency,{elapsedMs:120,costUnits:9});
});

test('same literal from the wrong location never becomes eligible, even at zero cost and latency',()=>{
  const result=score(extracted.body,{elapsedMs:0,costUnits:0});
  assert.equal(result.gates.verbatim,true);
  assert.equal(result.gates.exactSource,false);
  assert.equal(result.eligible,false);
  assert.equal(result.efficiency,null);
});

test('source correct but wording invented or labeled as paraphrase is not a literal quotation',()=>{
  const note=extracted.note;
  const rewritten=score({...note,source:{...note.source,literal:'due settimane'}});
  assert.equal(rewritten.gates.exactSource,true);
  assert.equal(rewritten.gates.verbatim,false);
  const labelled=score({...note,kind:'paraphrase'});
  assert.equal(labelled.gates.explicitQuote,false);
  for(const item of [rewritten,labelled]){
    assert.equal(item.eligible,false);
    assert.equal(item.efficiency,null);
  }
});

test('no file, wrong project, or stale revision cannot be offset by other passes',()=>{
  const note=extracted.note;
  assert.equal(score().gates.deliverable,false);
  for(const change of [{project:'demo-b'},{revision:'v0'}]){
    const result=score({...note,...change});
    assert.equal(result.gates.currentScope,false);
    assert.equal(result.gates.verbatim,true);
    assert.equal(result.eligible,false);
    assert.equal(result.efficiency,null);
  }
});
