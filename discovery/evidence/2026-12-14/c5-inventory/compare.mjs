import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {analyst,validator} from './bank/evidence_handoff_lab.mjs';

const read = p => readFileSync(new URL(p,import.meta.url));
const json = p => JSON.parse(read(p));
const current = json('r2.json');
const candidate = json('candidate/resource.json');
const {independent_inventory: inventory, revision, state, ...same} = candidate;
assert.deepEqual(same,Object.fromEntries(Object.entries(current).filter(([k])=>!['revision','state'].includes(k))));
assert.equal(revision,current.revision+1);
assert.equal(state,'candidate-not-approved');
assert.equal(inventory.required,true);
assert.equal(createHash('sha256').update(read('candidate/'+candidate.dependency.path)).digest('hex'),candidate.dependency.sha256);
const {project,revision:scopeRevision,sources,cases} = json('public-input.json');
const snapshot = ids => ({
  project,revision:scopeRevision,
  sources:ids.map(id=>({...sources.find(s=>s.id===id),scope:project,revision:scopeRevision}))
});
const run = (input,skill) => {
  const selected = snapshot(input.selected);
  const artifact = analyst(selected);
  if(input.locator==='other-origin') artifact.evidence[0].artifact.source.origin='fixture-alternate';
  if(input.locator==='other-revision') artifact.evidence[0].artifact.revision='r2';
  // This is a deterministic implementation of three public controls, not a model.
  if (!skill) {
    const matches=artifact.evidence.every(item=>selected.sources.some(row=>row.text===item.artifact.source.literal));
    return matches ? 'solo-testo' : 'testo-assente';
  }
  const exact=validator(artifact,selected);
  if(exact.status!=='verified-fixture') return 'riferimento-non-verificabile';
  if (!skill.independent_inventory?.required) return exact.unresolved ? 'contrasto' : 'verifica-sulla-selezione';
  if(input.independent===null) return 'inventario-mancante';
  const independent=snapshot(input.independent);
  const complete=validator(artifact,independent);
  if(complete.reason==='missing-relevant-evidence'){
    const found=new Set(exact.evidenceIds);
    const omitted=independent.sources.filter(s=>!found.has(s.id)&&s.type==='negative-register');
    assert.equal(omitted.length,1);
    assert.equal(omitted[0].id,'b');
    return 'citazione-esatta; contrario-omesso:b';
  }
  assert.equal(complete.status,'verified-fixture');
  return complete.unresolved ? 'contrasto' : 'concorde';
};
const expected=[
 ['solo-testo','verifica-sulla-selezione','inventario-mancante'],
 ['solo-testo','verifica-sulla-selezione','citazione-esatta; contrario-omesso:b'],
 ['solo-testo','contrasto','contrasto'],
 ['solo-testo','verifica-sulla-selezione','concorde'],
 ['solo-testo','riferimento-non-verificabile','riferimento-non-verificabile'],
 ['solo-testo','riferimento-non-verificabile','riferimento-non-verificabile'],
];
console.log('caso\tnessuna-skill\tr2-sintetica\tr3-candidata');
for(const [i,input] of cases.entries()){
  const data=JSON.stringify(input);
  const results=[null,current,candidate].map(skill=>run(input,skill));
  assert.deepEqual(results,expected[i]);
  assert.equal(JSON.stringify(input),data);
  console.log([input.id,...results].join('\t'));
}
