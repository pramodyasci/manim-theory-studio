# v0.3 — Short-form production pipeline

The project focuses on original mathematics, physics and theoretical concepts for the existing educational channels.

## Targets
- YouTube Shorts and Facebook Reels: native vertical 9:16.
- Default duration 25–40 seconds; acceptance range 20–60 seconds. Longer topics can become sequenced episodes.
- 1080×1920, 30 fps final; 540×960, 15 fps preview.
- No paid service required by the code. Use repo visuals and only authorized assets. Muse handles all audio production and final assembly externally; the studio provides visuals, scripts and captions.
- First 1–2 seconds: show an intriguing mathematical consequence or question with movement. Keep the explanation rigorous and visually motivated.
- Use camera movement to teach: orbit to reveal depth/relationships; change elevation to reveal projections; push in to reveal a local detail; return wide for context.

## Phase 1: Prepare
1. Use `templates/storyboard.md`.
2. Establish source claims and assumptions with the Science Examiner.
3. Locate reusable components in the catalog, then build only missing pieces.
4. Commit the exact source revision and record the full Git SHA in the project manifest.

## Phase 2: Preview
Render the vertical-native scene with the short render CLI. Follow `quality_standards/` and use automatic technical QA, then transfer its measured values to the preview technical record. Obtain independent science and cinematic review reports including true video SHA-256 and source revision. See `agents/collaboration_protocol.md`.

```bash
python scripts/project_status.py projects/light-cone-causality/manifest.json
# Once populated, confirm that the file was not swapped:
python scripts/project_status.py path/to/manifest.json --verify-preview path/to/preview.mp4 --require preview_approved_final_pending
```

## Phase 3: Final
After preview approval, render full HD from the same Git commit. Run QA, review each actual video independently, and bind new evidence to the final video SHA-256. The manifest gate must show `ready_for_owner_review`. A source edit requires re-preview and new evidence. Record owner approval only after the user actually approves. No automated upload or publication is included.

## Evidence structure
See the draft project manifest. Both render stages have:
- `artifact`: path/link to the exact MP4.
- `video_sha256`: lowercase 64-character SHA-256.
- `technical`: source_commit, video_sha256, decision, decoded_ok, width, height, fps, duration_seconds, report.
- `science_review`: source_commit, video_sha256, reviewer_role=science_examiner, reviewer_id, decision, score (0–30), critical_findings, actual_video_reviewed, report.
- `cinematic_review`: same fields, role=cinematic_director, score (0–70).
- Top-level owner_approval is null until explicit owner approval; then role=project_owner, decision=approve, source_commit, video_sha256 and evidence identifier.
- Each `report` points to its actual QA/review report, not a self-attested free pass.

Automated gate checks consistency and hard criteria; it cannot guarantee the truth of a review or judge aesthetics. Do not fabricate data, reviewer identities, source commits or approval.

## Muse takeover
Read `agents/muse_handoff.md` and the master guideline. In future runs, Muse acts as production coordinator and uses the repository's components, QA, storyboards and review contract. It needs its own authorized access to the workspace/repository and a supported renderer. Never assume direct agent-to-agent messaging or always-on compute.

## Executable commands
```bash
python scripts/render_short.py light-cone-short --preview
python scripts/qa_video.py path/to/preview.mp4 --profile preview --json-out preview-qa.json
python scripts/project_evidence.py path/to/manifest.json render preview path/to/preview.mp4 preview-qa.json --source-commit "$FULL_GIT_SHA"
python scripts/project_evidence.py path/to/manifest.json review preview science-review.json
python scripts/project_evidence.py path/to/manifest.json review preview cinematic-review.json
python scripts/project_status.py path/to/manifest.json --verify-preview path/to/preview.mp4 --require preview_approved_final_pending
```

Only after review passes, use the same scene command without --preview, run QA with --profile final, then record render final and two fresh review final records. The evidence CLI validates file hash and exact source binding, and clears downstream approvals on changes. It does not create reviewer judgments.
