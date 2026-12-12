import assert from 'node:assert/strict';
import {test} from 'node:test';
import {analyst,validator} from './evidence_handoff_lab.mjs';
const a={id:'a',scope:'demo',revision:'v1',type:'direct-receipt',date:'11 marzo',
 origin:'registro-interno',text:"La ricevuta del registro interno indica la consegna l'11 marzo."};
const b={...a,id:'b',revision:'v2',type:'negative-register',origin:'registro-destinatario',
 text:"Il registro del destinatario dichiara che l'11 marzo non risulta alcuna consegna."};
const c={...b,id:'c',scope:'other',origin:'altro-destinatario'};
const old={project:'demo',revision:'v1',sources:[a]};
const current={project:'demo',revision:'v2',sources:[{...a,revision:'v2'},b,c]};
const wire=x=>JSON.parse(JSON.stringify(x));
const candidate=()=>wire(analyst(current));
test('positive and negative observations for the same date both survive',()=>{
 const x=candidate();
 assert.deepEqual(x.evidence.map(e=>[e.classification,e.artifact.source.literal]),
  [['documented',a.text],['counter-observation',b.text]]);
 assert.deepEqual(validator(x,current),{status:'verified-fixture',documentedDates:['11 marzo'],
  unresolved:true,negativeObservations:['11 marzo'],disputedDates:['11 marzo'],evidenceIds:['a','b']});
});
test('a finished report becomes unusable when the case advances',()=>{
 const x=wire(analyst(old));
 assert.equal(validator(x,old).unresolved,false);
 assert.equal(validator(x,current).reason,'scope');
});
test('a current-looking report may not omit the counter-observation',()=>{
 const x=candidate(); x.evidence.pop();
 assert.equal(validator(x,current).reason,'missing-relevant-evidence');
});
test('a matching phrase from a different case does not replace the real reference',()=>{
 const x=candidate(); x.evidence[1].artifact.source.document=c.id;
 assert.equal(validator(x,current).reason,'unknown-or-duplicate-source');
});
test('cannot suppress conflict, declare certainty or promote the negative source',()=>{
 for (const patch of [{disputedDates:[]},{unresolved:false},{documentedDates:[]},{negativeObservations:[]}]){
  assert.equal(validator({...candidate(),...patch},current).reason,'unfounded-conclusion');
 }
 const x=candidate(); x.evidence[1].classification='documented';
 assert.equal(validator(x,current).reason,'misclassified-evidence');
});
test('no recorded delivery is an observation, not proof of delivery or of non-delivery',()=>{
 const only={...current,sources:[b,c]};
 const x=validator(wire(analyst(only)),only);
 assert.deepEqual([x.documentedDates,x.negativeObservations,x.disputedDates,x.unresolved],
  [[],['11 marzo'],[],true]);
});
test('a negative register entry about a different day does not contest the date on file',()=>{
 const diff={...current,sources:[current.sources[0],{...b,date:'12 marzo',
  text:b.text.replace('11 marzo','12 marzo')}]};
 const x=validator(wire(analyst(diff)),diff);
 assert.deepEqual([x.negativeObservations,x.disputedDates,x.unresolved],[['12 marzo'],[],false]);
});
test('if the negative text changes without a new revision, the old quote still fails',()=>{
 const changed={...current,sources:[current.sources[0],{...b,text:b.text+' Controllo aggiornato.'},c]};
 assert.equal(validator(candidate(),changed).reason,'unverifiable-citation');
});
