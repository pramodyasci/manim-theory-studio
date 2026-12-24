---
name: manim-theory-studio
description: Build scientifically accurate original mathematics and theoretical physics concept animations by reusing Manim CE and compatible upstream modules.
---
# Workflow
Read AGENTS.md, sources/catalog.md, catalog.json and docs/verification.md.
Select a concept, derive its equations and assumptions, select existing modules from the catalog, then combine them into an original storyboard. Parameterize only what the concept demands. Use existing scene examples as integration patterns, not fixed video templates. Record licensing for any outside code/assets. Add numerical tests, run the preview render, inspect the animation and then render final output. Keep explanatory narration or music optional. Never claim an unrendered example is production-ready.

Use `docs/cinematic_direction.md`: plan explicit establishing, hero, detail and comparison viewpoints; use the reusable cinematic camera and motion modules instead of ad hoc camera moves. Prioritize scientific clarity, original compositions, continuous purposeful motion and camera-safe labels.

For Shorts/Reels, use the native portrait catalog shorts_catalog.json and scripts/render_short.py. Read agents/collaboration_protocol.md and docs/short_form_workflow.md. Use the evidence gate for independent science and cinematic review of the exact MP4; do not self-approve. Muse onboarding is in agents/muse_handoff.md.

For v0.5 script/audio/caption production, read docs/script_audio_subtitles.md and validate examples/production/script.json as a blueprint. Keep research and the claim ledger independently reviewed. Import authorized audio with verified hashes, use actual word timestamps for animation bookmarks and cue highlights, then finish through scripts/finish_short.py. Review the exact finished MP4 at native sizes, with audio and captions, before owner approval.
