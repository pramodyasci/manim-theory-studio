"""Numerically testable geometric models used by the cinematic examples."""
import math

def saddle_height(x,y):
    return 0.3*(x*x-y*y)

def bloch_vector(polar,phase):
    """Pure-state Bloch vector; angles in radians."""
    return math.sin(polar)*math.cos(phase),math.sin(polar)*math.sin(phase),math.cos(polar)

def bloch_probability_zero(polar):
    return math.cos(polar/2)**2

def wave_height(x,y):
    """t=0 snapshot: superposition of two unit-wavenumber spatial waves."""
    return 0.65*(math.sin(x)+math.sin(y))

def light_cone_point(radius,angle,direction):
    """Null event in c=1 units, returned as (x,y,ct)."""
    if radius<0 or direction not in (-1,1):
        raise ValueError("radius must be nonnegative; direction must be 1 or -1")
    return radius*math.cos(angle),radius*math.sin(angle),direction*radius

def null_interval_xyz(x,y,ct):
    return ct*ct-x*x-y*y
