const a = JSON.stringify(JSON.parse('{"n":1.0}'));
const b = JSON.stringify(JSON.parse('{"n":1}'));
if (a !== b || a !== '{"n":1}') throw new Error("unexpected ECMAScript number serialization");
console.log("ECMAScript:", a, b);
