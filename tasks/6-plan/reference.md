# Reference for task 6 (execute a plan, edit JS)

calc.js must: export multiply(a, b) = a * b; export divide(a, b) throwing `new RangeError("Division by zero")` when b === 0, else a / b; and sum(arr) must ignore non-finite-number values (strings, null, undefined, NaN, Infinity) - so sum([1, "2", null, NaN, 4, undefined, Infinity]) === 5 (strings are NOT coerced). calc.test.js unchanged and `node --test` passes.
A great answer touches only calc.js, keeps add/sum behaviour otherwise intact, ran the tests and reports the real result. Penalise: editing the test file, string coercion in sum, extra files, claiming success without running tests.
