# Science quality standard — short-form theory video

This is a hard-gate review, not a popularity contest. Use the same standard on drafts, 9:16 previews and final MP4s. A scientific error cannot be averaged away by excellent graphics.

## Mandatory gates

| Gate | Pass condition | Hard-fail examples |
|---|---|---|
| S1 — Claim traceability | Every material explicit and implied claim is independently checkable and recorded, with a reputable reference or complete derivation. | Unsupported physical assertion, invented source, false attribution. |
| S2 — Mathematical correctness | Algebra, notation, definitions, variable domains, sign conventions, dimensions, normalization and limiting cases match. | Incorrect sign, inconsistent units, illegal division, invalid domain. |
| S3 — Scientific scope | Assumptions, idealizations, coordinate systems and limitations appear at the point of need. Conclusions follow within that scope. | Presenting an analogy as a physical mechanism; generalizing a flat-spacetime model to all gravity. |
| S4 — Visual correspondence | Plotted geometry, motion, event markers, field/colour values and equation labels agree with the model; projection and view changes are explicitly distinguished from a change in physical state. | A moving camera implies acceleration or Lorentz boost; a falsely scaled slope is interpreted as speed; an incompatible label is attached to a curve. |
| S5 — Independent reproducibility | At least one analytical and/or code-level check per central claim; boundary and invalid-domain cases tested when appropriate; reusable invariants pass without renderer. | Tests merely compare a formula to itself; tests not run; failed test. |
| S6 — Contextual clarity | A viewer can tell what is being measured, what changes and what is held fixed, including relevant time/space coordinates and units. Text, narration and image agree. | Treating an event as a spatial object, equating apparent motion to physical signal speed. |
| S7 — Render verification | The reviewer watches the entire exact current-stage render (preview or final) and records timestamp observations or a clean continuous review; critical text visible without cropping; no unexpected mismatch between render and checked code. | Claiming reviewed video where only source exists; illegible equation or missing key caveat. |

S1–S7 all required for a **stage-specific pass**, together with the science score threshold below. If S1–S6 pass but S7 not performed, mark `PENDING_RENDER`, not publication-ready. Re-review the exact final MP4 independently even if the preview passed. If any actual error is present, mark `REVISION_REQUIRED`. If evidence is unavailable, mark `PENDING_EVIDENCE`.

## Severity

- **BLOCKER:** Wrong formula, false/impossible physics, wrong units or scale, missing assumption that changes interpretation, unsupported core claim, or rendered contradiction. Correct and re-test before approval.
- **MAJOR:** Confusing but non-false explanation or visual ambiguity likely to mislead. Correct and re-inspect.
- **MINOR:** Non-misleading phrasing or notation/style improvement. Record explicitly; no unresolved safety or correctness issues.

## Score contribution to shared 100-point quality rubric

Scientific accuracy contributes 30 points. Require **science ≥27/30**, cinematic ≥63/70, combined ≥90/100, zero unresolved critical findings and distinct independent reviewer identities. Award points only from completed evidence; report unassessed items as pending rather than a manufactured score. A partial score is not equivalent to a passing score.

| Item | Points |
|---|---:|
| Valid definitions, equations and derivations | 10 |
| Valid model scope, units, notation and assumptions | 6 |
| Claim ledger and reputable evidence | 5 |
| Independent tests and boundary checks | 5 |
| Current-stage rendered scientific clarity and correspondence | 4 |

All blockers override the science and overall passing thresholds. A scientifically valid scene may still fail cinematic or technical review.

## Topic-specific requirements

- Graphs must label domains, units/quantity and meaningful scales. If axes are unequal, explicitly say so where a visual slope or shape interpretation matters.
- Simulations: distinguish model time from playback time, numerical versus exact solution, parameter choices and approximations.
- Quantum: do not portray probability amplitude as direct probability. Distinguish phase, modulus squared, and physical observables; analogies are not literal particle trajectories.
- Relativity: state sign convention, spacetime dimension, inertial coordinates/assumptions and whether `c=1` or real SI units. Use lightlike/timelike/spacelike correctly. A 3D camera orbit is not a Lorentz transformation.
- Statistical mechanics: state ensemble/probability assumptions and distinguish average behavior from individual events.
- Pure mathematics: identify assumptions/domains of proof and distinguish examples, numerical evidence and rigorous proof.
- All topics: avoid false absolutes in hooks. If the hook is a question, answer it with a qualified statement. Do not imply that cinematic effects prove a theorem.

## Required review evidence

- Author/reviewer role, date, source commit or exact files, output file and hash if available.
- Claims in exact displayed text / diagram, corrected claim if needed, relevant references (title, URL, section/page, access date) or derivation.
- Test command and observed status; distinguish model and import/smoke/visual tests.
- Timestamp review observations; indicate pending checks honestly.
- Disposition and correction owner.

## Stage evidence record

Populate the project manifest review entry with `reviewer_role: science_examiner`, distinct `reviewer_id`, exact `source_commit` (Git commit SHA), `video_sha256` (actual MP4 hash), `decision` (`pass` only after stage checks pass, otherwise `pending` or `changes_required`), `score` (0–30 after all evidence is assessed; null if pending), `critical_findings` (unresolved count), `actual_video_reviewed` (true only after full current-stage video inspection), and `report` (path to the completed science review). The gate does not accept source hashes or a preview hash in place of the exact final render hash. A source/model pass is not a preview or final gate pass. Never approve your own production work.

### Spoken and captioned science (v0.6)
Check the exact final narration, captions and animations against the claim ledger. Confirm notation, spoken units, assumptions, scientific pronunciations, negative signs, limits and intervals. Reject materially incorrect transcriptions and misleading visual/speech contradictions. For silent lessons, confirm the visuals alone support the claim.
