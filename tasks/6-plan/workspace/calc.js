function add(a, b) { return a + b; }
function sum(arr) {
  let t = 0;
  for (const x of arr) t += x;
  return t;
}
module.exports = { add, sum };
