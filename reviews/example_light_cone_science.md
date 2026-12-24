# Independent scientific ledger — light cones and causality

**Review state:** model and proposed storyboard claims checked; the actual short source was reviewed independently and the vertical video render is still pending. Do not mistake source review for final approval.

- Topic: causal relationships in special relativity (2+1D diagram of flat Minkowski spacetime; one spatial dimension of ordinary 3+1D spacetime omitted for clarity).
- Inertial coordinates: event A at the origin `(x,y,ct)=(0,0,0)`; time direction increases upward.
- Define `r = sqrt(x²+y²)` and `I=(ct)²−x²−y²=(ct)²−r²`. Here `I` is the interval squared, using the time-positive metric `(+,-,-)`. In normalized units set `c=1`; time and spatial distances are represented with consistent units. Keep equal coordinate scales if presenting slopes as physical speed, or label unequal scales.
- Future causal cone includes its null boundary. In flat spacetime, a possible future-directed signal from A to B at speed at most `c` is permitted in principle iff `ct_B≥r_B` and `ct_B>0` (apart from coincident origin). Causal allowance does not prove causation.
- The cone is an event diagram, not a physical material object. A cinematic orbit changes only the diagram's viewed projection; it is not a physical boost, acceleration, or change of coordinates.

## Verified references (accessed 2026-12-24)

