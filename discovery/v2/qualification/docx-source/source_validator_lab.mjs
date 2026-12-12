// Synthetic Source Validator contract. No professional text or model calls.
import {evaluate} from './citation_quality.mjs';
import {createHash} from 'node:crypto';
const hash = /^[a-f0-9]{64}$/u;
const roles=Object.freeze({
  'source-validator':Object.freeze(['lab-citations','lab-review'])
});
function sha(value){return createHash('sha256').update(value,'utf8').digest('hex');}
function iso(value){
  if(typeof value!=='string'||!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/u.test(value))return false;
  const n=Date.parse(value);
  return Number.isFinite(n)&&new Date(n).toISOString()===value;
}
export function select({role,manifest,loaded,asOf}){
  if(role!=='source-validator')return {ok:false,reason:'wrong-role'};
  if(!iso(asOf)||!Array.isArray(manifest)||!Array.isArray(loaded))return {ok:false,reason:'invalid-input'};
  const needed=roles[role], refs=[];
  for(const key of needed){
    const pinned=manifest.filter(s=>s?.key===key);
    const supplied=loaded.filter(s=>s?.key===key);
    if(pinned.length!==1||supplied.length!==1)return {ok:false,reason:'missing-or-ambiguous-source'};
    const [p]=pinned, [s]=supplied;
    if(p.use!=='current' || typeof p.revision!=='string'||!p.revision||
       !iso(p.effective)||p.effective>asOf||typeof p.digest!=='string'||!hash.test(p.digest)||
       s.revision!==p.revision||s.use!=='current'||typeof s.body!=='string'||sha(s.body)!==p.digest)
      return {ok:false,reason:'not-current-source'};
    refs.push({key,revision:p.revision,digest:p.digest,effective:p.effective});
  }
  return {ok:true,refs};
}
export function examine(input,{path,expected}){
  const selection=select(input);
  if(!selection.ok)return {status:'not-verified',reason:selection.reason};
  const {eligible,gates}=evaluate({path,expected});
  if(!eligible)return {status:'not-verified',reason:'citation-not-evidenced',gates};
  return {status:'verified-fixture',references:selection.refs,gates};
}
