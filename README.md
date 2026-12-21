# TritProof — CVNSS4.0 & Balanced Ternary Formal Verification
**Long Ngo · 1.0.0-rc.1 — reference profile, not stable certification**

TritProof is a one-command assurance framework inspired by
[Anthropic Rattle](https://github.com/anthropics/rattle), implemented independently.
It keeps CDCABI as the arithmetic contract and uses Lean 4 as mathematical proof checker.
No Rattle code or CVNSS converter is redistributed.

## Chạy ngay
Cần Python 3.10+, Node 22+, C99 compiler (Linux/macOS), Lean 4.19.0 via elan.
```sh
python3 tritproof.py test
python3 tritproof.py verify
```
`test` runs executable checks; `verify` additionally requires Lean. Both write
`audit-result.json` with SHA-256, tool output, scope, and honest status.
Missing Lean makes verify exit nonzero. Windows: Python/JS tests are supported;
native C harness currently POSIX; use WSL for the complete reference gate.

## 7 workstreams in one tree
| Workstream | Delivered in RC | Remaining |
|---|---|---|
| v0.1 | Lean arithmetic statements + proofs; B27, CRT108, T5 | independent proof review |
| v0.2 | CVNSS lossless envelope, finite registry validator | oracle refinement / linguistic review |
| v0.3 | C99, Python, JavaScript, bounded dot, parity | verified memory / SIMD / tensor refinement |
| v0.4 | scalar MIR model, checked interpreter and folding | actual TritLang compiler proof |
| v0.5 | BL B27/T5 segment codec with malformed-input tests | full BLT1 archive / entropy codec proof |
| v0.6 | CI Linux, macOS, Windows for portable checks | WASM, ARM, MCU, machine-code evidence |
| v1.0 | one-command evidence, contracts, agent skill, CI gates | independent audit, stable signoff |

[Contract](spec/CONTRACT.md) · [Assurance](spec/ASSURANCE.md) ·
[Lean proofs](proofs/Core.lean) · [CI](../../actions) · [Agent skill](agent-skills/SKILL.md)

## Ecosystem integration
```sh
python3 tritproof.py verify --cdcabi ../CDCABI --b27-g2p ../B27-G2P
```
This opt-in check uses pinned local files, compares CDCABI JS primitives, and
checks 19,440 B27-G2P registry roundtrips with the existing authorized codec.
No automatic fetching or redistribution. Read [pins](integrations/pins.json).
TritLang, BL, HAIF, TritCore and other consumers can use the same contract,
but upstream production binaries are not yet certified.

## Evidence
[Recorded reference CI results](spec/EVIDENCE.md). The upstream job checks the exact committed revisions from the pin manifest.
The tool does not equate passing tests with formal proof. The Lean file models
the arithmetic, raw-byte envelope and addition rewrite; it does not prove
the compiled C, JS, Python or upstream implementations. No production security
claim. No 90/100 score or LTS claim before independent verification.
