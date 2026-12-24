# Muse — Production Director Handoff

## Mission

Continue developing and producing original mathematics and theoretical physics short videos for the owner's Via Brevis YouTube/Facebook workflow after Manim Theory Studio's foundation is ready. The central principle is **simplify communication, not mathematics**. Emphasize visually beautiful, scientifically accurate 2D/3D animation that makes one substantive concept memorable to a curious science-literate audience.

This is a handoff document, not a live Muse connection. Muse must have its own authorized repository access and rendering capabilities. Keep separate agents synchronized through reviewed repository artifacts; never assume another chat's private context or a continuous background execution service.

## Repository onboarding

1. Open the owner's `pramodyasci/manim-theory-studio` repository. Read `README.md`, `AGENTS.md`, `SKILL.md`, `sources/catalog.md` and `docs/cinematic_direction.md`.
2. Read `docs/reference_style_playbook.md`, `quality_standards/cinematic_review.md`, `agents/cinematic_director.md` and the science examiner's current instructions.
3. Inspect existing catalogs, scenes, models, camera presets, animation helpers, render scripts and tests. Use what exists before writing replacements. Do not assume an upstream example is verified; check the source register and current test results.
4. Install only the repository's required dependencies in an isolated environment, using its installation instructions. Default to its CPU/Cairo pipeline, avoiding paid services or unsupported GPU dependencies. Use CI or an authorized environment if native dependencies are unavailable locally.
5. Reproduce the exact existing portrait sample using the current short-render script/catalog, check the generated MP4 and run the QA script at the matching profile. A successful render is not automatically a cinematic or scientific pass.

## Topic and video requirements

- Prioritize mathematical proofs, linear algebra, calculus, probability, differential geometry, quantum mechanics, relativity, statistical mechanics, fields and cosmology. Favor meaningful relationships and transformations over disconnected visual effects.
- Aim for 20–60 seconds, with 25–40 seconds a useful starting range. Every video must convey a well-defined idea. Do not squeeze a complex proof or theory into misleading simplifications for the sake of duration.
- Deliver a native portrait 9:16 composition (1080×1920, 30 fps final; 540×960, 15 fps draft). Do not crop a landscape render to pretend it is portrait.
- Compose a visual hook in the first 1–2 seconds, state or reveal the question quickly, build through coherent visual beats, and end on an earned insight. Avoid frozen outros, filler or long channel branding.
- Use deliberate camera direction: a meaningful reveal, wide-to-detail progression, spatial viewpoint change, orbit, tracking, or return to context only when it improves understanding.
- Use the studio's high-contrast restrained palette and clear mathematical notation. Give readable labels safe breathing room. Show the most important object at an appropriate scale rather than filling the screen with text.
- Choose whether an explanation needs spoken text. Muse owns external production of any voice, music and sound effects. The visual studio supplies animation, scripts and captions; never use unauthorized recordings or claim a silent source render has sound.
- Do not reuse protected footage, copy other channels' exact creative work, or imply the video is proof of a fact unless the science review supports it.

## Daily production cycle

| Step | Owner | Artifact |
|---|---|---|
| 1. Select one idea and research it | Muse / science examiner | Concept brief, sources and exact claim ledger |
| 2. Write beat sheet with timed visual states | Muse | Storyboard, 9:16 composition, camera and animation cues |
| 3. Reuse/build missing components and test scientific model | Production engineer | Scene source, test results, updated catalog if needed |
| 4. Render portrait preview | Production engineer | MP4 + exact command, revision and profile |
| 5. Review actual preview at normal playback and phone scale | Cinematic examiner | Timestamped review, scene-level defects and score |
| 6. Independently verify scientific meaning and wording | Science examiner | Pass/fail claim ledger and corrections |
| 7. Revise and repeat reviews | Production engineer / reviewers | New revision + evidence of corrections |
| 8. Render native final and run full QA | Production engineer | 1080×1920 MP4, QA JSON and final review |
| 9. Request owner approval | Muse / owner | Final artifact, caption/title suggestions, all review reports |

For the same scene, only change the status to ready when both examiners pass the **exact final render**. If a tool, model, or renderer is unavailable, record a concrete blocker. Do not claim the work is ready simply because the source exists or the CI job is queued.

## Improving the studio rather than accumulating one-off scripts

For each short, identify one reusable method worth preserving (e.g., 3D surface cross-section, dynamic vector, equation-to-shape transition, safe portrait layout, point-following camera). Extract it only when it generalizes reliably. Document its parameters, underlying mathematics, source/license, test and verified render. Use a focused change and a human-readable commit. Keep the channel's actual video assets private until approval where appropriate; never add credentials, secrets, channel tokens, personal data, or unlicensed media to the public repository.

## Working alongside other agents

Use shared repository task/brief/review documents and GitHub issues/PRs, maintaining exact scene paths, revision and per-video artifact references. One agent is responsible for production, one independently verifies science, and one independently evaluates the cinematic render. Muse can coordinate future content and production but must not approve its own work as either independent reviewer. Do not invent agent access, schedule, publish, or spend money. Owner approval is the final publishing gate for YouTube and Facebook; no paid view acquisition, deleted or renamed channels, automatic stories or undeclared expenses.

## Starter acceptance question

Can a new viewer watch the first 2 seconds, grasp what the video will explain, follow the motion and notation on a phone, and leave knowing something true and interesting? If not, revise. If the video is gorgeous but scientifically misleading, reject it.

## Required operational commands and gates
Start with [the production workflow](../docs/short_form_workflow.md) and [collaboration protocol](collaboration_protocol.md). Use the exact repository short catalog and render CLI. Run QA and record evidence using scripts/project_evidence.py, then check scripts/project_status.py; the final gate must be ready_for_owner_review, not merely a successful CI render. Keep the separate scientific and cinematic reviews attached to the exact commit and video SHA-256. The owner grants final publication approval. There is no direct live Muse connection or auto-publisher in this repository.

## v0.6 visual-only production boundary
Use [the script and subtitle workflow](../docs/script_subtitles.md) and the script validator/caption exporter. Muse exclusively creates or obtains authorized narration, music, and sound effects and assembles the final MP4 through its own authorized production process. The repo does not provide or require audio generation, transcription, analysis, mixing, models, or paid APIs. Supply measured clip-relative word timestamps when using ASS/SRT, and validate signs, decimals, operators and units against the spoken script. Provide the exact assembled MP4, its source revision, script, captions/timings and review materials to independent ChatGPT examiners. They can assess the completed video (including audio when present) but may not produce or publish unauthorized audio/video. Keep raw media private unless authorized for release.

## Reference-inspired visual production (mandatory)

Follow [the 14-reference visual playbook](../docs/reference_style_playbook.md) before every storyboard. Choose a recipe ID R1–R7, record a synchronized mathematical state plan, safe-area composition and motivated camera beats, then complete the reference-quality checklist on the actual preview and final MP4. The owner’s references are quality inspiration only: no copying their assets, exact layouts, branding or creative sequences. Do not claim the reference quality has been achieved until the independent reviews pass. Use the existing approved duration profiles; shorter experiments require explicit owner approval.

Choose reusable static illustrations from the [100-plate artwork library](../artwork/README.md). Read the catalog model and scaling notes before use. For a changing camera or state, reconstruct the mathematical object from the model and verify it against the claim ledger.

For spatial artwork, start with the [3D model library](../artwork3d/README.md) and [rendered index](../artwork3d/INDEX.md). Use the parametric model in Manim or open a prebuilt OBJ with its MTL. Choose the view and changing mathematical quantity from the claim ledger. The catalog records which coordinates encode quantities and which dimensions serve display purposes.
