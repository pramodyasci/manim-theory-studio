"""Cairo-first cinematic shot choreography, built on Manim CE camera APIs."""
from dataclasses import replace
from manim import DEGREES, ThreeDScene, MovingCameraScene
from .camera_plan import Shot3D, SHOTS, nearest_azimuth, smootherstep, fit_width

class CinematicThreeDScene(ThreeDScene):
    """Use named shot presets, explicit angles, or controlled orbit sweeps.

    The rig owns camera moves: do not mix unmanaged ambient camera updates
    with these methods. Target centers are scene coordinates. A push-in is
    zoom plus reframing; it is not physical lens bokeh or dolly simulation.
    """
    def begin_shot(self, shot: str | Shot3D="establish"):
        shot=SHOTS[shot] if isinstance(shot,str) else shot
        self._shot=shot
        self.set_camera_orientation(phi=shot.phi*DEGREES,theta=shot.theta*DEGREES,
            gamma=shot.gamma*DEGREES,zoom=shot.zoom,frame_center=shot.center)

    def cut_to(self, shot: str | Shot3D):
        self.begin_shot(shot)

    def glide_to(self, shot: str | Shot3D, seconds: float=2.5, added_anims=(),
                 shortest=True):
        if seconds<=0: raise ValueError("shot duration must be positive")
        target=SHOTS[shot] if isinstance(shot,str) else shot
        if shortest:
            target=replace(target,theta=nearest_azimuth(self._shot.theta,target.theta))
        self.move_camera(phi=target.phi*DEGREES,theta=target.theta*DEGREES,
            gamma=target.gamma*DEGREES,zoom=target.zoom,frame_center=target.center,
            added_anims=list(added_anims),run_time=seconds,rate_func=smootherstep)
        self._shot=target

    def orbit(self, degrees: float=45, seconds: float=3.0, added_anims=()):
        self.glide_to(replace(self._shot,name="orbit",theta=self._shot.theta+degrees),
                      seconds,added_anims,shortest=False)

    def push_in(self, center=None, zoom: float=1.15,seconds: float=2.0,added_anims=()):
        target=replace(self._shot,name="push-in",zoom=zoom,
                       center=self._shot.center if center is None else tuple(center))
        self.glide_to(target,seconds,added_anims)

    def pull_back(self,zoom: float=0.8,seconds: float=2.0,added_anims=()):
        self.glide_to(replace(self._shot,name="pull-back",zoom=zoom,center=(0,0,0)),
                      seconds,added_anims)

    def elevation(self, phi: float, seconds: float=2.5, added_anims=()):
        self.glide_to(replace(self._shot,name="elevation",phi=phi),seconds,added_anims)

class Cinematic2DScene(MovingCameraScene):
    """Compose 2D close-ups and tracking shots on CE's moving camera frame."""
    def focus(self,mobject,seconds: float=2.0,padding: float=0.45,min_width: float=1,
              added_anims=()):
        frame=self.camera.frame
        aspect=frame.width/frame.height
        width=fit_width(mobject.width,mobject.height,aspect,padding,min_width)
        self.play(frame.animate.move_to(mobject).set(width=width),*added_anims,
                  run_time=seconds,rate_func=smootherstep)

    def pan_to(self,point,seconds: float=2.0,added_anims=()):
        self.play(self.camera.frame.animate.move_to(point),*added_anims,
                  run_time=seconds,rate_func=smootherstep)

    def zoom_out_to(self,width,point,seconds: float=2.0,added_anims=()):
        self.play(self.camera.frame.animate.move_to(point).set(width=width),
                  *added_anims,run_time=seconds,rate_func=smootherstep)
