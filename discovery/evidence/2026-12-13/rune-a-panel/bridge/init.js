const plugin = require("@opencode/plugin");
const ui = require("@opencode/ui");

const ROOT = "r33-lab/";
const word = (story,start,end) => ({kind:"docx-story", story, unit:"utf8-byte", start,end});
const pdf = page => ({kind:"pdf-page", page, unit:"glyph", start:18,end:33});
const anchor = {
  "word-corpo": ["word", "Word: corpo", word("body/0/after",17,32)],
  "word-nota": ["word", "Word: nota collegata", word("body/0/linked-footnote/0",0,15)],
  "pdf-1": ["pdf", "PDF: pagina 1", pdf(1)],
  "pdf-2": ["pdf", "PDF: pagina 2", pdf(2)]
};
const id = s => typeof s === "string" && /^[a-z0-9-]{1,48}$/.test(s);
const hash = s => typeof s === "string" && /^[a-f0-9]{64}$/.test(s);
const exact = (a,b) => !!a && !!b && Object.keys(a).length === Object.keys(b).length &&
  Object.keys(b).every(k => Object.hasOwn(a,k) && a[k] === b[k]);

module.exports = plugin.defineWindow(ctx => {
  const workspace = ctx.GetService("Workspace");
  const memory = ctx.GetService("Store").Memory("r33-linked-view", null);
  const read = async file => JSON.parse((await workspace.ReadFileAsync(ROOT + file)).text);
  let request=0;
  let active;
  ctx.AddPanel({id:"pendenze",title:"Pendenze R33 (banco)",transient:true,render:(_view,props) => {
    const {sessionId:session,directory}=props;
    if (!active || active.session!==session || active.directory!==directory) {
      ++request;
      active={session,directory};
      memory.Set(null);
    }
    const row=memory.Get() ?? {status:"Apri la pendenza sintetica"};
    return ui.col({gap:8},[
      ui.button({text:"Mostra il passo verificato",onPress:async() => {
        if (active.session!==session || active.directory!==directory) return;
        const ticket=++request;
        const current=()=>ticket===request;
        memory.Set({status:"Lettura"});
        try {
          const s=await read("perimetro.json");
          if (!current()) return;
          const p=await read("pendenza.json");
          if (!current()) return;
          if (!id(s.practice) || !id(s.revision) || p.practice!==s.practice || p.revision!==s.revision ||
              !id(p.id) || !id(p.executor) || !id(p.cursor) || !id(p.sourceId) || !Object.hasOwn(anchor,p.sourceId)) {
            memory.Set({status:"Pendenza fuori perimetro"}); return;
          }
          const [document,position,locus]=anchor[p.sourceId];
          const r=await read("riscontro.json");
          if (!current()) return;
          const ref=s.documents?.[document];
          if (!ref || !hash(ref.original_sha256) || !hash(ref.projection_sha256) ||
              r.original_sha256!==ref.original_sha256 || r.projection_sha256!==ref.projection_sha256 ||
              r.extractor!==ref.extractor || r.practice!==s.practice || r.revision!==s.revision ||
              r.id!==p.sourceId || r.document!==document || !exact(r.locus,locus) ||
              r.literal!=="quindici giorni" || !exact(r.method,s.method)) {
            memory.Set({status:"Riscontro non verificato"}); return;
          }
          memory.Set({status:"Passo verificato nel banco", position, literal:r.literal,
            locus:JSON.stringify(r.locus),method:r.method.instruction,section:r.method.section,
            task:p.id, cursor:p.cursor, executor:p.executor});
        } catch (_) {
          if (current()) memory.Set({status:"Lettura non verificata"});
        }
      }}),
      ui.text(row.status),ui.text(row.position??""),ui.text(row.literal??""),ui.text(row.locus??""),
      ui.text(row.method??""),ui.text(row.section??""),ui.text(row.task??""),ui.text(row.cursor??""),
      ui.text(row.executor??"")
    ]);
  }});
});
