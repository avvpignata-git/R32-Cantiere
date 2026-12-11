// Laboratory only: the sole child is the fixed test peer in this directory.
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {makeTurn,readTurn} from './wire.mjs';
const peer = fileURLToPath(new URL('./pipe_fixture.mjs',import.meta.url));
export function runLab(capsule, expected, scopeAfter, metrics) {
  const request = makeTurn(expected,capsule,'fixture_thread',1);
  if (!request) return null;
  const bytes = JSON.stringify(request)+'\n';
  metrics.writes += 1;
  metrics.sent = bytes;
  const child = spawnSync(process.execPath,[peer],{
    input:bytes, timeout:2500, maxBuffer:65536, env:{LC_ALL:'C'}, windowsHide:true
  });
  if (child.error || child.status !== 0 || !Buffer.isBuffer(child.stdout)
      || child.stdout.length>65536) return null;
  let output;
  try { output = new TextDecoder('utf-8',{fatal:true}).decode(child.stdout); }
  catch { return null; }
  if (!output.endsWith('\n')) return null;
  const rows = output.slice(0,-1).split('\n');
  metrics.receivedFrames = rows.length;
  return readTurn(request,rows,expected,scopeAfter());
}
