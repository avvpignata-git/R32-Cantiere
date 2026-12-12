import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {readFileSync,mkdtempSync,writeFileSync,rmSync,readdirSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {test} from 'node:test';
const file=fileURLToPath(new URL('./cold_worker.mjs',import.meta.url));
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const scope={project:'demo-a',revision:'v2'};
const context=readFileSync(process.env.R33_PACKET,'utf8').split('\n')[0];
function state(){
  return {scope:{...scope},capsule:{...scope,procedure:'P2',nextStep:'Riscontra la citazione',context}};
}
const expected=sha(JSON.stringify(state()));
function run(phase,path,{digest=expected,project=scope.project,revision=scope.revision,effect='read-only'}={}) {
  return spawnSync(process.execPath,[file,phase,path,digest,project,revision,effect],
                   {env:{},encoding:'utf8',timeout:4500,maxBuffer:16384});
}
function fixtures(fn){
  const dir=mkdtempSync(join(tmpdir(),'r33-cold-'));
  const path=join(dir,'current.json');
  writeFileSync(path,JSON.stringify(state()),{mode:0o600});
  try {fn(path,dir);} finally {rmSync(dir,{recursive:true,force:true});}
}
function crash(path){
  const dead=run('first',path);
  assert.equal(dead.signal,'SIGKILL');
  assert.equal(dead.stdout,'local receipt reached; no result published\n');
}
function result(r) {
  assert.equal(r.status,0,r.stderr);
  assert.equal(r.stderr,'');
  return JSON.parse(r.stdout);
}
function blocked(path,reason,opts={}){
  assert.deepEqual(result(run('resume',path,opts)),{reason,result:null,events:[]});
}
test('real supervisor exit before publication; only authoritative source carries over',()=>{
  fixtures((p,d)=>{
    crash(p);
    assert.deepEqual(readdirSync(d),['current.json']);
    const r=result(run('resume',p));
    assert.deepEqual(r.result,{...scope,text:'Riscontro completo, senza copia-incolla.'});
    assert.deepEqual(r.events,[{peer:'peer_b',kind:'finished',checked:true}]);
    assert.deepEqual(readdirSync(d),['current.json']);
    assert.equal(sha(readFileSync(p)),expected);
  });
});
test('changed bytes at the same project and revision do not start a peer',()=>{
  fixtures(p=>{
    crash(p);
    const changed=state();
    changed.capsule.nextStep='Incarico diverso';
    writeFileSync(p,JSON.stringify(changed));
    blocked(p,'source-not-current');
  });
});
test('an otherwise valid old snapshot with its matching hash cannot cross revision or project',()=>{
  fixtures(p=>{
    for(const opts of [{project:'demo-b'},{revision:'v3'}]) blocked(p,'source-not-current',opts);
  });
});
test('missing, corrupt and oversized snapshots stop before transport',()=>{
  fixtures(p=>{
    for(const raw of ['{"capsule":', ' '.repeat(8193), Buffer.from([255])]) {
      writeFileSync(p,raw);
      blocked(p,'source-not-current',{digest:sha(raw)});
    }
    rmSync(p);
    blocked(p,'source-not-current');
  });
});
test('ambiguous two-key serialization is not an authoritative snapshot format',()=>{
  fixtures(p=>{
    const raw=JSON.stringify(state()).replace('{"scope":','{"scope":{},"scope":');
    writeFileSync(p,raw);
    blocked(p,'source-not-current',{digest:sha(raw)});
  });
});
test('unknown side effects never permit automatic execution, even if the source is unchanged',()=>{
  fixtures(p=>{
    crash(p);
    blocked(p,'uncertain-effects',{effect:'unknown'});
  });
});
