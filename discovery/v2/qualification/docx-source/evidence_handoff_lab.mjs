// Two explicit roles on a fictional evidence set, not a determiner of legal proof.
import {createHash} from 'node:crypto';
import {writeFileSync,mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {evaluate} from './citation_quality.mjs';
const types=Object.freeze({
  'scheduled-note':'planned',
  'party-statement':'alleged',
  'direct-receipt':'documented',
  'negative-register':'counter-observation'
});
const sha=s=>createHash('sha256').update(s,'utf8').digest('hex');
const sort=(a,b)=>a.localeCompare(b,'en');
function observations(positive,negative){
  const documentedDates=[...positive].sort(sort);
  const negativeObservations=[...negative].sort(sort);
  const disputedDates=documentedDates.filter(d=>negative.has(d));
  return {documentedDates,unresolved:documentedDates.length!==1||disputedDates.length>0,
    ...(negative.size?{negativeObservations,disputedDates}:{})};
}
function currentRows(snapshot){
  const relevant=snapshot.sources.filter(x=>x.scope===snapshot.project&&x.revision===snapshot.revision);
  const ids=new Set();
  for(const s of relevant){
    if(ids.has(s.id)||!Object.hasOwn(types,s.type))throw Error('ambiguous-or-unknown-source');
    ids.add(s.id);
  }
  return relevant;
}
function anchored(s){
  return {document:s.id,origin:s.origin,archive_sha256:sha(s.text),
          start:0,end:Buffer.byteLength(s.text),literal:s.text};
}
export function analyst(snapshot){
  const rows=currentRows(snapshot);
  const evidence=rows.map(s=>({classification:types[s.type],date:s.date,artifact:{
    project:snapshot.project,revision:snapshot.revision,kind:'quote',source:anchored(s)
  }}));
  const dates=kind=>new Set(evidence.filter(x=>x.classification===kind).map(x=>x.date));
  return {project:snapshot.project,revision:snapshot.revision,evidence,
    ...observations(dates('documented'),dates('counter-observation'))};
}
export function validator(artifact,snapshot){
  const reject=reason=>({status:'not-verified',reason});
  if(artifact?.project!==snapshot.project||artifact?.revision!==snapshot.revision)
    return reject('scope');
  let rows;
  try{rows=currentRows(snapshot);}catch{return reject('source-set');}
  const index=new Map(rows.map(s=>[s.id,s]));
  const seen=new Set(), dates=new Set(), negative=new Set();
  if(!Array.isArray(artifact.evidence))return reject('missing-evidence');
  const dir=mkdtempSync(join(tmpdir(),'r33-evidence-'));
  const path=join(dir,'quote.json');
  try{
    for(const item of artifact.evidence){
      const id=item?.artifact?.source?.document;
      const s=index.get(id);
      if(!s||seen.has(id))return reject('unknown-or-duplicate-source');
      seen.add(id);
      writeFileSync(path,JSON.stringify(item.artifact),{mode:0o600});
      const {eligible}=evaluate({path,expected:{project:snapshot.project,
        revision:snapshot.revision,source:anchored(s)}});
      if(!eligible)return reject('unverifiable-citation');
      if(item.date!==s.date||item.classification!==types[s.type])
        return reject('misclassified-evidence');
      if(s.type==='direct-receipt')dates.add(s.date);
      if(s.type==='negative-register')negative.add(s.date);
    }
    if(seen.size!==rows.length)return reject('missing-relevant-evidence');
    const expected=observations(dates,negative);
    for(const key of ['documentedDates','unresolved','negativeObservations','disputedDates']){
      if(Object.hasOwn(artifact,key)!==Object.hasOwn(expected,key)||
         JSON.stringify(artifact[key])!==JSON.stringify(expected[key]))
        return reject('unfounded-conclusion');
    }
    return {status:'verified-fixture',...expected,evidenceIds:[...seen].sort(sort)};
  }finally{rmSync(dir,{recursive:true,force:true});}
}
