# v0.2 Light Cone cinematic baseline — inspected preview

**Verdict: BASELINE INSPECTED, NOT FINAL-REVIEWED.** This is a real render of the existing landscape demonstration and an input to new portrait development, not a scientific or cinematic release approval.

- Scene: `scenes/cinematic_gallery.py`, `CinematicLightCone`
- Revision: `7fe7ecb3107a1ac7e37e1e63f508b9b120f5b669`
- CI run: [51561590151](https://github.com/pramodyasci/manim-theory-studio/actions/runs/51561590151)
- Artifact: `CinematicLightCone.mp4` (downloaded CI preview).
- SHA-256: `1c80edd6a254484ca087ab2b897bc1cec47f19db4c4db1f31c10a98c9273d69b`
- Actual media evidence: ffprobe, complete ffmpeg decode, low-resolution sampled luma QA, extracted 1 Hz contact sheet spanning the video, and individually inspected full-resolution sampled frames at approximately 0.5, 5 and 10.5 s. Full normal-speed playback and final phone/upload preview were not evaluated; do not infer a pass from sampled evidence.
- Audio: no audio stream (silent).
- Technical: 854×480 (landscape), 15 fps, 11.533 s, H.264/yuv420p MP4, decode passes.
- Automated inspection (`--profile inspect`): 46 frames sampled at 4 fps; mean absolute luma difference 0.4352; 37.78% of sampled transitions candidate near-static (not actual frozen-frame percentage); one near-static candidate interval 1.50–3.25 s; no near-black candidate intervals. This supports investigation, not a verdict on actual smoothness.
- Portrait final profile fails: wrong resolution, duration and fps. Expected for a landscape preview; do not publish this as the new Short.

## Timestamped observations

| Approximate time | Sampled observation | Assessment / improvement for vertical short |
|---|---|---|
| 0.00–1.00 s | Large high-contrast title states result; dark open frame, emerging dim axes and central point; equation appears at bottom. | Start with an immediately visible core geometry or striking question: “What can this event affect?” Make a reference event and meaningful marker visible from the first beat. |
| 1.50–3.25 s | Luma near-static candidate covers gradual dim axis construction and small changes. | Not proven frozen; the small axis movements barely register visually. Shorten the setup, increase contrast, introduce explanation or a more meaningful reveal. |
| 3–5 s | Wireframe future/past lobes emerge; line generators become visible. | Strong geometric reveal. Increase surface/line contrast at phone scale; explicitly identify spatial plane vs time and light-speed boundary. |
| 5–8 s | Clear cyan upper and magenta lower line generators meeting at highlighted origin; rotating perspective motivates 3D interpretation. | Preserve the consistent central event. Label time vs spatial dimensions explicitly (the original labels are only small ct>0/ct<0). Use labels or line style in addition to color. |
| 8–10 s | The cone pivots toward an almost side-on projection. | Good alternate viewpoint. Use it to communicate a new relationship (e.g., compare inside/on/outside path or cross-section); otherwise it is rotation of unchanged evidence. Do not imply the physical null geometry changes with camera tilt. |
| 10–11.53 s | Returns to angled cone; same title and formula, no new explanatory state in sampled frames. | For short-form story, conclude with an actual causal example/payoff rather than only the unchanged null cone. Give formula a separate readable beat, not tiny permanent footer. |

## Reuse and correction priorities

1. **Keep** the high-contrast dark background, central origin, contrasting past/future colored generators, wireframe cone and motivated orbit/side angle.
2. **Change** visual hierarchy for native portrait. The title and permanent formula may work on desktop but the tiny ct labels and equation are not phone-scale-ready. Compose separately, with conservative essential-content safe area. Keep central geometry large but avoid cropping it during viewpoint changes.
3. **Add** the actual causal story: origin event; one suitably placed inside event/path (slower-than-light possible), on-cone light-speed path, and outside event (not reachable by light from the origin), with label time direction. Explain model assumptions accurately with science review. The existing video depicts null geometry but does not concretely teach interpretation of all three causal regions.
4. **Improve** hook and pacing: first-two-second visual question, progressive beats with meaningful motion, clear causal insight at end; avoid decorative orbit alone. Expect 25–40-second native portrait storyboard rather than extending this 11.5-second clip with filler.
5. Verify an actual rendered portrait preview and exact final video; do not conclude the new short passes based on this landscape baseline.

No final cinematic score is assigned because full playback, final profile and independent science sign-off are absent. Required review evidence remains incomplete.

## Evidence record (non-release)

```json
{
  "role": "cinematic",
  "reviewer_id": "cinematic-director-agent-3",
  "source_commit": "7fe7ecb3107a1ac7e37e1e63f508b9b120f5b669",
  "video_sha256": "1c80edd6a254484ca087ab2b897bc1cec47f19db4c4db1f31c10a98c9273d69b",
  "decision": "NOT_REVIEWED",
  "score": 0,
  "critical_findings": ["Landscape/duration/15 fps baseline cannot pass native portrait final profile", "No complete normal-speed playback review"],
  "actual_video_reviewed": false,
  "report": "reviews/v02_light_cone_cinematic_baseline.md"
}
```

Score 0 here is a non-release evidence sentinel, not a rating of the baseline's aesthetic merit.
