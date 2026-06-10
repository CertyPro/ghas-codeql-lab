# Custom queries

CodeQL is a query language, so you can write your own checks. Custom queries are
authored and tested with the CodeQL CLI / VS Code extension, then referenced from a
config or pack. They do not run from this README; this is an illustration.

Example skeleton (`example.ql`):

```ql
/**
 * @name Hardcoded training token
 * @description Flags the Certy training token literal.
 * @kind problem
 * @problem.severity warning
 * @id certy/hardcoded-training-token
 */
import javascript

from StringLiteral s
where s.getValue().regexpMatch("GHAS_TRAINING_FAKE_TOKEN_DO_NOT_USE_[0-9]+")
select s, "Training token literal found."
```

For the exam, understand that custom queries exist, are written in CodeQL, and are
delivered via query suites or packs - you do not need to author one from memory.
