// T16 laboratory only. No process spawn, transport, disk, auth or network.
// The caller supplies already framed, synthetic App Server traffic.
const localId = /^[a-z0-9][a-z0-9_.-]{0,63}$/;
const remoteId = /^[A-Za-z0-9_-]{1,128}$/;
const fields = ['project', 'revision', 'procedure', 'context', 'nextStep'];
const bounded = (s, n) => typeof s === 'string' && s.trim() !== '' && Buffer.byteLength(s) <= n;
const scopeOk = s => s && typeof s.project === 'string' && localId.test(s.project)
  && typeof s.revision === 'string' && localId.test(s.revision);

export function makeTurn(scope, capsule, threadId, requestId) {
  if (!scopeOk(scope) || !scopeOk(capsule)
      || Object.keys(capsule).sort().join(',') !== [...fields].sort().join(',')
      || !remoteId.test(typeof threadId === 'string' ? threadId : '')
      || !Number.isSafeInteger(requestId) || requestId < 1
      || scope.project !== capsule.project || scope.revision !== capsule.revision
      || !bounded(capsule.procedure, 1024) || !bounded(capsule.context, 4096)
      || !bounded(capsule.nextStep, 1024)) return null;
  const text = JSON.stringify(Object.fromEntries(fields.map(k => [k, capsule[k]])));
  if (Buffer.byteLength(text) > 8192) return null;
  return {method:'turn/start', id:requestId, params:{
    threadId, input:[{type:'text', text}]
  }};
}

export function readTurn(request, lines, originalScope, currentScope) {
  if (!request || !scopeOk(originalScope) || !scopeOk(currentScope)
      || originalScope.project !== currentScope.project || originalScope.revision !== currentScope.revision
      || !Array.isArray(lines) || lines.length > 64) return null;
  let turnId;
  let completed = false;
  let answer;
  try {
    const source = JSON.parse(request.params.input[0].text);
    if (source.project !== originalScope.project || source.revision !== originalScope.revision
        || request.method !== 'turn/start') return null;
    for (const line of lines) {
      if (!bounded(line, 8192) || line.includes('\n')) return null;
      const row = JSON.parse(line);
      if (!row || typeof row !== 'object' || Array.isArray(row) || completed) return null;
      if (Object.hasOwn(row, 'id')) {
        // This rejects both a wrong response and any server-initiated request.
        if (row.id !== request.id || turnId !== undefined || row.error || row.method
            || !remoteId.test(typeof row.result?.turn?.id === 'string' ? row.result.turn.id : '')) return null;
        turnId = row.result.turn.id;
        continue;
      }
      const p = row.params;
      if (!turnId || !p || p.threadId !== request.params.threadId) return null;
      switch (row.method) {
        case 'turn/started':
          if (p.turn?.id !== turnId) return null;
          break;
        case 'item/agentMessage/delta':
          if (p.turnId !== turnId) return null;
          break; // partial text is never returned
        case 'item/started':
          if (p.turnId !== turnId || !['userMessage','agentMessage','reasoning'].includes(p.item?.type)) return null;
          break;
        case 'item/completed':
          if (p.turnId !== turnId) return null;
          if (p.item?.type === 'agentMessage') {
            if (answer !== undefined || !bounded(p.item.text, 4096)) return null;
            answer = p.item.text;
          } else if (!['userMessage','reasoning'].includes(p.item?.type)) return null;
          break;
        case 'turn/completed':
          if (p.turn?.id !== turnId || p.turn.status !== 'completed' || answer === undefined) return null;
          completed = true;
          break;
        default: return null;
      }
    }
  } catch {
    return null;
  }
  return completed ? {project:originalScope.project, revision:originalScope.revision, turnId, text:answer} : null;
}
