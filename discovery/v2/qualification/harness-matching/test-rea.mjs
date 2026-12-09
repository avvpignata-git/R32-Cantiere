import assert from "node:assert/strict";
import {registerHooks} from "node:module";
import {existsSync} from "node:fs";

const root = new URL("./rea/src/", import.meta.url).href;
registerHooks({resolve(specifier, ctx, next) {
  if (ctx.parentURL?.startsWith(root) && /^\.{1,2}\//.test(specifier) && specifier.endsWith(".js")) {
    const target = new URL(specifier.replace(/\.js$/, ".ts"), ctx.parentURL);
    if (target.href.startsWith(root) && existsSync(target))
      return next(target.href, ctx);
  }
  return next(specifier,ctx);
}});
const {matchJavaScriptApplicationVersions: match} = await import(
  "./rea/src/domain/javascript/javascriptApplicationVersionKeys.ts");
const n=(node_id, mark) => ({
  node_id, kind:"javascript-module", identity:{strategy:"content-digest",sha256:mark},
  observations:[],
});
const left = [n("old","same")];
const unique = [n("sole","same")];
const ambiguous = [n("a","same"),n("b","same")];
const pick=(l,r)=>match(l,r).pairs.map(p=>[p.left.node_id,p.right.node_id,p.basis]);
assert.deepEqual(pick(left,unique), [["old","sole","exact-content-digest"]]);
assert.deepEqual(pick(left,ambiguous), []);
assert.deepEqual(pick(left,[...ambiguous].reverse()), []);
assert.deepEqual(pick(left,[n("z","diff")]), []);
assert.deepEqual(pick([n("b","same")],ambiguous), [["b","b","exact-node-identity"]]);
const result=match(left,ambiguous);
assert.deepEqual(result.candidatesForLeft.get("old"),["a","b"]);
console.log(JSON.stringify({unique:"sole",ambiguous_ab:null,ambiguous_ba:null,
  candidates:result.candidatesForLeft.get("old"),no_equal_key:null,later_exact_id:"b"}));
