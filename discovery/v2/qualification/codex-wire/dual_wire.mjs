// Pure in-memory laboratory. No process, network, provider account, tools or writeback.
import {createHash} from 'node:crypto';
import {makeTurn,readTurn} from './wire.mjs';
const peerId = /^[a-zA-Z0-9_-]{1,128}$/;
const known = new WeakMap(); // Trusted local association; not persisted and not an authentication mechanism.
const hex = text => createHash('sha256').update(text,'utf8').digest('hex');
const bytes = s => Buffer.byteLength(s,'utf8');
const maxFrame = 8192;
const boundedId = x => typeof x === 'string' && peerId.test(x);
const scope = x => x && {project:x.project,revision:x.revision};

function capsuleFrame(capsule, stateScope, session, id) {
  const constructed=makeTurn(stateScope,capsule,session,id);
  if (!constructed) return null;
  try {
    const data=JSON.parse(capsule.context);
    if(data?.schema!=='r33-lab-1'||data.project!==capsule.project||
        !Array.isArray(data.layers)||data.layers.length!==7) return null;
  } catch{return null}
  return constructed;
}

export function preview({protocol,model,peer,session,id}, expected, capsule){
  if (!['codex','acp'].includes(protocol) || ![model,peer,session].every(boundedId)) return null;
  const codex=capsuleFrame(capsule,expected,session,id);
  if (!codex) return null;
  const text=codex.params.input[0].text;
  const outgoing=protocol==='codex'?codex:{
    jsonrpc:'2.0',id,method:'session/prompt',
    params:{sessionId:session,prompt:[{type:'text',text}]},
  };
  if (bytes(JSON.stringify(outgoing)+'\n')>maxFrame) return null;
  const job=Object.freeze({frame:JSON.stringify(outgoing)});
  known.set(job,{protocol,model,peer,session,id,digest:hex(text),stateScope:scope(expected),codex});
  return job;
}

function acpText(state, lines){
  let pieces=[], total=0, done=false, messageId;
  for (const line of lines) {
    if(typeof line!=='string'||bytes(line)>maxFrame||line.includes('\n')||done) return null;
    let r;
    try{r=JSON.parse(line)}catch{return null}
    if(!r||Array.isArray(r)||r.jsonrpc!=='2.0') return null;
    if(Object.hasOwn(r,'id')){
      if(r.id!==state.id||Object.hasOwn(r,'error')||Object.hasOwn(r,'method')
         ||r.result?.stopReason!=='end_turn') return null;
      done=true;
      continue;
    }
    const p=r.params,u=p?.update,c=u?.content;
    if(r.method!=='session/update'||p?.sessionId!==state.session||
       u?.sessionUpdate!=='agent_message_chunk'||c?.type!=='text'||
       typeof c.text!=='string'||!c.text.length) return null;
    // In this restricted fixture, chunks belong to exactly one message.
    // ACP v1 does not require the optional messageId and its chunks have no turnId.
    if(Object.hasOwn(u,'messageId')){
      if(!boundedId(u.messageId)||(messageId!==undefined&&messageId!==u.messageId)) return null;
      messageId=u.messageId;
    }
    total+=bytes(c.text);
    if(total>4096) return null;
    pieces.push(c.text);
  }
  return done&&pieces.length ? pieces.join('') : null;
}

export function collect(job, current, arriving) {
  const j=known.get(job);
  if(!j||!current||!arriving||!Array.isArray(arriving.lines)||arriving.lines.length>64||
      arriving.peer!==j.peer||current.protocol!==j.protocol||current.model!==j.model||
      current.peer!==j.peer||current.session!==j.session||current.id!==j.id) return null;
  const now=capsuleFrame(current.capsule,current.scope,j.session,j.id);
  if(!now||hex(now.params.input[0].text)!==j.digest) return null;
  const text=j.protocol==='codex'
    ?readTurn(j.codex,arriving.lines,j.stateScope,current.scope)?.text
    :acpText(j,arriving.lines);
  return text?{...j.stateScope,text}:null;
}
