import {makeTurn} from './wire.mjs';
import {readFileSync} from 'node:fs';
const fixture=(readFileSync('optional.jsonl','utf8').split('\n')[0]);
const make=(xs) => {
  const at=fixture.lastIndexOf(',"sources":'); if(at<0) throw Error('sources delimiter');
  const context=fixture.slice(0,at)+',"sources":'+JSON.stringify(xs)+'}';
  if(JSON.parse(context).sources.length!==xs.length) throw Error('sources');
  const scope={project:'demo-a',revision:'v2'};
  return makeTurn(scope,{...scope,procedure:'P2',context,nextStep:'Riscontra la citazione'},'fixture_thread',1).params.input[0].text;
};
for(const xs of [[],[{id:'x1',text:'1'.repeat(320)}],[{id:'x2',text:' hello!!'.repeat(40)}]]) console.log(make(xs));
