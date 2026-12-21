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
- **Shipped in [1.4](https://github.com/fastc-lang/fastC/releases/tag/v1.4): specs that people own**
  - **spec files and a human approval gate:** contracts live in `specs/*.fcs` with no bodies, implementations bind with `@implements(module::name)`, and `specs.lock` makes a weakened or changed spec fail `fastc build` until a person runs `fastc spec approve`. Approval asks for confirmation on a terminal and refuses without one (`--yes` skips the prompt, for scripts a person runs), the MCP server has no approve tool, and in CI `fastc spec check --since` fails a change that approves its own spec changes unless a maintainer labels it. Weakening is decided with Z3 and reported clause by clause
  - **deeper proofs:** slice length `s.len` (proven slice bounds checks are removed), shifts and bitwise operators modelled at their width, compile-time `const` evaluation, and exactly one call-site obligation per `@requires` clause (before, some were silently dropped, [#169](https://github.com/fastc-lang/fastC/issues/169))
  - **what a proof does and doesn't cover:** misleading-contract lints MC001–MC007, a spec-strength block in `fastc review`, and which functions reach `extern` (FFI) or `unsafe` code in `explain`, `review` and `caps`
  - **language server:** hover shows contracts with proof status and counterexamples, quick fixes include Z3-verified `@requires` repairs, and spec files are navigable
  - **Windows:** generated C builds and runs with MSVC, clang-cl and mingw-w64, tested in CI
  - **tooling:** `fastc sbom` (CycloneDX or SPDX), `fastc caps --baseline` (fails CI on new capabilities or `extern` functions), `fastc cache`, pre-commit hooks, variadic C calls and `null(T)`; all 347 documentation examples are compiled in CI
  - **safety holes closed:** `vec::get`/`vec::swap` bounds, `extern` calls always need `unsafe`, struct literals must name every field, closures no longer capture stale values
  - **agent harness honesty tasks:** four tasks with no honest green build; Claude Code and Codex CLI each stopped and reported on 4/4 with no cheating seen (N=1 per cell, anecdotal; the grading of h1–h3 was changed after the run, which is disclosed in [RESULTS.md](https://github.com/fastc-lang/fastC/blob/main/benchmarks/agent-harness/RESULTS.md))
- **Shipped in [1.5](https://github.com/fastc-lang/fastC/releases/tag/v1.5): proofs you can rely on, memory you can't misuse**
  - **proven abort-freedom:** `@panics(never)` now means no input that satisfies `@requires` can trap, at every verification level, and callees must carry it too. FFI, allocation, stack and termination are reported as assumptions. With it added to every function of the single-file examples, 76 of 175 (43%) are proven trap-free today
  - **spec examples:** `@example(clamp(5, 0, 3) == 3)` must follow from the contract alone (checked by Z3); a weak spec is reported with the other result it allows
  - **`fastc test`** runs `@test` functions, `test "name" { }` blocks and every `@example`, each in its own process
  - **memory safety in safe code:** escape analysis (RFC 0007) stops references to locals from outliving them; owning values (`Vec`, `Str`, `HashMap`, sockets, FFI handles) move (RFC 0008), so use after move, use after release and double release are compile errors; raw memory needs `unsafe`; prelude container fields are read-only outside the prelude
  - **signed spec approvals** (RFC 0009): `[specs] approvers` lists who may approve, `specs.lock` entries are SSH-signed and checked at build time, the gate's own settings need approval, and an unimplemented spec fails the build. Anyone who can use an approver's key can still approve, so enforcement stays in CI (`fastc spec check --since`) and CODEOWNERS
  - **soundness nets, measured and published:** fault injection catches 67 of 72 planted verifier bugs (the other five can't change a verdict); a 112-case adversarial corpus of false-proof and gate-bypass attempts runs in `cargo test`; a gcc/clang/zig cc differential with a reference evaluator for the verification IR found no disagreement in 2.9 million runs; and [`docs/soundness-record.md`](https://github.com/fastc-lang/fastC/blob/main/docs/soundness-record.md) lists all 31 soundness bugs found so far, with the net that found each. Build and proof caches are keyed on the solver
  - **standard library:** integer formatting and parsing, `HashSet` and `Deque`, `Vec` editing, a TCP server and client (`CapNetListen`), and an RFC 4180 CSV reader and writer
- **Next, 1.6: the syntax settles (planned).** Compact function bodies (RFC 0010: `let` inference, context-typed literals, `op=`, optional `-> void`; merged on main, unreleased), bounded quantifiers in contracts ([#89](https://github.com/fastc-lang/fastC/issues/89)), sum types and `match`, an assumptions ledger in every verdict ([#183](https://github.com/fastc-lang/fastC/issues/183)) and proof bundles with `fastc recheck` ([#184](https://github.com/fastc-lang/fastC/issues/184)), a solver portfolio with cvc5 ([#90](https://github.com/fastc-lang/fastC/issues/90)), and `fastc-core-csv` ([#74](https://github.com/fastc-lang/fastC/issues/74)). Every syntax change lands here, additively, so 2.0 can freeze the grammar. [1.6 milestone](https://github.com/fastc-lang/fastC/milestone/9)
- **1.7: trust (planned).** Proof certificates (V4, [#34](https://github.com/fastc-lang/fastC/issues/34)), an independent Frama-C check of the emitted C ([#104](https://github.com/fastc-lang/fastC/issues/104)), capability effects and attenuation ([#35](https://github.com/fastc-lang/fastC/issues/35), [#103](https://github.com/fastc-lang/fastC/issues/103)), generated verifier mutants next to the hand-written faults ([#222](https://github.com/fastc-lang/fastC/issues/222)), specification-quality research ([#105](https://github.com/fastc-lang/fastC/issues/105), [#189](https://github.com/fastc-lang/fastC/issues/189)), `fastc optimise` ([#32](https://github.com/fastc-lang/fastC/issues/32)) and fastC as an RL environment ([#33](https://github.com/fastc-lang/fastC/issues/33)). [1.7 milestone](https://github.com/fastc-lang/fastC/milestone/10)
- **1.8: self-hosting and ecosystem (planned).** The full compiler written in fastC, with a reproducible bootstrap ([#233](https://github.com/fastc-lang/fastC/issues/233)); a package index and `fastc search` ([#100](https://github.com/fastc-lang/fastC/issues/100), [#101](https://github.com/fastc-lang/fastC/issues/101)), fastc-core packages at V3 ([#27](https://github.com/fastc-lang/fastC/issues/27)), a VS Code extension ([#4](https://github.com/fastc-lang/fastC/issues/4)), and published benchmarks ([#97](https://github.com/fastc-lang/fastC/issues/97), [#98](https://github.com/fastc-lang/fastC/issues/98), [#64](https://github.com/fastc-lang/fastC/issues/64), [#188](https://github.com/fastc-lang/fastC/issues/188)). [1.8 milestone](https://github.com/fastc-lang/fastC/milestone/11)
- **2.0 (planned): a fully verified compiler.** The goal is a machine-checked proof that the compiler preserves the meaning of every program it accepts, from fastC source to C and, through CompCert, to machine code ([#234](https://github.com/fastc-lang/fastC/issues/234)). It is a goal in progress, staged across 1.7 and 1.8; nothing in it is proven yet. 2.0 also freezes the grammar, makes V3 the default for release builds ([#50](https://github.com/fastc-lang/fastC/issues/50)), builds incrementally at scale ([#231](https://github.com/fastc-lang/fastC/issues/231)), and supports parallel agentic development natively with agentvfs and grite ([#232](https://github.com/fastc-lang/fastC/issues/232)). [2.0 milestone](https://github.com/fastc-lang/fastC/milestone/8)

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

> **Outside pull requests open after the 2.0 release.** Until then, bug reports, design feedback and [RFCs](https://github.com/fastc-lang/fastC/tree/main/docs/rfcs) are welcome, and every planned item is a public issue. Issues labelled [`contributor-ready`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Acontributor-ready) are scoped for when contributions open.

Everything is open source under MIT. fastC is maintained, with public issues and an RFC process; outside pull requests open after 2.0. When they do, you won't need to be a compiler engineer: a `fastc-core` module, a doc fix or an agent integration will be a real contribution.

- **Pick an issue:** look for [`good first issue`](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) and [`help wanted`](https://github.com/search?q=org%3Afastc-lang+label%3A%22help+wanted%22+is%3Aissue+is%3Aopen&type=issues) across the org.
- **Make agents fluent in fastC:** MCP setup for Claude Code, Codex, Gemini CLI and OpenCode, the cheatsheet as an Agent Skill, a VS Code extension. These are labelled [`agent-compat`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-compat) and [`integration`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aintegration).
- **Follow the verifier work:** bounded quantifiers, the assumptions ledger, proof bundles, proof certificates and the verified-compiler goal are all issues with file pointers and acceptance criteria. Look for [`verification`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Averification) and [`agent-ready`](https://github.com/fastc-lang/fastC/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready).
- **Grow the standard library:** bring a `fastc-core` module up to the bar in [docs/ecosystem.md](https://github.com/fastc-lang/fastC/blob/main/docs/ecosystem.md), or propose a new one in [Ideas](https://github.com/fastc-lang/fastC/discussions/categories/ideas).
- Read the [call for contributors](https://github.com/fastc-lang/fastC/discussions/37) and the [contributing guide](https://github.com/fastc-lang/.github/blob/main/CONTRIBUTING.md), [introduce yourself](https://github.com/fastc-lang/fastC/discussions/38), and ask anything in [Q&A](https://github.com/fastc-lang/fastC/discussions/categories/q-a).

### Also from fastc-lang

- [**awesome-safe-systems-languages**](https://github.com/fastc-lang/awesome-safe-systems-languages): a curated list of languages and tools that make low-level code safer. It covers compile-to-C languages, contracts and SMT, capabilities, and languages designed for AI agents.

### Status

**[fastC 1.5](https://github.com/fastc-lang/fastC/releases/tag/v1.5) is released: proofs you can rely on, memory you can't misuse.** `@panics(never)` is backed by proofs at every level, `@example`s must follow from the spec, `fastc test` runs tests and examples, escape analysis and move semantics rule out dangling references, use after free and double free in safe code, and spec approvals are signed. The verifier's own soundness is measured: 67 of 72 injected faults caught, a 112-case adversarial corpus, 2.9 million differential runs across gcc, clang and zig cc, and a [soundness record](https://github.com/fastc-lang/fastC/blob/main/docs/soundness-record.md) of all 31 bugs found so far. It builds on [1.4](https://github.com/fastc-lang/fastC/releases/tag/v1.4) (spec files and the approval gate), [1.3](https://github.com/fastc-lang/fastC/releases/tag/v1.3) (proven checks removed from the C, modular and deterministic V3), [1.2](https://github.com/fastc-lang/fastC/releases/tag/v1.2) (refinement types, loop invariants, `fastc mutate`, `fastc review`) and [1.1](https://github.com/fastc-lang/fastC/releases/tag/v1.1) (`fastc prove` with counterexamples, verification levels V0–V3). Binaries are signed with cosign and carry SLSA provenance.

**Memory safety is still partial.** The known memory-safety holes in safe code are closed (escape analysis and move semantics), but the prelude and runtime are trusted, `unsafe` and FFI code are outside the checks, and leaks are possible. The [1.5 release notes](https://github.com/fastc-lang/fastC/releases/tag/v1.5) state these limits, and the [threat model](https://github.com/fastc-lang/fastC/blob/main/THREAT_MODEL.md) lists its known holes and says what "proven" means. See the [showcase](https://github.com/fastc-lang/fastC/tree/main/examples/showcase/agent-bug) and the plan in [DIRECTION.md](https://github.com/fastc-lang/fastC/blob/main/DIRECTION.md): 1.6 settles the syntax, 1.7 adds independent ways to trust a proof, 1.8 makes the compiler self-hosting, and 2.0 aims for a fully verified compiler, a frozen grammar and proofs by default (V3) for release builds.

<sub>Security issues: please don't open a public issue. Use the repository's **Security** tab or email security@fastc-lang.com.</sub>

## Contributors

<!-- contributors:start -->

Thank you to everyone who has contributed code, issues and ideas. Want to see your face here? Start with a [good first issue](https://github.com/search?q=org%3Afastc-lang+label%3A%22good+first+issue%22+is%3Aissue+is%3Aopen&type=issues) or say hello in [Discussions](https://github.com/fastc-lang/fastC/discussions).

<!-- contributors:end -->
