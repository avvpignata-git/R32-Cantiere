const { createHash } = require("node:crypto");

function canonical(v) {
  if (Array.isArray(v)) return "[" + v.map(canonical).join(",") + "]";
  if (v !== null && typeof v === "object") {
    return "{" + Object.keys(v).sort().map(k => JSON.stringify(k) + ":" + canonical(v[k])).join(",") + "}";
  }
  return JSON.stringify(v);
}

const inputs = [
  ["unicode-ordered", '{"a":3,"𐀀":2,"":1}', true],
  ["unicode-reordered", '{"":1,"a":3,"𐀀":2}', true],
  ["array-order", '{"b":[3,1,2],"a":true}', true],
  ["array-reordered", '{"b":[1,2,3],"a":true}', true],
  ["integer-like-keys", '{"2":2,"10":10,"1":1}', true],
  ["strings-and-controls", String.raw`{"ñ":"🧪","u":"line\n\u0001\\\""}`, true],
  ["whole-int", '{"n":1}', true],
  ["whole-float", '{"n":1.0}', false],
];
const results = inputs.map(([name,input,matches]) => {
  const serialized = canonical(JSON.parse(input));
  return { name, input, matches, serialized, sha256: createHash("sha256").update(serialized).digest("hex") };
});
console.log(JSON.stringify(results, null, 2));
