import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {readFileSync,mkdtempSync,writeFileSync,rmSync,readdirSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {test} from 'node:test';

const cold=fileURLToPath(new URL('../codex-wire/cold_worker.mjs',import.meta.url));
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const scope={project:'demo-a',revision:'v1'};
const [results, docx]=process.argv.slice(2);
const archive=sha(readFileSync(docx));
const rows=readFileSync(results,'utf8').split('\n').filter(l=>l.startsWith('R33_WORD_PACKET '));
assert.equal(rows.length,2);
const packets=Object.fromEntries(rows.map(row=>{
  const [,kind,context]=row.match(/^R33_WORD_PACKET (body|note) (.+)$/u);
  return [kind,context];
}));
const quote=packet=>JSON.parse(JSON.parse(packet).layers.find(x=>x.kind==='evidence_refs').text);
const note=quote(packets.note);
const body=quote(packets.body);
assert.equal(note.literal,body.literal);
assert.notEqual(note.origin,body.origin);
assert.equal(note.archive_sha256,archive);
const state=kind=>JSON.stringify({scope,capsule:{...scope,procedure:'P2',nextStep:'Riscontra la citazione',context:packets[kind]}});

function scenario(kind,fn){
  const dir=mkdtempSync(join(tmpdir(),'r33-word-restart-'));
  const path=join(dir,'current.json');
  const raw=state(kind);
  writeFileSync(path,raw,{mode:0o600});
  const run=(phase,digest=sha(raw),rev=scope.revision)=>spawnSync(process.execPath,
    [cold,phase,path,digest,scope.project,rev,'read-only','word-note'],
    {env:{},encoding:'utf8',timeout:4500,maxBuffer:16384});
  const good=r=>{assert.equal(r.status,0,r.stderr); return JSON.parse(r.stdout);};
  const crash=()=>{
    const dead=run('first');
    assert.equal(dead.signal,'SIGKILL');
    assert.equal(dead.stdout,'local receipt reached; no result published\n');
  };
  try{fn({path,dir,raw,run,good,crash});}
  finally{rmSync(dir,{recursive:true,force:true});}
}

test('Word footnote returns through a different simulated route after actual worker death',()=>{
  scenario('note',({path,dir,raw,run,good,crash})=>{
    crash();
    const res=good(run('resume'));
    assert.equal(res.reason,'completed');
    assert.deepEqual(res.events,[{peer:'peer_b',kind:'finished',checked:true}]);
    assert.deepEqual(JSON.parse(res.result.text),note);
    assert.deepEqual(readdirSync(dir),['current.json']);
    assert.equal(readFileSync(path,'utf8'),raw);
    assert.equal(sha(readFileSync(docx)),archive);
  });
});

test('same literal from the body cannot silently replace the note',()=>{
  scenario('note',({path,run,good,crash})=>{
    crash();
    const candidate=state('body');
    writeFileSync(path,candidate);
    assert.deepEqual(good(run('resume')),{reason:'source-not-current',events:[],result:null});
    const reissued=good(run('resume',sha(candidate)));
    assert.equal(reissued.result,null);
    assert.equal(reissued.events.length,1);
    assert.equal(reissued.events[0].checked,false);
  });
});

test('old Word context does not start either peer when current revision advances',()=>{
  scenario('note',({raw,run,good,crash})=>{
    crash();
    assert.deepEqual(good(run('resume',sha(raw),'v2')),{reason:'source-not-current',events:[],result:null});
  });
});
