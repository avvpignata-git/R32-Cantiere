// Test preview only. Cannot log in, send a prompt or call a provider.
import {makeTurn} from './wire.mjs';

const demoScope = Object.freeze({project:'demo-a', revision:'v2'});
const demoContext = 'Regola studio | Specialista | Materia | Progetto A | Quesito | Fonte locale | Controlla «È qui» | Nota di prova';

export function plusPreview(scope, capsule) {
  const request = makeTurn(scope, capsule, 'r33_preview_only', 1);
  if (!request || scope.project !== demoScope.project || scope.revision !== demoScope.revision
      || capsule.procedure !== 'P2' || capsule.context !== demoContext
      || capsule.nextStep !== 'Confronta la nota') return null;
  const prompt = [
    'Unica prova R33 con dati inventati. Non usare strumenti, rete, file, progetti o connettori.',
    'Dal JSON seguente leggi procedure e nextStep. Se context contiene esattamente il segmento «Nota di prova»,',
    'rispondi solo con tre campi separati da |: procedure, nextStep, OK. In caso contrario rispondi solo NO.',
    request.params.input[0].text
  ].join('\n');
  return {prompt, expected:[capsule.procedure,capsule.nextStep,'OK'].join('|'), scope:demoScope};
}

export function acceptsPreview(preview, currentScope, output) {
  return !!preview && !!currentScope && currentScope.project === preview.scope.project
    && currentScope.revision === preview.scope.revision && typeof output === 'string'
    && output === preview.expected;
}
