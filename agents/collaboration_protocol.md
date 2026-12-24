# Three-agent coordination protocol

## Active development
- **Production Engineer (Agent 1):** builds code, previews and final renders.
- **Science Examiner (Agent 2):** independent claim ledger, invariant tests, review of actual video, no scientific errors allowed.
- **Cinematic Director (Agent 3):** independent actual-video review, camera choreography, mobile legibility, animation quality, technical QA.
- **Project owner:** only authority for final publishing/scheduling approval.
- **Muse:** primary production operator for future submissions, including all external voice/music/effects and final assembly. It supplies the script, exact composed MP4, source commit and any measured caption timings. The ChatGPT production/repository engineer fixes reusable limitations based on two independent examiners. Muse is not directly connected or automatically invoked and cannot approve its own output.

## Communication via GitHub
Use one project issue and focused pull requests; record project ID, source commit, MP4 SHA-256, review report locations, severity, timecode, expected correction and retest. Never post secrets or personal data in public issues. Private/unreleased video assets stay in authorized storage. No API-key-dependent orchestration is required. The manifest coordinates evidence, not an external AI service.

## Iterative loop
1. Owner or Muse selects an original idea. Production Engineer fills storyboard and manifest.
2. Science Examiner checks the proposed claims before construction.
3. Muse or Production Engineer builds/reuses visual components and renders the preview. Muse assembles finished audio independently; the repository itself has no audio tools.
4. Production Engineer records technical evidence for the exact externally composed MP4 when applicable; Science and Cinematic agents independently inspect the actual preview and issue review reports.
5. A critical scientific or visual/technical defect blocks advancement, regardless of score. Agent 1 revises and resets all affected evidence (source commit, preview hash, both reviews).
6. Preview gate: science ≥27/30, cinematic ≥63/70, total ≥90/100, no critical findings, successful decode, exact artifact and revision match, distinct reviewer IDs.
7. Render final from the same source revision. Run fresh technical QA and independent reviews of final MP4. The final gate is not satisfied by preview reviews.
8. After the gate says ready_for_owner_review, share final actual file for approval.
9. Record explicit owner approval only after receiving it for this exact file. No publishing is implemented by the gate. Do not publish without approval.

Use `scripts/project_status.py` to evaluate manifests and compare actual MP4 bytes. A reviewer's written pass is necessary but not sufficient. Tool checks do not prove every scientific or aesthetic claim. A fresh model/session may be used for independent review; this repository does not launch persistent AI agents by itself.
