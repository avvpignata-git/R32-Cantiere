// Test rubric for one synthetic deliverable; not professional approval.
import {readFileSync,statSync} from 'node:fs';
const maxBytes=4096;
function deliverable(path){
  try{
    if(!statSync(path).isFile()||statSync(path).size>maxBytes) return null;
    const raw=readFileSync(path,'utf8');
    const data=JSON.parse(raw);
    if(JSON.stringify(data)!==raw) return null;
    return data;
  }catch{return null;}
}

export function evaluate({path,expected,elapsedMs,costUnits}){
  const submitted=deliverable(path);
  const gates={deliverable:!!submitted,
    currentScope: submitted?.project===expected.project && submitted?.revision===expected.revision,
    exactSource: submitted?.source?.document===expected.source.document &&
      submitted?.source?.origin===expected.source.origin &&
      submitted?.source?.archive_sha256===expected.source.archive_sha256 &&
      submitted?.source?.start===expected.source.start &&
      submitted?.source?.end===expected.source.end,
    verbatim: submitted?.source?.literal===expected.source.literal,
    explicitQuote: submitted?.kind==='quote'};
  const eligible=Object.values(gates).every(Boolean);
  return {gates,eligible,efficiency:eligible &&
    Number.isSafeInteger(elapsedMs)&&elapsedMs>=0 &&
    Number.isSafeInteger(costUnits)&&costUnits>=0 ? {elapsedMs,costUnits}:null};
}
