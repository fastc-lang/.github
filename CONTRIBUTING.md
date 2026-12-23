# Contributing to fastC projects

Thanks for your interest in contributing. This guide applies to every fastc-lang repository that doesn't have its own CONTRIBUTING.md. Where a repository has its own guide (the [compiler](https://github.com/fastc-lang/fastC/blob/main/CONTRIBUTING.md) does), follow that one first.

fastC is a small systems language that compiles to readable C11, with capability-typed I/O, mandatory contracts and no executable build scripts. The public projects are:

- **Compiler and tooling:** [fastC](https://github.com/fastc-lang/fastC): compiler, formatter, LSP and MCP server.
- **Planned standard library (`fastc-core`):** [cli](https://github.com/fastc-lang/fastc-core-cli), [log](https://github.com/fastc-lang/fastc-core-log), [json](https://github.com/fastc-lang/fastc-core-json), [toml](https://github.com/fastc-lang/fastc-core-toml), [http](https://github.com/fastc-lang/fastc-core-http), [uuid](https://github.com/fastc-lang/fastc-core-uuid), [base64](https://github.com/fastc-lang/fastc-core-base64), [time](https://github.com/fastc-lang/fastc-core-time), [crypto-primitives](https://github.com/fastc-lang/fastc-core-crypto-primitives), [regex](https://github.com/fastc-lang/fastc-core-regex) and [sqlite](https://github.com/fastc-lang/fastc-core-sqlite). Six work today via the compiler prelude; base64, uuid, crypto-primitives, regex and sqlite are not implemented yet, and none of the repos contains code yet ([fastC#65](https://github.com/fastc-lang/fastC/issues/65)).

## When contributions open

**Outside pull requests are welcome now**, to the compiler and to `fastc-core`. Start with an issue labelled [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or [`contributor-ready`](https://github.com/search?q=org%3Afastc-lang+label%3Acontributor-ready+is%3Aissue+is%3Aopen&type=issues), and comment on it to claim it before you start. Bug reports, documentation gaps, design feedback on issues and [RFCs](https://github.com/fastc-lang/fastC/tree/main/docs/rfcs) are welcome too. The core team is also landing the verification work, which reshapes the compiler's foundations, so for larger compiler changes ask in the issue first. See [DIRECTION.md](https://github.com/fastc-lang/fastC/blob/main/DIRECTION.md) for where the language is going.

## Ways to contribute

You don't need to be a compiler engineer. Good starting points:

| Area | What you add | Where |
|---|---|---|
| Agent integrations | MCP setup that works in a given coding agent, the cheatsheet as an Agent Skill, editor support | Issues labelled [`agent-compat`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-compat) and [`integration`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aintegration) |
| Standard library | A fix or feature in a `fastc-core` module, or bringing one up to the bar in [docs/ecosystem.md](https://github.com/fastc-lang/fastC/blob/main/docs/ecosystem.md) | The module's repository |
| Docs and examples | Corrections, a worked example, a benchmark | [`documentation/`](https://github.com/fastc-lang/fastC/tree/main/documentation) and [`examples/`](https://github.com/fastc-lang/fastC/tree/main/examples) in the compiler repo |
| Compiler | Diagnostics, codegen, contract tiers, targets | [fastC](https://github.com/fastc-lang/fastC) |

## Picking an issue

Look for these labels across the org:

- [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues): small and self-contained, with the files to change named. The best place to start.
- [`contributor-ready`](https://github.com/search?q=org%3Afastc-lang+label%3Acontributor-ready+is%3Aissue+is%3Aopen&type=issues): well-scoped for an outside contributor. Comment to claim one.
- [`help wanted`](https://github.com/search?q=org%3Afastc-lang+label%3A%22help+wanted%22+is%3Aissue+is%3Aopen&type=issues): maintainers would welcome a contribution.
- `agent-compat`: making coding agents write correct fastC.
- `integration`: connecting fastC to an editor, coding agent or build tool.
- [`research`](https://github.com/search?q=org%3Afastc-lang+label%3Aresearch+is%3Aissue+is%3Aopen&type=issues): open questions, mostly about verification. Design feedback is welcome now.
- `benchmark`: comparisons with other languages, measured reproducibly.

Not sure where to begin? The [organisation profile](https://github.com/fastc-lang) groups open issues into tracks (standard library, agents and editors, benchmarks, verification research, docs) and suggests a second project. Our curated lists, [awesome-safe-systems-languages](https://github.com/fastc-lang/awesome-safe-systems-languages) and [awesome-verified-compilers](https://github.com/fastc-lang/awesome-verified-compilers), accept pull requests now.

Issues without `help wanted` usually need a maintainer decision or access to release credentials. You're welcome to comment on them, but please check before starting a PR.

## Claiming an issue

Comment on the issue to say you're working on it, so two people don't do the same work. If you stop, say so in a comment. If a claimed issue has had no activity for two weeks, it's fine to ask whether you can pick it up.

## Making a change

1. Fork the repository and create a branch from the default branch, named after the issue, for example `fix/42-lsp-hover`.
2. Keep the change focused on one issue. Small PRs get reviewed faster.
3. Run the project's build, test, lint and format commands before you push (for the compiler: `cargo fmt`, `cargo clippy` and `cargo test`). They match what CI runs.
4. Add or update tests for behaviour you change.
5. Open a pull request that links the issue (`Fixes #42`) and says how you tested it. CI must pass before merge.

Commit messages should say what changed and why, in plain English. If you used a coding agent, that's fine (fastC is designed for it): you're responsible for understanding and standing behind every line in the PR.

## Credit

Every PR gets a review from a maintainer, and contributors are credited in the release notes and on the contributors wall on the [organisation profile](https://github.com/fastc-lang).

Once you have a merged pull request in a public fastc-lang repository, you can add yourself to [fastC talent](https://github.com/fastc-lang/talent) ([how to join](https://github.com/fastc-lang/talent/blob/main/JOINING.md)); your page links your merged pull requests. For more ways to make your work count, read [Standing out as a fastC contributor](STANDING-OUT.md).

## Design questions and ideas

Language changes need a design discussion before code. Start a thread in [Ideas](https://github.com/fastc-lang/fastC/discussions/categories/ideas), especially for anything touching capabilities, contracts or the package model, since those are the properties fastC promises to hold.

## Questions

Ask in [Q&A](https://github.com/fastc-lang/fastC/discussions/categories/q-a). There are no silly questions.

## Security

Never report a security problem in a public issue, pull request or discussion. Open the affected repository's **Security** tab and choose **Report a vulnerability**, or email security@fastc-lang.com.

This matters especially for anything that bypasses a capability check, lets code run at build time, or breaks the content hashing of vendored dependencies: those are vulnerabilities, so please report them privately.

## Code of conduct

Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Licence

By contributing, you agree that your contributions are licensed under the licence of the repository you're contributing to.