| ID | Source | Relevant content |
|---|---|---|
| R01 | Max Planck Institute for Gravitational Physics, Einstein Online, [Special relativity: Spacetime](https://www.einstein-online.info/en/spacetime/) | Inertial observers share a causal structure. The future light cone is potential influence from A, the past cone potential influence on A, and outside events causally separated. |
| R02 | Einstein Online, [light-cone](https://www.einstein-online.info/en/explandict/light-cone/) | Light propagation forms the boundary between possible and impossible causal influence. |
| R03 | Alan Guth, MIT OpenCourseWare, 8.286 Lecture 13, [Spacetime metric and geodesic equation, p. 5](https://ocw.mit.edu/courses/8-286-the-early-universe-fall-2013/fc41e25f42cf7f03ae277d28673419d1_MIT8_286F13_lec13.pdf) | Lorentz invariance and sign classification of the spacetime interval. **This reference uses the opposite signature** from the time-positive convention declared here; negate its interval before comparing signs. |

## Proposed claims and checks

| ID | Proposed claim / visual | Condition | Independent derivation / evidence | Claim status |
|---|---|---|---|---|
| LC01 | This plot shows two space coordinates and one time coordinate, not an ordinary 3D spatial cone. | Flat special relativity; fixed inertial frame; one spatial coordinate suppressed. | R01; explicitly label x, y, ct and show c=1 if normalized. | Verified for storyboard |
| LC02 | Light from A at a constant speed c forms the future null boundary; `ct=r`, hence `I=0`. | A and B distinct, future B; propagation in vacuum. | `r=c t` for emitted light, substitute into I. R01–R02. | Verified for storyboard |
| LC03 | A future interior point `ct>r≥0` is timelike: influence from A is possible by a slower-than-light signal. | Potential, not actual influence; A and B distinct. | `v=r/t<c`, `I>0`; B=(0.6,0.8,2) gives r=1, I=3 and v/c=0.5. | Verified for storyboard |
| LC04 | A distinct future boundary point can be reached by a light signal, so it is included in the region that is causally reachable. | `ct=r>0`. | B=(1.2,1.6,2) gives r=2, I=0 and v/c=1. | Verified for storyboard |
| LC05 | A point outside the double cone `abs(ct)<r` is spacelike relative to A and cannot exchange a causal signal with A travelling at or below c. | Flat relativity and conventional causal signal constraint. | B=(1.2,1.6,1) gives r=2, I=−3 and v/c=2 would be required for A→B, hence impossible. R01–R02. | Verified for storyboard |
| LC06 | The past cone contains past events from which influence on A is possible. | `ct<0`, `abs(ct)≥r`; not future causation backwards in time. | Reverse from future signal argument; R01. | Verified for storyboard |
| LC07 | A camera rotation or tilt reveals the same causal geometry; it does not transform the observer's physical inertial frame. | Camera only; no Lorentz boost computed. | Camera motion changes rendered projection; models fixed. Recheck actual scene. | Verified as requirement; render pending |
| LC08 | Inertial observers agree on interval type. | Proper, time-oriented Lorentz transformations; declared signature. | Under x-direction boost, `x'=γ(x−βct)`, `ct'=γ(ct−βx)`, y unchanged; direct algebra cancels terms, giving `I'=I`. R03 with sign conversion. | Verified for storyboard; only include if video claims it |

## Explicit edge cases

- Origin (coincident event) has zero interval but is not a distinct signal endpoint. Do not classify every zero interval as a non-zero-distance photon path.
- A boundary signal uses speed c; phrasing “only strictly inside” excludes light and fails.
- A point with ct<0 is in the past direction. Do not animate emitted future light toward the past marker as a physical signal.
- Do not show an actual superluminal signal to demonstrate a forbidden point. Dotted geometry/label is permissible if explicitly described as hypothetical/forbidden, not transmitted energy.
- A spacelike pair has no invariant time ordering. Do not claim an absolute “future” for members outside the cone merely because ct>0 in the drawn frame.

## Independent model test plan

`python -m unittest discover -s tests -p "test_scientific_invariants.py" -v`.

- Check parameterized upper/lower null generators by independent radial distance and time sign.
- Check representative timelike/null/spacelike sample pairs using squared intervals and radial speed requirement.
- Verify rotational symmetry, sign classes and 2+1D boost invariance (boost x and ct, preserve y).
- Verify proper boost preserves direction on nonzero null/timelike samples and exhibits frame-dependent coordinate time ordering of a spacelike pair.
- Verify invalid radius and direction fail, no origin division.

## Review disposition

| Gate | Status | Evidence |
|---|---|---|
| S1 | PASS for proposed claims | R01–R03 and independent derivations above. |
| S2 | PASS for proposed claims | Consistent time-positive signature; example classifications verified mathematically. |
| S3 | PASS for proposed claims | Flat 2+1D illustration with c=1 and labeled coordinate interpretation. |
| S4 | PENDING | Inspect actual rendered scene and spatial/time scale mapping. |
| S5 | PASS — model only | 8/8 independent invariant tests passed (see command above); no rendered-scene claim. |
| S6 | PENDING | Check actual script, in-video assumptions, labels and timing. |
| S7 | PENDING | No final MP4 inspected. |

## Existing landscape baseline — sampled-frame review

Source: `scenes/cinematic_gallery.py::CinematicLightCone` from v0.2.
Exact MP4 from completed v0.2 workflow: `CinematicLightCone.mp4`, SHA-256 `1c80edd6a254484ca087ab2b897bc1cec47f19db4c4db1f31c10a98c9273d69b`, 854×480, 15 fps, 11.533 s.
Review method: 12 approximately one-second-spaced rendered frames and source inspection; **not full continuous playback**.

- Null surface, equal axis scales in code, time-positive sign convention and c=1 label agree. Top/bottom time labels are consistent with past/future, and sampled frames reveal the same event geometry from multiple viewpoints.
- Baseline does not label both spatial axes, state flat 2+1D scope on screen, or explicitly classify inside/on/outside causal events. The equation is shown but not explicitly declared as the boundary equation. This is adequate as a geometry demo but not sufficient for a standalone causal-concept short.
- The new portrait scene includes distinct x, y, ct labels, a later-time slice and explicit three-way causal comparison. It must be validated separately.

## Independent source inspection of the portrait short

File: `scenes/shorts_gallery.py::LightConeShort`; intended 32 s, 9:16. Independently reviewed exact file SHA-256 `5d95a2255f082a29c179c2b72f76dca7583b8f47428264740f08b6b9a88c3d88` (revised captions verified); portrait margins helper SHA-256 `f0afe739edb8c7209d147cacc96607d7d171a311b69ffcf7efe69c2bc7933728` (10% left, 18% right, 12% top, 22% bottom in source). The following are **planned beat boundaries from the source**, not observed rendered timestamps.

| Claimed beat | Source duration (s) | Claim ledger IDs | Source check |
|---|---:|---|---|
| Introduce coordinates and event | 0–3.7 | LC01 | Axes use equal lengths 3.20 and equal spans [-2.2,2.2]; x, y, ct fixed-orientation labels; origin dot at zero. Revised first card explicitly says flat spacetime, x, y and ct, and one spatial axis omitted; c=1 shown. |
| Show emission boundary | 3.7–8.7 | LC02 | “Light sets the edge”; radius r=ct. Ring uses `light_cone_point(r,a,+1)`; all generator endpoints satisfy ct=r. Radius tracker changes the time slice. |
| Show past/future | 8.7–13.0 | LC06 | Past uses direction -1; future +1. Revised subtitle states future is reachable from here; past can reach this event. |
| Compare fixed later time | 13.0–17.1 | LC02–LC05 | “Same later time”; slice ct=1.5 and light boundary r=1.5. All three markers use common ct, preventing invalid comparison across times. |
| Inside | 17.1–20.7 | LC03 | “Inside the cone”; a slower-than-light signal could reach this event. Marker (.4,.3,1.5): r=.5, I=2, v/c=1/3. Straight possible sublight path. |
| Boundary | 20.7–23.7 | LC04 | “Edge: light speed”; marker (1.2,.9,1.5): r=1.5, I=0, v/c=1. Straight possible null path. |
| Outside | 23.7–27.7 | LC05 | Marker (-1.6,-1.2,1.5): r=2, I=-1.75, hypothetical v/c=4/3. No purported signal drawn. |
| Payoff | 27.7–32.0 | LC03–LC05, LC07 | “Causal reach” distinguishes potential causal access and no causal signal outside. Final card now explicitly defines I=(ct)^2−r^2. |

LC08 (frame invariance under actual Lorentz transforms) verified as a background fact only, not claimed by the portrait scene; cinematic orbit is a view change, not an observer transformation.

Review notes sent to Agent 1 and all three corrections verified applied in the revised source: explicit flat spacetime in initial caption, unambiguous past/future directions and definition of I. Subsequent shorter caption titles and stricter portrait safe margins were independently re-reviewed against the exact file hashes above. No mathematical or scientific meaning changed. Both revised code and model inspection pass; visual text size, contrast and semantic correspondence must still be assessed on the actual 9:16 render.

- Portrait source/claim verification: **PASS**, with verified geometry, conditional causal language and scope caveat.
- Independent model tests: **8/8 PASS** using `python -m unittest discover -s tests -p "test_scientific_invariants.py" -v`.
- Aggregate pure-Python suite including other agents' current tests: **45/45 PASS** at review time, using `python -m unittest discover -s tests -v`. Test count may expand.
- Import/smoke and continuous playback of exact portrait final video: **PENDING**, not claimed.
- Scientific rubric: 26/26 assessed source/model points; 4 points for rendered correspondence unassessed. Minimum stage score is 27/30; do not treat the partial score as a stage score, round it up, normalize it or mark either preview/final as passed until the exact corresponding MP4 is reviewed. Manifest fields: `decision=pending`, `actual_video_reviewed=false`, `score=null`. Source SHA-256 is not a Git commit or video SHA-256.
- S4, S6: source inspection passes; rendered semantics, legibility, motion and same-time slice readability must still be verified. S7 final MP4 gate remains pending.

Overall: **PENDING_RENDER**. Not approved for publication until exact final visual and audio (if later added) claims are rechecked.
