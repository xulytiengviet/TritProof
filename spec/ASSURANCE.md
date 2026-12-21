# Assurance and release gates
Levels: SPECIFIED / TESTED / PROVED_MODEL / REFINED_IMPLEMENTATION /
VERIFIED_BINARY. Never merge these labels. Lean is a proof of the model;
source-to-model refinement is not yet proven. A test is not a proof.
Trusted base: Lean kernel and toolchain, theorem statements, OS, hardware,
Python/Node/C compiler and CI runners. No arbitrary axioms or native_decide
in local proof sources. Proof cache is not accepted as a replacement for
fresh checking. Never execute untrusted upstream source or foreign proofs.
Independent human audit must review the contract and all assumptions.
External pins are Git blob IDs, for provenance not cryptographic signing.
Upstream check runs only against authorized clean local checkouts; recorded
commits and blob IDs scope the evidence. No converter redistribution.
Cross-platform CI Python/JS is not binary certification. Windows C, WASM,
ARM, ESP32, SIMD, AnTT model, compiler frontend/backend proof, FFI, proof of
CVNSS oracle rules and full BL archive are pending.
Release stable only after checker passes, implementation refinement evidence,
independent review, rights review, and all mandatory profile gates. The
90/100 rubric proposed for the ecosystem cannot be computed without evidence:
score=null until reviewed. Reference test/verify results are not LTS approval.
