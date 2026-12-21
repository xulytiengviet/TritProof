---
name: tritproof
description: Produce independently checkable contracts and proofs for CVNSS4.0, Base27, CDCABI and TritLang; distinguish evidence levels.
---
Read spec/CONTRACT.md and spec/ASSURANCE.md before modifying code.
1. Pin specification and upstream revision. Document domains, errors and resources.
2. Write theorem statement separately; human reviews what is actually promised.
3. Implement executable reference and negative tests; check overflow and collisions.
4. Generate proof with no sorry/admit/custom axioms/native_decide.
5. Run python tritproof.py verify, inspect artifact and failed obligations.
6. Separate proof of math, implementation refinement, machine binary, and hardware evidence.
7. If any mandatory evidence is missing mark INCOMPLETE, never fake a score.
Never treat FFI contracts or model predictions as proved by a math theorem.
