# Labs

Work in your own public copy. The matrix workflow scans both apps on push.

1. **Default setup** - enable code scanning default setup from Settings, observe the
   generated workflow and the first scan.
2. **Advanced setup** - compare with `codeql-matrix.yml` (this repo's active scan).
3. **Languages** - note JavaScript and Python need no build; review which languages
   need one.
4. **Query suites** - run `codeql-custom.yml` (manual) which uses
   `security-extended`; compare the alert count with the default.
5. **Analyse an alert** - open a code scanning alert and follow the source-to-sink
   path.
6. **Dismiss a false positive** - practise the dismissal reasons (see
   `docs/false-positive-process.md`).
7. **Fix an alert** - fix the reflected XSS (escape output / send text) and the
   clear-text logging (stop logging the password); confirm the alerts close.
8. **SARIF** - read `docs/codeql-configuration-notes.md` on how results are uploaded.
9. **Alerts in pull requests** - open a PR with a fix and watch code scanning report
   on the PR.
10. **Default vs advanced** - write a short note on when you would choose each.

Solutions are in [`../solutions/`](../solutions/).
