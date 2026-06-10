# CodeQL configuration notes

## Default vs advanced setup
- **Default setup** - enable from Settings > Code security with a few clicks. GitHub
  picks languages and queries and maintains the workflow. Best for getting started.
- **Advanced setup** - a workflow file you control (`codeql-*.yml` here). Needed for
  custom build steps, config files, custom query suites, or matrix builds.

You use one or the other per repository, not both for the same language.

## Build behaviour
- Interpreted languages (JavaScript/TypeScript, Python, Ruby) need no build.
- Compiled languages (Java, C/C++, C#, Go, Swift) need a build: `autobuild`, or
  explicit build steps when autobuild cannot infer it.

## Results
- CodeQL uploads **SARIF**, which GitHub renders as code scanning alerts in the
  Security tab and inline on pull requests.
- You can also upload third-party SARIF from other tools to the same place.
