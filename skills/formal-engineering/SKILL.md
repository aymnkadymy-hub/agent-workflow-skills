---
name: formal-engineering
description: Apply evidence-driven engineering, formal verification, standards-aware ordinary software quality review, and independent counterexample testing when designing or verifying important software.
---

# Formal engineering

Do not equate a high test pass rate with impossibility of failure. Establish explicit assumptions and a property before choosing a method. Old code, benchmarks, and documents are hypotheses, not correctness oracles. Preserve original results when a new measurement differs.

## Specify the obligation

Write a requirement ID, precondition, postcondition, invariant, forbidden state, and intended success/liveness condition where applicable. Define integer widths, rounding and floating semantics, resource bounds, environment and data validity. Fix independent bounds and frame conditions so defective code cannot silently redefine its own success criterion. Verify the requirement itself rather than merely replicating a previous implementation.

## Select matching evidence

| Need | Method |
|---|---|
| A mathematical theorem | Lean 4, Rocq, Isabelle/HOL; kernel-checked statements, induction, explicit axioms |
| Arithmetic/domain satisfiability | SMT-LIB, Z3, cvc5; negated obligation query, reachability, finite/bit-vector semantics |
| Compatible Rust implementation | Kani bounded model checks; Verus or Creusot contracts when supported |
| Independent algorithm specification | Dafny or executable mathematics plus separate refinement obligation |
| Finite state/workflow model | TLA+/TLC, Apalache, Alloy; state bounds and fairness |
| Implementation behavior | Unit, integration, property, differential, metamorphic and mutation tests; compiler/static checks |

Freeze the exact statement and source revision. Record verifier version, timeout, state/loop bounds, external stubs and trusted assumptions. Check reachable premises and branches to prevent vacuity. A solver SAT result for the negated obligation is a candidate counterexample, not automatically a production bug; UNSAT is scoped to the encoded model, UNKNOWN or timeout is unresolved. Review transitive Lean/Rocq axioms, no admitted proofs or unreviewed assumptions passed off as verified. A changed statement or compilation failure is not an effective logical negative control.

Try a deliberate wrong implementation or altered expression under unchanged requirements. Identify and preserve a minimal counterexample before repairing ordinary software. Prefer independent reference arithmetic, finite enumeration, independently defined transitions, and bounded collection invariants. A model proof is not an implementation refinement or a hardware guarantee. Use ordinary non-weapon examples.

## Standards and references

- [NASA NPR 7150.2D chapter 4](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4), [NASA-STD-8739.8](https://standards.nasa.gov/standard/nasa/nasa-std-87398), [JPL Power of Ten](https://spinroot.com/gerard/pdf/Power_of_Ten.pdf): requirements traceability, independent assurance, clear analyzable code.
- [IEEE 1012](https://standards.ieee.org/ieee/1012/7324/), [ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html), [ISO/IEC/IEEE 42010](https://www.iso.org/standard/74393.html), [ISO/IEC/IEEE 12207](https://www.iso.org/standard/90219.html), [ISO/IEC 25010](https://www.iso.org/standard/25010): verification, requirements, architecture, lifecycle and product quality. Check editions/applicability; reading public abstracts is not certification.
- [seL4 proof assumptions](https://sel4.systems/Verification/assumptions.html): confirmed kernel configurations and assumptions do not certify arbitrary applications.
- Official tools: [Lean](https://lean-lang.org/doc/reference/latest/), [Rocq](https://rocq-prover.org/refman/index.html), [Isabelle](https://isabelle.in.tum.de/), [Kani](https://model-checking.github.io/kani/), [Verus](https://verus-lang.github.io/verus/guide/), [Creusot](https://github.com/creusot-rs/creusot), [Dafny](https://dafny.org/latest/DafnyRef/DafnyRef), [Z3](https://microsoft.github.io/z3guide/), [TLA+](https://lamport.azurewebsites.net/tla/tla.html).

## Evidence ledger and maintenance

Record: requirement | assumptions | exact source/hash | method/version/commands | evidence | negative control | status | limit. Use statuses kernel-checked theorem, SMT-model-checked, implementation-verified, bounded-checked, tested, counterexample, unknown/timeout, blocked/not run, out of scope.

Invalidate impacted proof results when requirements, code, environment, or toolchain change. Rerun the exact obligation, distinguish real defect from model drift, and do not adjust old baseline just to get green CI. Small edits need proportionate checks, not unnecessary heavyweight proof infrastructure. For releases preserve attribution, original evidence, readable diffs, and explicit limitations.
