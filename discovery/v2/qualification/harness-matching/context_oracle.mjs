import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const [raw,controls,empty] = new TextDecoder('utf-8',{fatal:true})
  .decode(readFileSync(process.argv[2])).split('\n');
assert.equal(empty,'');
const packet=JSON.parse(raw);
assert.deepEqual(Object.keys(packet),['schema','project','layers','sources']);
assert.equal(packet.project,'demo-a');
assert.equal(packet.layers.length,7);
assert.equal(packet.layers[1].text,'Test "sì" | no');
assert.equal(packet.layers[2].text,'Riga 1\r\nRiga 2\tFine');
assert.equal(packet.layers[6].text,'"}],"project":"ALTRO","layers":[{"text":"LITERALE');
assert.deepEqual(packet.sources,[{id:'local',text:'Estratto\\"\n\tÈ'}]);
assert.equal(JSON.parse(controls),Array.from({length:32},(_,i)=>String.fromCodePoint(i)).join(''));
console.log('Node: delimiters stayed literal; exact source and C0 round trip.');
