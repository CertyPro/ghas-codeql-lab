# Query suites

A query suite is a named set of CodeQL queries that run together.

- **default** - the standard suite; balanced for low noise. Used by default setup.
- **security-extended** - the default plus more security queries (more findings,
  slightly more noise). Selected in `../config/codeql-config.yml`.
- **security-and-quality** - security-extended plus code-quality queries.

Choose a suite with the `queries:` key in the config file or the `queries` input on
`codeql-action/init`. Start with default, move to security-extended once the team
can handle the volume.
