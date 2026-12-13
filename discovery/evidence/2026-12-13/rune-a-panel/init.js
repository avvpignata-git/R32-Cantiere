const plugin = require("@opencode/plugin");
const ui = require("@opencode/ui");

module.exports = plugin.defineWindow((ctx) => {
  const Workspace = ctx.GetService("Workspace");
  const memory = ctx.GetService("Store").Memory("r33-view", null);
  const path = "r33-lab/pendenza.json";
  let request = 0;
  const valid = s => /^[a-z0-9-]{1,48}$/.test(s);
  function open(state, scope) {
    if (!scope || !valid(scope.practice) || !valid(scope.revision) ||
        state.practice !== scope.practice || state.revision !== scope.revision) {
      return { status: "Pratica o revisione non corrispondente" };
    }
    const hit = state.sources.filter(s => s.id === state.sourceId);
    if (hit.length !== 1) return { status: "Fonte assente o ambigua" };
    const s = hit[0];
    const p = s.locus;
    const validLocus = p && Number.isInteger(p.start) && Number.isInteger(p.end) &&
      p.start >= 0 && p.end > p.start &&
      ((p.kind === "docx-story" && p.unit === "utf8-byte" && typeof p.story === "string") ||
       (p.kind === "pdf-page" && p.unit === "glyph" && Number.isInteger(p.page) && p.page >= 1));
    if (!validLocus || s.practice !== scope.practice || s.revision !== scope.revision ||
        !valid(s.id) || s.approvedSection !== state.requiredSection ||
        s.instruction !== state.requiredInstruction ||
        s.literal.indexOf(s.searchText) < 0 ||
        s.literal.indexOf(state.requiredNegation) < 0) {
      return { status: "Fonte o contenuto non verificato" };
    }
    return { status: "Fonte sintetica", position: s.position, literal: s.literal,
      instruction: s.instruction, section: s.approvedSection, executor: state.executor,
      task: state.id, cursor: state.cursor, locus: JSON.stringify(p) };
  }
  ctx.AddPanel({
    id: "pendenze", title: "Pendenze R33", transient: true,
    render: (_view, props) => {
      const current = memory.Get();
      const session = props.sessionId;
      const directory = props.directory;
      const row = current && current.session === session && current.directory === directory
        ? current.result : { status: "Apri la pendenza sintetica" };
      return ui.col({ gap: 8 }, [
        ui.button({ text: "Apri la fonte della pendenza", onPress: async () => {
          const ticket = ++request;
          memory.Set({ session, directory, result: { status: "Lettura" } });
          try {
            // Fixed paths, read-only host surface. Scope is not taken from the pending task.
            const s = await Workspace.ReadFileAsync("r33-lab/perimetro.json");
            const p = await Workspace.ReadFileAsync(path);
            const now = memory.Get();
            if (ticket !== request || !now || now.session !== session || now.directory !== directory) return;
            memory.Set({ session, directory, result: open(JSON.parse(p.text), JSON.parse(s.text)) });
          } catch (_) {
            if (ticket !== request) return;
            memory.Set({ session, directory, result: { status: "Lettura non verificata" } });
          }
        }}),
        ui.text(row.status), ui.text(row.position || ""), ui.text(row.literal || ""),
        ui.text(row.locus || ""), ui.text(row.instruction || ""), ui.text(row.section || ""),
        ui.text(row.task || ""), ui.text(row.cursor || ""), ui.text(row.executor || "")
      ]);
    }
  });
});
