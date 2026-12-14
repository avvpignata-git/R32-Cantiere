const {readFileSync}=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");
const assert=require("node:assert/strict");
const {test}=require("node:test");
const init=readFileSync(path.join(__dirname,"init.js"),"utf8");
const manifest=readFileSync(path.join(__dirname,"plugin.toml"),"utf8");
const namespace=["perimetro","pendenza","riscontro"].map(n=>"r33-lab/"+n+".json");
const readCase=id=>namespace.map(f=>JSON.parse(readFileSync(path.join(process.env.R33_STAGE,id,f),"utf8")));
const props={sessionId:"sim-1",directory:"/sintetica"};
const text="quindici giorni", method="Non modificare la sezione approvata.";
function host(records, pause) {
  let panel,view=null;
  const calls=[];
  const files=new Map(namespace.map((k,i)=>[k,JSON.stringify(records[i])]));
  const ctx={AddPanel(x){panel=x;},GetService(name) {
    if(name==="Workspace") return {async ReadFileAsync(file) {
      assert.ok(files.has(file)); calls.push(file);
      if(pause) await pause(file);
      return {text:files.get(file)};
    }};
    if(name==="Store") return {Memory:(_name,initial)=>{
      assert.equal(initial,null); return {Get:()=>view,Set:x=>{view=x}};
    }};
    throw Error("servizio non previsto");
  }};
  const box={module:{},require(name) {
    if(name==="@opencode/plugin")return {defineWindow:fn=>fn};
    if(name==="@opencode/ui")return {col:(_props,children)=>children,button:x=>x,text:x=>x};
    throw Error("modulo non previsto");
  }};
  vm.runInNewContext(init,box,{timeout:1000}); box.module.exports(ctx);
  return {render:p=>panel.render({},p),calls};
}
async function opened(h,p=props){await h.render(p)[0].onPress();return Array.from(h.render(p)).slice(1);}
test("stesso verbatim sui quattro originali proiettati, quattro loci reali distinti",async()=>{
  assert.match(manifest,/^contract = "1\.19"$/m);
  const expected=[
    ["word-corpo","Word: corpo",17,32,"body/0/after"],
    ["word-nota","Word: nota collegata",0,15,"body/0/linked-footnote/0"],
    ["pdf-1","PDF: pagina 1",18,33,1],
    ["pdf-2","PDF: pagina 2",18,33,2]];
  const loci=new Set();
  for(const [id,title,start,end,place] of expected) {
    const data=readCase(id);const h=host(data);const r=await opened(h);
    assert.deepEqual(r.slice(0,3),["Passo verificato nel banco",title,text]);
    assert.deepEqual(r.slice(4,6),[method,"Introduzione"]);
    const here=JSON.parse(r[3]);
    assert.deepEqual([here.start,here.end,here.story??here.page],[start,end,place]);
    assert.equal(here.unit,id.startsWith("word-")?"utf8-byte":"glyph");
    loci.add(r[3]); assert.deepEqual(h.calls,namespace);
    assert.ok(!JSON.stringify(data[1]).includes(text)); assert.ok(!JSON.stringify(data[1]).includes(method));
  }
  assert.equal(loci.size,4);
});
test("pratica estranea e revisione scaduta non leggono il riscontro",async()=>{
  for(const [key,value] of [["practice","estranea"],["revision","r2"]]) {
    const data=readCase("word-nota");data[1][key]=value;
    const h=host(data); const r=await opened(h);
    assert.equal(r[0],"Pendenza fuori perimetro");assert.ok(!r.includes(text));
    assert.deepEqual(h.calls,namespace.slice(0,2));
  }
});
test("ricevuta con identica citazione ma altra origine e ricevute alterate respinte",async()=>{
  const changes=[
    d=>{d[2]=readCase("word-corpo")[2];},
    d=>{d[2].locus.story="body/0/after";},
    d=>{d[2].method.instruction=method.slice(4);},
    d=>{d[2].method.section="Motivazione";},
    d=>{d[2].original_sha256="1".repeat(64);},
    d=>{d[2].projection_sha256="2".repeat(64);},
    d=>{d[2].practice="estranea";},
    d=>{d[2].revision="r2";}];
  for(const mutate of changes){
    const data=readCase("word-nota");mutate(data);
    const r=await opened(host(data)); assert.equal(r[0],"Riscontro non verificato");
    assert.ok(!r.includes(text));
  }
});
test("ricarico con etichetta esecutore diversa: identico incarico e cursore",async()=>{
  const data=readCase("pdf-2"),first=await opened(host(data));
  data[1].executor="sim-b";
  const second=await opened(host(data),{...props,sessionId:"sim-2"});
  assert.deepEqual(first.slice(0,-1),second.slice(0,-1));
  assert.deepEqual([first.at(-1),second.at(-1)],["sim-a","sim-b"]);
});
test("cambio sessione durante lettura: non apre né riutilizza il riscontro precedente",async()=>{
  let start,release;
  const started=new Promise(r=>{start=r});
  const wait=new Promise(r=>{release=r});
  const h=host(readCase("word-nota"),async file=>{if(file===namespace[1]){start();await wait;}});
  const old=h.render(props)[0].onPress();
  await started;
  const another={...props,sessionId:"sim-2"};
  assert.ok(!h.render(another).includes(text));
  release(); await old;
  assert.ok(!h.render(another).includes(text)); assert.deepEqual(h.calls,namespace.slice(0,2));
});
