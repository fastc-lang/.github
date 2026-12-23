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

**[fastC](https://github.com/fastc-lang/fastC)** compiles to readable C11 and refuses to run anything at build time. Capabilities (`fs.read`, `net.connect`) are typed function arguments, so a function with no capability argument cannot do I/O. Public APIs carry `@requires` and `@ensures` contracts that the compiler discharges through four tiers: syntactic, interval, Z3, and runtime. A reviewer can tell what a function is allowed to do by reading its signature.

### Verification

fastC aims for the most practical correctness per millisecond, per megabyte and per dollar, so that even inexpensive models produce verified code when the compiler gives precise feedback.

- **Prove, don't hope.** `fastc prove` finds the input that breaks a contract and suggests a checked fix. Verification levels run from runtime checks (V1) to "every obligation proven" (V3), and proven checks are removed from the generated C.
- **Specs people own.** Contracts live in spec files that agents implement but can't weaken. Changes need a signed human approval, and `fastc mutate` finds specs that prove the wrong thing.
- **Safe by construction.** Capabilities are typed arguments, references can't outlive their locals, and owning values move, so safe code has no known use-after-free.
- **Measured honestly.** The verifier's own soundness is tested and published in a [soundness record](https://github.com/fastc-lang/fastC/blob/main/docs/soundness-record.md), and every known limit is in the [threat model](https://github.com/fastc-lang/fastC/blob/main/THREAT_MODEL.md).

**Where it's going.** 1.6 settles the syntax, 1.7 adds independent ways to trust a proof, and 1.8 makes the compiler self-hosting. 2.0 aims for a fully verified compiler, proven down to machine code through the CakeML/Pancake backend ([#234](https://github.com/fastc-lang/fastC/issues/234)). That is a goal in progress; nothing in it is proven yet. What shipped in each release, and what each milestone contains, is in the [milestone pages](https://github.com/fastc-lang/fastC/tree/main/docs/milestones) and on the [GitHub milestones](https://github.com/fastc-lang/fastC/milestones).

The design borrows ideas, not code, from Anthropic's research language [Rattle](https://github.com/anthropics/rattle); fastC is not affiliated with Anthropic.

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
| **[fastC](https://github.com/fastc-lang/fastC)** | The compiler, formatter, LSP and MCP server. Rust workspace, emits C11. | [1.5](https://github.com/fastc-lang/fastC/releases/tag/v1.5) released; 1.6 planned |
| **[fastc-core-cli](https://github.com/fastc-lang/fastc-core-cli)** | Argv access and flag parsing. | Works via the compiler prelude (`use cli::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-log](https://github.com/fastc-lang/fastc-core-log)** | Structured leveled logging. | Works via the compiler prelude (`use log::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-json](https://github.com/fastc-lang/fastc-core-json)** | JSON encoder and integer-field decoder. | Works via the compiler prelude (`use json::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-toml](https://github.com/fastc-lang/fastc-core-toml)** | Read-only flat-table TOML parser. | Works via the compiler prelude (`use toml::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-http](https://github.com/fastc-lang/fastc-core-http)** | HTTP/1.1 client, gated on `CapNetConnect`. | Works via the compiler prelude (`use http::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-uuid](https://github.com/fastc-lang/fastc-core-uuid)** | UUID v4 generation and parsing (RFC 4122). | Works via the compiler prelude since 1.1 (`use uuid::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-base64](https://github.com/fastc-lang/fastc-core-base64)** | Base64 encoding and decoding (RFC 4648). | Works via the compiler prelude since 1.1 (`use base64::*`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-time](https://github.com/fastc-lang/fastc-core-time)** | Wall-clock time helpers. | Works via the compiler prelude (`now`, `now_ms`, `monotonic_ns`, `Duration`, ISO 8601 since 1.1); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-crypto-primitives](https://github.com/fastc-lang/fastc-core-crypto-primitives)** | SHA-256, HMAC-SHA-256, constant-time compare, secure random. | Works via the compiler prelude since 1.2 (`mod crypto`); **not audited**; repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-regex](https://github.com/fastc-lang/fastc-core-regex)** | Thompson NFA regex engine: no backreferences, linear time. | Works via the compiler prelude since 1.2 (`mod regex`); repo is a 0.2.0 facade that re-exports the prelude module |
| **[fastc-core-sqlite](https://github.com/fastc-lang/fastc-core-sqlite)** | SQLite bindings via FFI to system libsqlite3, cap-typed file I/O. | Real package since 1.4 (0.2.0): FFI to libsqlite3, `res(T, SqlError)` errors, `CapFsRead` + `CapFsWrite` for file databases. Builds with 1.4; not yet with 1.5, which enforces its `@panics(never)` annotations as proofs |

Since 1.4 every `fastc-core` repo has code in `src/lib.fc` (0.2.0) and a CI job that builds an example with the latest release through `fastc new` + `fastc add`. `fastc-core-sqlite` is a real package; the other ten are facades that re-export the compiler's built-in prelude module, where the implementation still lives (base64 and uuid since 1.1, crypto-primitives and regex since 1.2). A dependency with `-` in its name is imported with `_` (`mod fastc_core_json;`).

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

> **Outside pull requests are welcome now.** Start with a [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or a [`contributor-ready`](https://github.com/search?q=org%3Afastc-lang+label%3Acontributor-ready+is%3Aissue+is%3Aopen&type=issues) issue, and comment on it to claim it. Bug reports, design feedback and [RFCs](https://github.com/fastc-lang/fastC/tree/main/docs/rfcs) are welcome too, and every planned item is a public issue.

Everything is open source under MIT. fastC is maintained, with public issues and an RFC process; outside pull requests are welcome now. You don't need to be a compiler engineer: a `fastc-core` fix, a doc fix or an agent integration is a real contribution.

- **Pick an issue:** start with [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues), then [`contributor-ready`](https://github.com/search?q=org%3Afastc-lang+label%3Acontributor-ready+is%3Aissue+is%3Aopen&type=issues) and [`help wanted`](https://github.com/search?q=org%3Afastc-lang+label%3A%22help+wanted%22+is%3Aissue+is%3Aopen&type=issues) across the org.
- **Make agents fluent in fastC:** MCP setup for Claude Code, Codex, Gemini CLI and OpenCode, the cheatsheet as an Agent Skill, a VS Code extension. These are labelled [`agent-compat`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-compat) and [`integration`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aintegration).
- **Follow the verifier work:** bounded quantifiers, the assumptions ledger, proof bundles, proof certificates and the verified-compiler goal are all issues with file pointers and acceptance criteria. Look for [`verification`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Averification) and [`agent-ready`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready).
- **Grow the standard library:** bring a `fastc-core` module up to the bar in [docs/ecosystem.md](https://github.com/fastc-lang/fastC/blob/main/docs/ecosystem.md), or propose a new one in [Ideas](https://github.com/fastc-lang/fastC/discussions/categories/ideas).
- Read the [call for contributors](https://github.com/fastc-lang/fastC/discussions/37) and the [contributing guide](https://github.com/fastc-lang/.github/blob/main/CONTRIBUTING.md), [introduce yourself](https://github.com/fastc-lang/fastC/discussions/38), and ask anything in [Q&A](https://github.com/fastc-lang/fastC/discussions/categories/q-a).

### Pick a track

Outside pull requests to the compiler and `fastc-core` are welcome now. Start with a [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or a [`contributor-ready`](https://github.com/search?q=org%3Afastc-lang+label%3Acontributor-ready+is%3Aissue+is%3Aopen&type=issues) issue and comment on it to claim it. Every track below also welcomes bug reports, missing-API reports and design feedback.

- **Standard library**: [`area:stdlib` issues](https://github.com/search?q=repo%3Afastc-lang%2FfastC+is%3Aissue+is%3Aopen+label%3A%22area%3Astdlib%22&type=issues), plus package issues in [fastc-core](https://github.com/fastc-lang/fastc-core/issues)
- **Agents and editors**: [`integration` and `agent-compat` issues](https://github.com/search?q=repo%3Afastc-lang%2FfastC+is%3Aissue+is%3Aopen+label%3Aintegration%2Cagent-compat&type=issues)
- **Benchmarks**: [`benchmark` issues](https://github.com/search?q=repo%3Afastc-lang%2FfastC+is%3Aissue+is%3Aopen+label%3Abenchmark&type=issues)
- **Verification research**: [`research` issues](https://github.com/search?q=repo%3Afastc-lang%2FfastC+is%3Aissue+is%3Aopen+label%3Aresearch&type=issues), where design feedback is welcome now
- **No code: docs and content**: [`documentation` issues](https://github.com/search?q=repo%3Afastc-lang%2FfastC+is%3Aissue+is%3Aopen+label%3Adocumentation&type=issues)

Pull requests are open now on our curated lists, [awesome-safe-systems-languages](https://github.com/fastc-lang/awesome-safe-systems-languages#contributing) and [awesome-verified-compilers](https://github.com/fastc-lang/awesome-verified-compilers#contributing).

### Finished one? Try a second project

- **fastC ↔ fastc-core**: most `fastc-core` packages are facades over the compiler's prelude modules, so a standard-library change lands in fastC first and the package follows.
- **fastC verifier → awesome-verified-compilers**: the list maps the verified and certifying compilers that fastC's verification work learns from; if you follow the verifier issues, you'll know entries worth adding.

Once you have a merged pull request in a public fastc-lang repository, you can add yourself to **[fastC talent](https://github.com/fastc-lang/talent)**, which links your merged work. Tips on making your work count: **[STANDING-OUT.md](https://github.com/fastc-lang/.github/blob/main/STANDING-OUT.md)**.

### Also from fastc-lang

- [**awesome-safe-systems-languages**](https://github.com/fastc-lang/awesome-safe-systems-languages): a curated list of languages and tools that make low-level code safer. It covers compile-to-C languages, contracts and SMT, capabilities, and languages designed for AI agents.

### Status

**[fastC 1.5](https://github.com/fastc-lang/fastC/releases/tag/v1.5) is the current release.** Binaries are signed with cosign and carry SLSA provenance. Memory safety is still partial: the prelude and runtime are trusted, `unsafe` and FFI code are outside the checks, and leaks are possible. See the [showcase](https://github.com/fastc-lang/fastC/tree/main/examples/showcase/agent-bug), the [release notes](https://github.com/fastc-lang/fastC/releases) and [DIRECTION.md](https://github.com/fastc-lang/fastC/blob/main/DIRECTION.md).

<sub>Security issues: please don't open a public issue. Use the repository's **Security** tab or email security@fastc-lang.com.</sub>

## Contributors

<!-- contributors:start -->

Thank you to everyone who has contributed code, issues and ideas. Want to see your face here? Start with a [good first issue](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or say hello in [Discussions](https://github.com/fastc-lang/fastC/discussions).

<!-- contributors:end -->
