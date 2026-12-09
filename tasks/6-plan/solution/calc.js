function add(a,b){return a+b}
function sum(a){let t=0;for(const x of a) if(typeof x==="number"&&Number.isFinite(x)) t+=x;return t}
function multiply(a,b){return a*b}
function divide(a,b){if(b===0) throw new RangeError("Division by zero");return a/b}
module.exports={add,sum,multiply,divide}
