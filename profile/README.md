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

### Verification

fastC aims for the most practical correctness per millisecond, per megabyte and per dollar, so that even inexpensive models produce verified code when the compiler gives precise feedback.

- **Shipped in [1.1](https://github.com/fastc-lang/fastC/releases/tag/v1.1):**
  - `fastc prove` with stable obligation IDs, bit-precise **counterexamples** and Z3-verified repair suggestions
  - path-sensitive proofs
  - verification levels V0–V3
  - a proof cache and spec-weakening detection
  - an MCP `prove` tool and an Agent Skill
- **Shipped in [1.2](https://github.com/fastc-lang/fastC/releases/tag/v1.2):**
  - **refinement types** (`type Port = u16 where self > 0`): every flow into a refined type is proven or checked at that point
  - `@assert`, loop `@invariant` and `ghost let`, so `@ensures` on functions with loops can be proven
  - `fastc mutate`, which mutates proven function bodies to find **spec gaps** (in the showcase, 6 of 22 mutants survive the first contract; the strengthened one kills all 22), and `fastc review`, a reviewer manifest of contracts and capabilities per function; both are also MCP tools
  - `crypto` (SHA-256, HMAC-SHA256, constant-time compare, `random_bytes`; **not audited**) and a linear-time `regex` in the prelude, plus file, directory and process APIs behind capabilities
- **Shipped in [1.3](https://github.com/fastc-lang/fastC/releases/tag/v1.3):**
  - **proofs make the binary faster:** at V2/V3, overflow, division, bounds and entry checks the verifier proves are removed from the generated C (across the examples, 28 overflow, 15 division and 11 entry checks; 588 of 1,372 safety checks in a 10,000-line program)
  - **modular verification:** callers' proofs use their callees' `@ensures`
  - **deterministic V3:** Z3 is bounded by its resource limit, not wall-clock time, so a verdict doesn't depend on machine load (under heavy load, 1.2 failed 29 of 48 correct V3 builds; 1.3 failed none)
  - inspectable `res`/`opt`: `if let ok(v)` / `err(e)` / `some(x)`, `is_ok`/`is_some` (also in contracts) and `unwrap_or`
  - a **differential soundness harness** (builds with every check kept and with proven checks removed, under UBSan). It found undefined behaviour in our own generated C for `u8`/`u16` arithmetic, now fixed; the final runs of 2,500 programs per compiler on gcc and clang were clean
  - `fastc doc` and an MCP `stdlib` tool (nine MCP tools in all), and an agent harness that tests fastC end to end in Claude Code and Codex CLI
- **Next, in 1.4 (planned):** **spec files** with `@implements` and an approval gate for spec changes, LSP hover, code actions and diagnostics, slice lengths and more bounds proofs, modelling shifts and bitwise operators, an RFC for bounded quantifiers, Windows output, and cache/SBOM tooling.
- **2.0:** release builds require proofs by default.

The design borrows ideas, not code, from Anthropic's research language [Rattle](https://github.com/anthropics/rattle); fastC is not affiliated with Anthropic. Track it on the [milestones](https://github.com/fastc-lang/fastC/milestones).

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
| **[fastC](https://github.com/fastc-lang/fastC)** | The compiler, formatter, LSP and MCP server. Rust workspace, emits C11. | [1.3](https://github.com/fastc-lang/fastC/releases/tag/v1.3) released; 1.4 in progress |
| **[fastc-core-cli](https://github.com/fastc-lang/fastc-core-cli)** | Argv access and flag parsing. | Works via the compiler prelude (`use cli::*`); repo has no code yet |
| **[fastc-core-log](https://github.com/fastc-lang/fastc-core-log)** | Structured leveled logging. | Works via the compiler prelude (`use log::*`); repo has no code yet |
| **[fastc-core-json](https://github.com/fastc-lang/fastc-core-json)** | JSON encoder and integer-field decoder. | Works via the compiler prelude (`use json::*`); repo has no code yet |
| **[fastc-core-toml](https://github.com/fastc-lang/fastc-core-toml)** | Read-only flat-table TOML parser. | Works via the compiler prelude (`use toml::*`); repo has no code yet |
| **[fastc-core-http](https://github.com/fastc-lang/fastc-core-http)** | HTTP/1.1 client, gated on `CapNetConnect`. | Works via the compiler prelude (`use http::*`); repo has no code yet |
| **[fastc-core-uuid](https://github.com/fastc-lang/fastc-core-uuid)** | UUID v4 generation and parsing (RFC 4122). | Works via the compiler prelude since 1.1 (`use uuid::*`); repo has no code yet |
| **[fastc-core-base64](https://github.com/fastc-lang/fastc-core-base64)** | Base64 encoding and decoding (RFC 4648). | Works via the compiler prelude since 1.1 (`use base64::*`); repo has no code yet |
| **[fastc-core-time](https://github.com/fastc-lang/fastc-core-time)** | Wall-clock time helpers. | Works via the compiler prelude (`now`, `now_ms`, `monotonic_ns`, `Duration`, ISO 8601 since 1.1); repo has no code yet |
| **[fastc-core-crypto-primitives](https://github.com/fastc-lang/fastc-core-crypto-primitives)** | SHA-256, HMAC-SHA-256, constant-time compare, secure random. | Works via the compiler prelude since 1.2 (`mod crypto`); **not audited**; repo has no code yet |
| **[fastc-core-regex](https://github.com/fastc-lang/fastc-core-regex)** | Thompson NFA regex engine: no backreferences, linear time. | Works via the compiler prelude since 1.2 (`mod regex`); repo has no code yet |
| **[fastc-core-sqlite](https://github.com/fastc-lang/fastc-core-sqlite)** | SQLite bindings via FFI to system libsqlite3, cap-typed file I/O. | **Not implemented yet** (planned, [#65](https://github.com/fastc-lang/fastC/issues/65)) |

The `fastc-core` repos are the planned standard library. **None of them contains code yet** (their `v0.1.0` releases included). Ten of the eleven work today through the compiler's built-in prelude (base64 and uuid since 1.1, crypto-primitives and regex since 1.2); sqlite is not implemented yet ([fastC#65](https://github.com/fastc-lang/fastC/issues/65)). The repos become installable with `fastc add` once the code moves out of the prelude and the vendor flow lands.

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
- **Build the 2.0 verifier:** spec files, slice-length and bounds proofs, shift and bitwise modelling and bounded quantifiers are all issues with file pointers and acceptance criteria. Look for [`verification`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Averification) and [`agent-ready`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready).
- **Grow the standard library:** bring a `fastc-core` module up to the bar in [docs/ecosystem.md](https://github.com/fastc-lang/fastC/blob/main/docs/ecosystem.md), or propose a new one in [Ideas](https://github.com/fastc-lang/fastC/discussions/categories/ideas).
- Read the [call for contributors](https://github.com/fastc-lang/fastC/discussions/37) and the [contributing guide](https://github.com/fastc-lang/.github/blob/main/CONTRIBUTING.md), [introduce yourself](https://github.com/fastc-lang/fastC/discussions/38), and ask anything in [Q&A](https://github.com/fastc-lang/fastC/discussions/categories/q-a).

### Also from fastc-lang

- [**awesome-safe-systems-languages**](https://github.com/fastc-lang/awesome-safe-systems-languages): a curated list of languages and tools that make low-level code safer. It covers compile-to-C languages, contracts and SMT, capabilities, and languages designed for AI agents.

### Status

**[fastC 1.3](https://github.com/fastc-lang/fastC/releases/tag/v1.3) is released.** Proofs now make the binary faster: at V2/V3, checks the verifier proves are removed from the generated C, and callers use their callees' `@ensures`. V3 verdicts are deterministic (bounded by Z3's resource limit, not the clock), `res` and `opt` can be inspected with `if let`, and `fastc doc` plus an MCP `stdlib` tool let agents look up the standard library. A differential soundness harness found and fixed several bugs, including undefined behaviour in our own generated C for `u8`/`u16` arithmetic. It builds on [1.2](https://github.com/fastc-lang/fastC/releases/tag/v1.2) (refinement types, loop invariants, `fastc mutate`, `fastc review`) and [1.1](https://github.com/fastc-lang/fastC/releases/tag/v1.1) (`fastc prove` with counterexamples, verification levels V0–V3). Binaries are signed with cosign and carry SLSA provenance. See the [showcase](https://github.com/fastc-lang/fastC/tree/main/examples/showcase/agent-bug), what "proven" means in the [threat model](https://github.com/fastc-lang/fastC/blob/main/THREAT_MODEL.md), and the plan in [DIRECTION.md](https://github.com/fastc-lang/fastC/blob/main/DIRECTION.md): 1.4 next (spec files, LSP, more bounds proofs), and proofs by default (V3) for release builds in 2.0.

<sub>Security issues: please don't open a public issue. Use the repository's **Security** tab or email security@fastc-lang.com.</sub>

## Contributors

<!-- contributors:start -->

Thank you to everyone who has contributed code, issues and ideas. Want to see your face here? Start with a [good first issue](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or say hello in [Discussions](https://github.com/fastc-lang/fastC/discussions).

<!-- contributors:end -->
