// Process-level lab supervisor for one read-only synthetic task. No live adapters.
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {makeTurn} from './wire.mjs';
import {preview,collect} from './dual_wire.mjs';
const peer=fileURLToPath(new URL('./restart_peer.mjs',import.meta.url));
const sha=s=>createHash('sha256').update(s,'utf8').digest('hex');

export function execute({candidates, readCurrent, carriedReadOnly=false, deadline=1000, recheckCandidate}) {
  const events=[];
  const refusal=reason=>({reason,events,result:null});
  if (!Array.isArray(candidates)||candidates.length!==2||typeof readCurrent!=='function'||
      !Number.isInteger(deadline)||deadline<100||deadline>2000)
    return refusal('invalid-lab-input');
  const first=readCurrent();
  const current={scope:{...first?.scope},capsule:{...first?.capsule}};
  const idOf=s=>{
    try {
      const t=makeTurn(s.scope,s.capsule,'fixture_id',1);
      return t?sha(t.params.input[0].text):null;
    } catch {return null;}
  };
  const expected=idOf(current);
  if(!expected) return refusal('invalid-context');
  for(const candidate of candidates) {
    if(idOf(readCurrent())!==expected) return refusal('context-changed');
    if(candidate.eligible!==true) continue;
    if (recheckCandidate!==undefined) {
      let eligible=false;
      try{eligible=recheckCandidate(candidate)===true;}catch{}
      if(!eligible) continue;
      if(idOf(readCurrent())!==expected) return refusal('context-changed');
    }
    const job=preview(candidate,current.scope,current.capsule);
    if(!job) return refusal('unsupported-route');
    const child=spawnSync(process.execPath,[peer,candidate.protocol,candidate.mode,expected,...(candidate.fixtureProfile ? [candidate.fixtureProfile] : [])],{
      input:job.frame,encoding:'utf8',timeout:deadline,maxBuffer:16384,env:{}
    });
    const checked=child.stderr?.trim()===('fixture-input-sha256 '+expected);
    const kind=child.error?.code==='ETIMEDOUT'?'timeout':child.error?'transport-error':
      child.status!==0?'nonzero-exit':!checked?'bad-input-proof':'finished';
    events.push({peer:candidate.peer,kind,checked});
    if(idOf(readCurrent())!==expected) return refusal('context-changed');
    if(kind==='finished') {
      const lines=child.stdout?.trimEnd().split('\n')??[];
      const answer=collect(job,{...candidate,...current},{peer:candidate.peer,lines});
      if(answer) return {reason:'completed',events,result:answer};
      events.at(-1).kind='incomplete-or-invalid';
    }
    if(!carriedReadOnly) return refusal('retry-not-safe');
  }
  return refusal('no-complete-result');
}
