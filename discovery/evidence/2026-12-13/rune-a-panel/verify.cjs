const {readFileSync}=require("node:fs");
const {join}=require("node:path");
const vm=require("node:vm");
const assert=require("node:assert/strict");
const {test}=require("node:test");
const path=n=>join(__dirname,n);
const manifest=readFileSync(path("plugin.toml"),"utf8");
const init=readFileSync(path("init.js"),"utf8");

function launch(state,scope) {
  let panel,view=null;
  const calls=[];
  const files={"r33-lab/pendenza.json":state,"r33-lab/perimetro.json":scope};
  const ctx={AddPanel(x){panel=x;},GetService(name){
    if(name==="Workspace")return {ReadFileAsync:async p=>{calls.push(p);return {text:JSON.stringify(files[p])}}};
    if(name==="Store")return {Memory:(key,initial)=>{assert.equal(initial,null);return {Get:()=>view,Set:x=>{view=x}}}};
    throw Error("unexpected service");
  }};
  const box={module:{},require(name){
    if(name==="@opencode/plugin")return {defineWindow:fn=>fn};
    if(name==="@opencode/ui")return {col:(_props,children)=>children,button:p=>p,text:x=>x};
    throw Error("unexpected module");
  }};
  vm.runInNewContext(init,box,{timeout:1000});
  box.module.exports(ctx);
  return {panel,calls};
}
const readFixture=n=>JSON.parse(readFileSync(path("demo-workspace/r33-lab/"+n+".json"),"utf8"));
const current=readFixture("perimetro");
const state=readFixture("pendenza");
const props={sessionId:"sim1",directory:"/fixture-a"};
const {literal,instruction,approvedSection}=state.sources[0];
const sources=state.sources;
async function opened(h,p=props){await h.panel.render({},p)[0].onPress();return h.panel.render({},p).slice(1);}
test("manifest and exact typed choice among four repeated snippets",async()=>{
  assert.match(manifest,/^contract = "1\.19"$/m);
  const h=launch(state,current),r=await opened(h);
  for(const v of ["Word: nota 1",literal,instruction,approvedSection,JSON.stringify(sources[1].locus)])assert.ok(r.includes(v));
  assert.ok(!r.includes("Word: corpo"));
  assert.deepEqual(h.calls,["r33-lab/perimetro.json","r33-lab/pendenza.json"]);
});
test("stale revision and foreign practice are rejected",async()=>{
  for(const scope of [{...current,revision:"r2"},{...current,practice:"estranea"}]){
    const r=await opened(launch(state,scope));
    assert.ok(r.includes("Pratica o revisione non corrispondente"));
    assert.ok(!r.includes(literal));
  }
});
test("same work and cursor after simulated reload with a different executor",async()=>{
  const a=await opened(launch(state,current)),b=await opened(launch({...state,executor:"sim-b"},current));
  for(const x of ["pendenza-1","verifica-prove",literal])assert.ok(a.includes(x)&&b.includes(x));
  assert.ok(a.includes("sim-a")&&b.includes("sim-b"));
});
test("another displayed session cannot reuse the previous preview",async()=>{
  const h=launch(state,current);
  await opened(h);
  assert.ok(!h.panel.render({}, {...props,sessionId:"sim2"}).includes(literal));
});
test("multiple matching ids or shortened negation do not produce a preview",async()=>{
  assert.ok((await opened(launch({...state,sources:[...sources,sources[1]]},current))).includes("Fonte assente o ambigua"));
  const short=sources.map(s=>s.id==="word-nota"?{...s,literal:"Decorrono quindici giorni."}:s);
  assert.ok((await opened(launch({...state,sources:short},current))).includes("Fonte o contenuto non verificato"));
});
