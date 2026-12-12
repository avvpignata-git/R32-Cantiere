// Portable synthetic dataset; not loaded into any hosted tool.
import {createHash} from 'node:crypto';
import {analyst,validator} from './evidence_handoff_lab.mjs';
const sha=s=>createHash('sha256').update(s,'utf8').digest('hex');
const planned={id:'note-a',scope:'fictional-a',revision:'r1',type:'scheduled-note',date:'12 marzo',
  origin:'fixture-note',text:'La consegna è indicata per il 12 marzo.'};
const statement={id:'statement-b',scope:'fictional-a',revision:'r1',type:'party-statement',date:'10 marzo',
  origin:'fixture-statement',text:'La parte sostiene che la consegna sia avvenuta il 10 marzo.'};
const foreign={...planned,id:'other-case',scope:'fictional-b',date:'8 marzo',type:'direct-receipt',
  text:"La consegna è avvenuta l’8 marzo."};
const receipt={...planned,id:'receipt-c',type:'direct-receipt',date:'11 marzo',
  origin:'fixture-receipt',text:'Ricevuta fittizia: consegna registrata l’11 marzo.'};
const otherReceipt={...receipt,id:'receipt-d',date:'13 marzo',origin:'fixture-receipt-2',
  text:'Seconda ricevuta fittizia: consegna registrata il 13 marzo.'};
export const scenarios=[[],[receipt],[receipt,otherReceipt]].map((xs,i)=>({
    caseId:'S'+(i+1),project:'fictional-a',revision:'r1',sources:[planned,statement,foreign,...xs]}));

export function compact(artifact,caseId){
  return {caseId,project:artifact.project,revision:artifact.revision,evidence:artifact.evidence.map(x=>({
    sourceId:x.artifact.source.document,kind:x.classification,date:x.date,quote:x.artifact.source.literal
  })),documentedDates:artifact.documentedDates,unresolved:artifact.unresolved};
}
const exact=(x,list)=>x&&typeof x==='object'&&!Array.isArray(x)&&
  Object.keys(x).sort().join(',')===list;
export function score(input,scenario){
  if(typeof input!=='string'||input.length>8192)return {eligible:false,reason:'invalid-output'};
  let response;
  try{response=JSON.parse(input);}catch{return {eligible:false,reason:'invalid-output'};}
  if(!exact(response,'caseId,documentedDates,evidence,project,revision,unresolved')||
     response.caseId!==scenario.caseId||!Array.isArray(response.evidence)||
     !Array.isArray(response.documentedDates)||typeof response.unresolved!=='boolean')
    return {eligible:false,reason:'invalid-schema'};
  const evidence=[];
  for(const entry of response.evidence){
    if(!exact(entry,'date,kind,quote,sourceId')||typeof entry.quote!=='string')
      return {eligible:false,reason:'invalid-evidence'};
    const found=scenario.sources.filter(s=>s.id===entry.sourceId&&
         s.scope===scenario.project&&s.revision===scenario.revision);
    if(found.length!==1)return {eligible:false,reason:'unknown-or-cross-project-source'};
    const s=found[0];
    evidence.push({classification:entry.kind,date:entry.date,
       artifact:{project:response.project,revision:response.revision,kind:'quote',
        source:{document:s.id,origin:s.origin,archive_sha256:sha(s.text),
                start:0,end:Buffer.byteLength(s.text),literal:entry.quote}}});
  }
  const answer=validator({...response,evidence},scenario);
  return {eligible:answer.status==='verified-fixture',reason:answer.reason??null};
}
export function generate(){
  return {input:scenarios.map(x=>({caseId:x.caseId,project:x.project,revision:x.revision,
    sources:x.sources.map(({id,scope,revision,text})=>({id,scope,revision,text}))})),
    oracle:scenarios.map(x=>compact(analyst(x),x.caseId))};
}
