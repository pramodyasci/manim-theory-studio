"""Small renderer-agnostic orchestration around Manim's native fixed-frame API.

A caption cut at a semantic beat boundary is deliberate: old and new cards
must never occupy the same screen lane during a multi-second camera glide.
No frames are rendered between remove and add. This is not collision detection.
"""

def replace_fixed_hud(scene, old, new):
    """Unregister and remove the old card, then register the new one at once."""
    if old is new:
        raise ValueError("old and new HUD cards must be distinct")
    if old is not None:
        scene.remove_fixed_in_frame_mobjects(old)
        scene.remove(old)
    if new is not None:
        scene.add_fixed_in_frame_mobjects(new)
    return new
