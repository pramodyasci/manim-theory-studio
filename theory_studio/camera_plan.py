"""Renderer-independent shot design and validation.
Angles are in degrees, phi measured from +z; zoom is image scale, not a lens model.
"""
from dataclasses import dataclass
from math import isfinite

def finite(values):
    return all(isfinite(v) for v in values)

def smootherstep(t: float) -> float:
    """Quintic ease: zero velocity and acceleration at both ends."""
    t=max(0.0,min(1.0,t))
    return t*t*t*(t*(t*6-15)+10)

def nearest_azimuth(current: float, target: float) -> float:
    """An equivalent heading within 180 degrees of the current angle."""
    if not finite((current,target)):
        raise ValueError("angles must be finite")
    return current+(target-current+180.0)%360.0-180.0

@dataclass(frozen=True)
class Shot3D:
    name: str
    phi: float
    theta: float
    zoom: float=1.0
    center: tuple[float,float,float]=(0.0,0.0,0.0)
    gamma: float=0.0
    def __post_init__(self):
        if len(self.center)!=3 or not finite((self.phi,self.theta,self.zoom,self.gamma,*self.center)):
            raise ValueError("camera coordinates must be finite 3-vectors and angles")
        if not 0.1 <= self.phi <= 179.9:
            raise ValueError("avoid camera poles (0 and 180 degrees)")
        if not 0.25 <= self.zoom <= 4:
            raise ValueError("zoom must be between 0.25 and 4")

SHOTS={
    "establish": Shot3D("establish",65,-55,0.78),
    "hero": Shot3D("hero",67,-35,0.96),
    "overhead": Shot3D("overhead",7,-90,0.88),
    "profile": Shot3D("profile",86,-90,0.90),
    "detail": Shot3D("detail",63,-35,1.25),
    "reverse": Shot3D("reverse",70,110,0.88),
}

def fit_width(width: float,height: float,aspect: float,padding: float=0.25,
              min_width: float=0.5) -> float:
    """2D frame width that contains the bounding rectangle with padding."""
    if not finite((width,height,aspect,padding,min_width)) or min(width,height,padding)<0 or aspect<=0 or min_width<=0:
        raise ValueError("invalid frame dimensions")
    return max(width+2*padding,(height+2*padding)*aspect,min_width)
