import {statSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {join} from 'node:path';
import {maxResponseBytes} from './lab_json.mjs';
import {generate,scenarios,counterScenario,score} from './studio_fixture.mjs';
const [command,argument,filename]=process.argv.slice(2);
if(['build','build-v2'].includes(command)&&argument&&!filename){
  const format=x=>JSON.stringify(x,null,2)+'\n';
  const values=generate({extended:command==='build-v2'});
  for(const name of ['INPUT','CONTROL'])mkdirSync(join(argument,name),{recursive:true});
  for(const c of values.input)writeFileSync(join(argument,'INPUT',c.caseId+'.json'),format(c),{flag:'wx'});
  for(const c of values.oracle)writeFileSync(join(argument,'CONTROL',c.caseId+'.json'),format(c),{flag:'wx'});
}else if(command==='score'&&filename){
  const scenario=[...scenarios,counterScenario].find(x=>x.caseId===argument);
  const stat=statSync(filename);
  if(!scenario||!stat.isFile()||stat.size>maxResponseBytes)process.exit(2);
  let raw;
  try{
    raw=new TextDecoder('utf-8',{fatal:true,ignoreBOM:true}).decode(readFileSync(filename));
  }catch{process.exit(2);}
  const result=score(raw,scenario);
  console.log(JSON.stringify(result));
  if(!result.eligible)process.exitCode=1;
}else process.exitCode=2;
