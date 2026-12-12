// Cold-start laboratory only. Authority metadata is supplied by the test
// controller, not inferred from a model response or an untrusted work file.
import {createHash} from 'node:crypto';
import {openSync,readSync,closeSync,writeSync,fstatSync,constants} from 'node:fs';
import {execute} from './restart_supervisor.mjs';
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const hash=/^[0-9a-f]{64}$/u;
const bound=8192;
const scopeKeys='project,revision';
const capsuleKeys='context,nextStep,procedure,project,revision';
function exactKeys(v,wanted){
  return v&&typeof v==='object'&&!Array.isArray(v)&&Object.keys(v).sort().join(',')===wanted;
}
function readBounded(path) {
  const fd=openSync(path,constants.O_RDONLY|constants.O_NONBLOCK|constants.O_NOFOLLOW);
  const buf=Buffer.alloc(bound+1);
  try{
    if(!fstatSync(fd).isFile()) throw Error('not-regular');
    let n=0;
    for(;;){
      const k=readSync(fd,buf,n,buf.length-n,null);
      n+=k;
      if(n>bound) throw Error('too-large');
      if(!k) return buf.subarray(0,n);
    }
  }finally{closeSync(fd);}
}
function check(path,expected,project,revision) {
  try {
    const bytes=readBounded(path);
    if(!hash.test(expected)||sha(bytes)!==expected) return null;
    const raw=new TextDecoder('utf-8',{fatal:true}).decode(bytes);
    const parsed=JSON.parse(raw);
    if(JSON.stringify(parsed)!==raw||!exactKeys(parsed,'capsule,scope')||
       !exactKeys(parsed.scope,scopeKeys)||!exactKeys(parsed.capsule,capsuleKeys)||
       !Object.values(parsed.capsule).every(x=>typeof x==='string')||
       parsed.scope.project!==project||parsed.scope.revision!==revision||
       parsed.capsule.project!==project||parsed.capsule.revision!==revision) return null;
    return parsed;
  }catch{return null;}
}
const [phase,source,expected,project,revision,effect,fixtureProfile]=process.argv.slice(2);
const noResult=reason=>({reason,result:null,events:[]});
function outcome(){
  if(phase!=='first'&&phase!=='resume') return noResult('bad-phase');
  if(effect!=='read-only') return noResult('uncertain-effects');
  const readCurrent=()=>check(source,expected,project,revision);
  if(!readCurrent()) return noResult('source-not-current');
  const a={protocol:'acp',model:'model_a',peer:'peer_a',session:'session_a',id:1,eligible:phase==='first',mode:'success',fixtureProfile};
  const b={protocol:'codex',model:'model_b',peer:'peer_b',session:'session_b',id:2,eligible:phase==='resume',mode:'success',fixtureProfile};
  const res=execute({candidates:[a,b],readCurrent,carriedReadOnly:true});
  if(phase==='first'&&res.result){
    // This is a fixed signal for the test, not the result or a saved decision.
    writeSync(1,'local receipt reached; no result published\n');
    process.kill(process.pid,'SIGKILL'); // this disposable fixture process only
  }
  return res;
}
writeSync(1,JSON.stringify(outcome())+'\n');
