# Cinematic review

- Video ID/title:
- Science topic and precise one-sentence intended insight:
- Scene path:
- Repository revision (commit SHA):
- Artifact path/link and SHA-256:
- Profile (preview or final), dimensions, fps, duration:
- Render command:
- QA JSON report and technical result:
- Scientific claim ledger / verdict reference:
- Audio plan (silent by design / authorized narration or music):
- Reviewer, date:
- Viewing evidence: [ ] entire exact MP4 at normal speed [ ] phone-scale [ ] inspected every flagged segment. If missing, state why rather than claim inspection.

## Score

| Dimension | Max | Score | Evidence |
|---|---:|---:|---|
| Hook and beat architecture | 20 |  |  |
| Cinematic camera direction | 25 |  |  |
| Animation/motion quality | 25 |  |  |
| Mobile design and explanatory clarity | 20 |  |  |
| Technical hygiene | 10 |  |  |
| Total | 100 |  |  |

## Timestamp-specific issues

| Start–end (mm:ss.s) | Shot / exact symptom | Severity (blocker/major/minor) | Why it hurts comprehension or quality | Concrete recommended correction | Owner / status |
|---|---|---|---|---|---|
| 00:00.0–00:02.0 | Example: opening title competes with diagram | Major | Viewer cannot identify focal point | Reposition and shorten title; keep key visual central. | Production / open |

Replace the illustrative row with observed defects (or state no defects detected). For each QA heuristic flag record your investigation and whether it's an intentional reading pause, dark visual design, or actual defect.

## Mobile and science-sensitive composition

- [ ] Essential content readable and free of crop/overlap throughout (including each camera transition).
- [ ] Important labels, units and formulas clarify the relevant structure, not merely decorate.
- [ ] Camera moves reveal subject clearly and do not imply a false physical relationship.
- [ ] Hook, pacing, visual beat changes and concluding insight are coherent.
- [ ] Audio choice reviewed and authorized; no reliance on unlicensed sources.
- [ ] Technical target profile passes.
- [ ] Scientific examiner approves the same version (reference signed report).

## Reference-inspired visual quality (required)
- Recipe ID (R1–R7):
- Playbook: [Reference-inspired visual standard](../docs/reference_style_playbook.md)

| Check | Pass/fail/N/A | Timestamp / actual evidence and correction |
|---|---|---|
| Focal hook within 2 s and earned payoff | | |
| Mathematically linked state, formula, geometry and values | | |
| Stable semantic colors/labels, phone-readable hierarchy and safe-area layout | | |
| Camera view changes motivated by the concept, no distortion or occlusion | | |
| Purposeful continuous motion, intentional reading holds only | | |
| Matching paired-view domain, scale and timing (when relevant) | | |
| Original visual design and authorized assets | | |

Explain N/A items. Classify issues as scene-production decisions or reusable repository gaps. Critical issues block approval; do not award extra points beyond the existing scoring standard.

## Verdict

- `CINEMATIC_PASS` / `CHANGES_REQUIRED` / `NOT_REVIEWED`
- Hard-gate status:
- Raw cinematic review score (/100):
- Weighted cinematic score (/70 = raw × 0.70; pass ≥63):
- Separate science score (/30, pass ≥27) and combined score (pass ≥90/100):
- Required revision and priority:
- Exact artifact/revision for re-review:
- Final release requires separate science pass, cinematic pass for exact **final** artifact, and owner publishing approval.

## Evidence-gate record

Associate the exact final MP4 (not a similar preview) and its reviewed commit with a machine-readable record. Use the repository's review schema/CLI if present. This outline lists the required fields:

```json
{
  "role": "cinematic",
  "reviewer_id": "distinct-reviewer-identifier",
  "source_commit": "<exact source commit SHA>",
  "video_sha256": "<SHA-256 of exact reviewed MP4>",
  "decision": "NOT_REVIEWED",
  "score": 0,
  "critical_findings": [],
  "actual_video_reviewed": false,
  "report": "reviews/<review-report>.md"
}
```

Set score to the **weighted contribution out of 70**. Populate `critical_findings` honestly; do not empty it merely to make the gate pass. Set `actual_video_reviewed` to true only after watching the full source-matched artifact, not sampling only. Use the gate's allowed decision vocabulary; keep preview review status separate from final. No approval if the science and cinematic reviewers are the same actor or the producer.
