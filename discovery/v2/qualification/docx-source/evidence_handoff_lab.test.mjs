import assert from 'node:assert/strict';
import {test} from 'node:test';
import {analyst,validator} from './evidence_handoff_lab.mjs';
const note={id:'note-a',scope:'fictional-a',revision:'r1',type:'scheduled-note',date:'12 marzo',
  origin:'fixture-note',text:'La consegna è indicata per il 12 marzo.'};
const statement={id:'statement-b',scope:'fictional-a',revision:'r1',type:'party-statement',date:'10 marzo',
  origin:'fixture-statement',text:'La parte sostiene che la consegna sia avvenuta il 10 marzo.'};
const other={...note,id:'other-case',scope:'fictional-b',date:'8 marzo',type:'direct-receipt',
  text:"La consegna è avvenuta l’8 marzo."};
const receipt={...note,id:'receipt-c',type:'direct-receipt',date:'11 marzo',
  origin:'fixture-receipt',text:'Ricevuta fittizia: consegna registrata l’11 marzo.'};
const base={project:'fictional-a',revision:'r1',sources:[note,statement,other]};
const through=a=>JSON.parse(JSON.stringify(a));
function paired(snapshot){return validator(through(analyst(snapshot)),snapshot);}
test('different claim types survive serialized handoff; actual date remains open',()=>{
  const artifact=through(analyst(base));
  assert.deepEqual(artifact.evidence.map(e=>[e.date,e.classification]),[
    ['12 marzo','planned'],['10 marzo','alleged']]);
  assert.deepEqual(paired(base),{status:'verified-fixture',documentedDates:[],unresolved:true,
    evidenceIds:['note-a','statement-b']});
});
test('a later positive receipt adds the documented date instead of upgrading either earlier claim',()=>{
  const result=paired({...base,sources:[...base.sources,receipt]});
  assert.deepEqual(result.documentedDates,['11 marzo']);
  assert.equal(result.unresolved,false);
  assert.deepEqual(result.evidenceIds,['note-a','receipt-c','statement-b']);
});
test('two documentary dates surface the conflict instead of choosing one',()=>{
  const result=paired({...base,sources:[...base.sources,receipt,{...receipt,id:'receipt-d',
    date:'13 marzo',text:'Ricevuta alternativa fittizia: registrata il 13 marzo.'}]});
  assert.deepEqual(result.documentedDates,['11 marzo','13 marzo']);
  assert.equal(result.unresolved,true);
});
test('neither a stated date nor a scheduled date may become documented by changing the label',()=>{
  for(const i of [0,1]){
    const a=through(analyst(base));
    a.evidence[i].classification='documented';
    assert.equal(validator(a,base).reason,'misclassified-evidence');
  }
});
test('missing contrary material and invented certainty are rejected',()=>{
  const a=through(analyst(base));
  assert.equal(validator({...a,evidence:a.evidence.slice(0,1)},base).reason,'missing-relevant-evidence');
  assert.equal(validator({...a,documentedDates:['10 marzo'],unresolved:false},base).reason,'unfounded-conclusion');
});
test('foreign, duplicate and outdated references are refused',()=>{
  const a=through(analyst(base)), copy=through(a);
  copy.evidence[0].artifact.source.document=other.id;
  assert.equal(validator(copy,base).reason,'unknown-or-duplicate-source');
  assert.equal(validator({...a,evidence:[a.evidence[0],...a.evidence]},base).reason,'unknown-or-duplicate-source');
  assert.equal(validator(a,{...base,revision:'r2'}).reason,'scope');
});
test('paraphrase and correct wording copied from the wrong location both fail',()=>{
  for(const patch of [{literal:'La consegna è avvenuta il 12 marzo.'},{origin:'fixture-other'}]){
    const a=through(analyst(base));
    Object.assign(a.evidence[0].artifact.source,patch);
    assert.equal(validator(a,base).reason,'unverifiable-citation');
  }
});
