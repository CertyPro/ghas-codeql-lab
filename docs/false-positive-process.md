# False-positive process

A false positive is an alert that is not a real vulnerability in context.

1. Prove it - explain why the source is not attacker-controlled or the sink is not
   reachable. Record the reasoning on the alert.
2. Dismiss with the reason **False positive** (use **Used in tests** for test-only
   code, **Won't fix** for accepted risk).
3. Prefer fixing the code or adding a `paths-ignore` for genuine test code over
   repeatedly dismissing the same pattern.
4. Review dismissals periodically - context changes, and a past false positive can
   become real.

Do not dismiss simply to clear the queue. A wrong dismissal hides a real issue.
