// Laboratory response intake: native JSON grammar, then source-level key checks.
export const maxResponseBytes = 8192;
const maxDepth = 32;
const whitespace = c => c === ' ' || c === '\t' || c === '\n' || c === '\r';
export function parseLabResponse(input){
  if(typeof input!=='string'||input.length>maxResponseBytes||
     Buffer.byteLength(input,'utf8')>maxResponseBytes)
    return {reason:'invalid-output'};
  let value;
  try { value=JSON.parse(input); }
  catch { return {reason:'invalid-output'}; }
  // With grammar already checked, a string followed by ':' must be an object key.
  // Check decoded keys within each object, never across sibling objects.
  const scopes=[];
  for(let i=0;i<input.length;i++){
    const c=input[i];
    if(c==='{'||c==='['){
      if(scopes.length>=maxDepth)return {reason:'output-depth'};
      scopes.push(c==='{'?new Set():null);
    }else if(c==='}'||c===']'){
      scopes.pop();
    }else if(c==='"'){
      const start=i++;
      while(input[i]!=='"'){
        if(input[i]==='\\')i++;
        i++;
      }
      let j=i+1;
      while(whitespace(input[j]))j++;
      if(input[j]!==':')continue;
      const key=JSON.parse(input.slice(start,i+1));
      const known=scopes.at(-1);
      if(known.has(key))return {reason:'duplicate-json-key'};
      known.add(key);
    }
  }
  return {value};
}
