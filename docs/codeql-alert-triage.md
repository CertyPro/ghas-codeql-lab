# CodeQL alert triage

For each code scanning alert:

1. **Read the path** - CodeQL shows the data flow from source (user input) to sink
   (the dangerous operation). Follow it to understand why it is flagged.
2. **Confirm true or false positive** - is the source actually attacker-controlled
   and the sink actually reached?
3. **Decide the fix** - address the root cause (escape output, parameterise a
   query, stop logging the secret), not just the symptom.
4. **Verify** - once merged, the alert moves to **Fixed** on the next scan.
5. **If dismissing** - choose the correct reason: **False positive**, **Used in
   tests**, or **Won't fix**, and add a note.

Severity helps you order work, but reachability and exploitability decide real
priority.
