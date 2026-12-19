<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/fastc-lang/.github/main/profile/assets/wordmark-dark.png">
    <img src="https://raw.githubusercontent.com/fastc-lang/.github/main/profile/assets/wordmark-light.png" alt="fastC" width="440">
  </picture>
</p>

<p align="center"><b>A systems language for verifiable AI-generated software.</b><br>
Specify once. Generate freely. Verify independently.</p>

<p align="center">
  <a href="https://www.fastc-lang.com">fastc-lang.com</a> ·
  <a href="https://docs.fastc-lang.com/">Docs</a> ·
  <a href="https://github.com/fastc-lang/fastC/discussions">Discussions</a> ·
  <a href="mailto:support@fastc-lang.com">support@fastc-lang.com</a>
</p>

---

**[fastC](https://github.com/fastc-lang/fastC)** compiles to readable C11 and refuses to run anything at build time. Capabilities (`fs.read`, `net.connect`) are typed function arguments, so a function with no capability argument cannot do I/O. Public APIs carry `@requires` and `@ensures` contracts that the compiler discharges through three tiers: syntactic, Z3, and runtime. A reviewer can tell what a function is allowed to do by reading its signature.

### fastC 2.0: verification (in progress)

1.0 checks contracts with a syntactic tier, an opt-in Z3 tier and a runtime trap. **2.0 makes verification the centre of the language**, aiming for the most practical correctness per millisecond, per megabyte and per dollar, so that even inexpensive models produce verified code when the compiler gives precise feedback. In progress:

- `fastc prove --json` with stable obligation IDs, **counterexamples** and suggested repairs
- **bit-precise** integer reasoning
- verification levels V0–V3
- **refinement types** (`type Port = u16 where self > 0`), loop invariants and ghost code
- **spec files** with many interchangeable implementations

The plan borrows ideas, not code, from Anthropic's research language [Rattle](https://github.com/anthropics/rattle). Track it on the [milestones](https://github.com/fastc-lang/fastC/milestones).

### Why a new language

C is everywhere and unsafe. Rust is safe and slow to compile. Zig is close but runs build scripts. Go ships a 2 MB hello world. None of them make capability-based I/O a first-class type, and none forbid executable build scripts at the language level. fastC picks four properties and holds them:

1. **Capabilities are typed function arguments**, not ambient authority.
2. **Contracts on public APIs are mandatory**, lowered to runtime asserts and SMT-proven where possible.
3. **No executable build steps and no central registry.** Dependencies are vendored and content-hashed.
4. **The compile-time budget is enforced in CI**, not aspirational.

A hello world binary is **53 KB** stripped. Cross-compile to eight targets with one flag via `zig cc`. The full comparison with C, Rust, Zig and Go is in the [rubric](https://docs.fastc-lang.com/why/rubric/), with [benchmarks](https://docs.fastc-lang.com/why/benchmarks/).

### What we build

| repo | what it is | status |
|---|---|---|
| **[fastC](https://github.com/fastc-lang/fastC)** | The compiler, formatter, LSP and MCP server. Rust workspace, emits C11. | 1.0 feature-complete; 2.0 in progress |
| **[fastc-core-cli](https://github.com/fastc-lang/fastc-core-cli)** | Argv access and flag parsing. | Works via the compiler prelude (`use cli::*`); repo has no code yet |
| **[fastc-core-log](https://github.com/fastc-lang/fastc-core-log)** | Structured leveled logging. | Works via the compiler prelude (`use log::*`); repo has no code yet |
| **[fastc-core-json](https://github.com/fastc-lang/fastc-core-json)** | JSON encoder and integer-field decoder. | Works via the compiler prelude (`use json::*`); repo has no code yet |
| **[fastc-core-toml](https://github.com/fastc-lang/fastc-core-toml)** | Read-only flat-table TOML parser. | Works via the compiler prelude (`use toml::*`); repo has no code yet |
| **[fastc-core-http](https://github.com/fastc-lang/fastc-core-http)** | HTTP/1.1 client, gated on `CapNetConnect`. | Works via the compiler prelude (`use http::*`); repo has no code yet |
| **[fastc-core-uuid](https://github.com/fastc-lang/fastc-core-uuid)** | UUID v4 generation and parsing (RFC 4122). | **Not implemented yet** (planned, [#65](https://github.com/fastc-lang/fastC/issues/65)) |
| **[fastc-core-base64](https://github.com/fastc-lang/fastc-core-base64)** | Base64 encoding and decoding (RFC 4648). | **Not implemented yet** (planned, [#65](https://github.com/fastc-lang/fastC/issues/65)) |
| **[fastc-core-time](https://github.com/fastc-lang/fastc-core-time)** | Wall-clock time helpers. | Only `time::now`, via the prelude; the rest is planned ([#72](https://github.com/fastc-lang/fastC/issues/72)) |
| **[fastc-core-crypto-primitives](https://github.com/fastc-lang/fastc-core-crypto-primitives)** | SHA-256, HMAC-SHA-256, constant-time compare, secure random. | **Not implemented yet** (planned, [#65](https://github.com/fastc-lang/fastC/issues/65)) |
| **[fastc-core-regex](https://github.com/fastc-lang/fastc-core-regex)** | Thompson NFA regex engine: no backreferences, linear time. | **Not implemented yet** (planned, [#65](https://github.com/fastc-lang/fastC/issues/65)) |
| **[fastc-core-sqlite](https://github.com/fastc-lang/fastc-core-sqlite)** | SQLite bindings via FFI to system libsqlite3, cap-typed file I/O. | **Not implemented yet** (planned, [#65](https://github.com/fastc-lang/fastC/issues/65)) |

The `fastc-core` repos are the planned standard library. **None of them contains code yet** (their `v0.1.0` releases included). Six modules work today through the compiler's built-in prelude; base64, uuid, crypto-primitives, regex and sqlite are not implemented yet ([fastC#65](https://github.com/fastc-lang/fastC/issues/65)). The repos become installable with `fastc add` once the code moves out of the prelude and the vendor flow lands.

### Try it

```bash
git clone https://github.com/fastc-lang/fastC.git
cd fastC
cargo install --path crates/fastc

fastc new my_project
cd my_project
fastc run
```

Then read [Getting started](https://docs.fastc-lang.com/getting-started/), the [language guide](https://docs.fastc-lang.com/language/) and the [CLI reference](https://docs.fastc-lang.com/cli/).

### Contribute

> **Outside pull requests open after the 2.0 release.** Until then, bug reports, design feedback and [RFCs](https://github.com/fastc-lang/fastC/tree/main/docs/rfcs) are welcome, and every planned item is a public issue. Issues labelled [`contributor-ready`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Acontributor-ready) are scoped for when contributions open.

Everything is open source under MIT, and contributions are welcome. You don't need to be a compiler engineer: a `fastc-core` module, a doc fix or an agent integration is a real contribution.

- **Pick an issue:** look for [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) and [`help wanted`](https://github.com/search?q=org%3Afastc-lang+label%3A%22help+wanted%22+is%3Aissue+is%3Aopen&type=issues) across the org.
- **Make agents fluent in fastC:** MCP setup for Claude Code, Codex, Gemini CLI and OpenCode, the cheatsheet as an Agent Skill, a VS Code extension. These are labelled [`agent-compat`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-compat) and [`integration`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aintegration).
- **Build the 2.0 verifier:** counterexamples, bit-precise integers, refinement types and spec files are all issues with file pointers and acceptance criteria. Look for [`verification`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Averification) and [`agent-ready`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready).
- **Grow the standard library:** bring a `fastc-core` module up to the bar in [docs/ecosystem.md](https://github.com/fastc-lang/fastC/blob/main/docs/ecosystem.md), or propose a new one in [Ideas](https://github.com/fastc-lang/fastC/discussions/categories/ideas).
- Read the [call for contributors](https://github.com/fastc-lang/fastC/discussions/37) and the [contributing guide](https://github.com/fastc-lang/.github/blob/main/CONTRIBUTING.md), [introduce yourself](https://github.com/fastc-lang/fastC/discussions/38), and ask anything in [Q&A](https://github.com/fastc-lang/fastC/discussions/categories/q-a).

### Also from fastc-lang

- [**awesome-safe-systems-languages**](https://github.com/fastc-lang/awesome-safe-systems-languages): a curated list of languages and tools that make low-level code safer. It covers compile-to-C languages, contracts and SMT, capabilities, and languages designed for AI agents.

### Status

**[fastC 1.0](https://github.com/fastc-lang/fastC/releases/tag/v1.0) is released** (2026-12-19). Its binaries are signed with cosign and carry SLSA provenance. Getting there meant fixing CI so it passes for the first time, an unsound case in the Z3 tier, a Linux compile failure, and several miscompilations: short-circuit checks, `for` and `defer`, and constants. All of these are in the [CHANGELOG](https://github.com/fastc-lang/fastC/blob/main/CHANGELOG.md), and what "proven" means is in the [threat model](https://github.com/fastc-lang/fastC/blob/main/THREAT_MODEL.md). Six `fastc-core` modules work via the prelude; the other five are planned. Verification features (`fastc prove`, counterexamples, verification levels) arrive in 1.x minors, and 2.0 makes proofs the default for release builds ([DIRECTION.md](https://github.com/fastc-lang/fastC/blob/main/DIRECTION.md)).

<sub>Security issues: please don't open a public issue. Use the repository's **Security** tab or email security@fastc-lang.com.</sub>

## Contributors

<!-- contributors:start -->

Thank you to everyone who has contributed code, issues and ideas. Want to see your face here? Start with a [good first issue](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or say hello in [Discussions](https://github.com/fastc-lang/fastC/discussions).

<!-- contributors:end -->
