const test = require('node:test')
const assert = require('node:assert')

// A trivial dependency-free smoke test so CI has something to run.
test('math sanity', () => {
  assert.strictEqual(1 + 1, 2)
})
