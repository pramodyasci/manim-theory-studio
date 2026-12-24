"""Parametric space curves with transported tube frames and companion geometry."""
from math import acos, atan2, cos, exp, floor, hypot, pi, sin, sqrt

TAU = 2 * pi
AQUA = "#56D9E9"
GOLD = "#FFD085"
ROSE = "#FA86B4"
LILAC = "#A99AF9"


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def mul(a, k):
    return tuple(x*k for x in a)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w-z*v, z*u-x*w, x*v-y*u


def unit(a):
    return mul(a, 1 / sqrt(dot(a, a)))


def tube(curve, domain=(0, TAU), thickness=.055, color=AQUA, steps=112,
         closed=False):
    """Sample a moving normal frame. Correct accumulated twist for closed paths."""
    lo, hi = domain
    tangents = []
    normals = []
    for i in range(steps+1):
        t = lo+(hi-lo)*i/steps
        h = (hi-lo)*1.e-5
        back = curve(max(lo, t-h))
        ahead = curve(min(hi, t+h))
        tangent = unit(add(ahead, mul(back, -1)))
        reference = normals[-1] if i else min(((1,0,0),(0,1,0),(0,0,1)),
                                               key=lambda p: abs(dot(tangent,p)))
        normal = unit(add(reference, mul(tangent,-dot(reference,tangent))))
        tangents.append(tangent)
        normals.append(normal)
    if closed:
        tangents[-1] = tangents[0]
        twist = atan2(dot(tangents[0],cross(normals[-1],normals[0])),
                      dot(normals[-1],normals[0]))
        for i, (n, t) in enumerate(zip(normals,tangents)):
            a = twist*i/steps
            normals[i] = add(mul(n,cos(a)),mul(cross(t,n),sin(a)))
        normals[-1] = normals[0]
    def surface(u, v):
        k = min(steps,max(0,(u-lo)/(hi-lo)*steps))
        i = min(steps-1,floor(k))
        blend = k-i
        def interp(seq):
            return unit(add(mul(seq[i],1-blend),mul(seq[i+1],blend)))
        tangent = interp(tangents)
        n = interp(normals)
        b = unit(cross(tangent,n))
        n = cross(b,tangent)
        return add(curve(u), add(mul(n,thickness*cos(v)),mul(b,thickness*sin(v))))
    return dict(fn=surface,u=domain,v=(0,TAU),color=color,nu=steps,nv=10)


def models():
    out = []
    def record(key,title,formula,note,layers):
        out.append(dict(id=key,title=title,family="Space curves and constructions",
                        formula=formula,note=note,layers=layers))
    def one(key,title,formula,note,curve,domain=(0,TAU),closed=False,steps=128):
        record(key,title,formula,note,[tube(curve,domain,steps=steps,closed=closed)])
    def toroidal(t,p,q,phase=0):
        r = 1.55+.58*cos(q*t+phase)
        return r*cos(p*t), r*sin(p*t), .58*sin(q*t+phase)
    for p,q,name in [(2,3,"Trefoil"),(2,5,"Cinquefoil"),(3,4,"Three-four torus knot"),
                     (4,5,"Four-five torus knot")]:
        one("curve-knot-%d-%d"%(p,q),name,f"r=1.55+0.58cos({q}t); (r cos({p}t),r sin({p}t),0.58sin({q}t))",
            "The tube centerline winds around the torus in two directions.",
            lambda t,p=p,q=q:toroidal(t,p,q),closed=True,steps=192)
    one("curve-figure-eight","Figure-eight knot","r=2+cos(2t); (r cos(3t),r sin(3t),sin(4t))",
        "Depth separates the crossings in a planar view.",
        lambda t:((2+cos(2*t))*cos(3*t),(2+cos(2*t))*sin(3*t),sin(4*t)),closed=True,steps=192)
    record("curve-hopf-link","Hopf link","C1=(cos t,sin t,0), C2=(1+cos t,0,sin t)",
           "Two separate closed curves have absolute linking number one.",
           [tube(lambda t:(cos(t),sin(t),0),closed=True),
            tube(lambda t:(1+cos(t),0,sin(t)),color=GOLD,closed=True)])
    record("curve-solomon-link","Solomon link","Two (1,2) torus curves with meridional phases 0 and π",
           "Each component is unknotted; their absolute linking number is two.",
           [tube(lambda t,p=p:toroidal(t,1,2,p),color=c,closed=True) for p,c in [(0,AQUA),(pi,ROSE)]])
    one("curve-viviani","Viviani intersection","(1+cos t,sin t,2sin(t/2))",
        "The centerline satisfies x²+y²+z²=4 and (x−1)²+y²=1; its double point is genuine.",
        lambda t:(1+cos(t),sin(t),2*sin(t/2)),(0,2*TAU),True)
    one("curve-spherical-spiral","Spherical spiral","(sin t cos(9t),sin t sin(9t),cos t)",
        "All centerline points have radius one.",lambda t:(sin(t)*cos(9*t),sin(t)*sin(9*t),cos(t)),
        (.04,pi-.04),steps=180)
    one("curve-conical-helix","Conical helix","r=0.22+0.08t; (r cos t,r sin t,0.13t−1.2)",
        "The radius increases linearly with height.",lambda t:((.22+.08*t)*cos(t),(.22+.08*t)*sin(t),.13*t-1.2),
        (0,3*TAU),steps=148)
    one("curve-hyperboloidal-spiral","Hyperboloidal spiral","(cosh(s) cos(7s),cosh(s) sin(7s),sinh(s))",
        "Satisfies x²+y²−z²=1.",lambda s:((exp(s)+exp(-s))/2*cos(7*s),(exp(s)+exp(-s))/2*sin(7*s),(exp(s)-exp(-s))/2),
        (-1.3,1.3))
    one("curve-twisted-cubic","Twisted cubic","(t,t²,t³)",
        "The polynomial curve is nonplanar.",lambda t:(t,t*t,t**3),(-1.25,1.25))
    one("curve-quartic-lift","Quartic moment curve projection","(t,t³,t⁴)",
        "Three coordinate functions of the degree-four moment curve.",lambda t:(t,t**3,t**4),(-1.3,1.3))
    for a,b,c in [(2,3,5),(1,3,4),(3,4,7)]:
        one(f"curve-harmonics-{a}-{b}-{c}",f"Spatial harmonic {a}:{b}:{c}",
            f"(sin({a}t+0.29),sin({b}t+0.73),sin({c}t))",
            "Coordinate frequencies are integer multiples of the same base frequency.",
            lambda t,a=a,b=b,c=c:(sin(a*t+.29),sin(b*t+.73),sin(c*t)),closed=True,steps=192)
    record("curve-helix-projections","Helix and its two projections",
           "C=(t,cos t,sin t); shadows on z=−1.45 and y=−1.45, axial scale 0.35",
           "Fixing one coordinate projects each point orthogonally onto the indicated plane.",
           [tube(lambda t:(.35*t,cos(t),sin(t)),(-TAU,TAU)),
            tube(lambda t:(.35*t,cos(t),-1.45),(-TAU,TAU),.028,GOLD),
            tube(lambda t:(.35*t,-1.45,sin(t)),(-TAU,TAU),.028,ROSE)])
    record("curve-circular-polarizations","Opposite helical polarizations",
           "(0.28t,cos t−1.4,sin t) and (0.28t,cos t+1.4,−sin t)",
           "Side-by-side spatial snapshots with opposite azimuthal winding along the common axis.",
           [tube(lambda t:(.28*t,cos(t)-1.4,sin(t)),(-TAU,TAU)),
            tube(lambda t:(.28*t,cos(t)+1.4,-sin(t)),(-TAU,TAU),color=ROSE)])
    record("curve-helical-ribbon","Ruled helical ribbon","(r cos t,r sin t,0.19t); 0.58≤r≤1.32",
           "The two boundaries have the same pitch and different radii.",
           [dict(fn=lambda t,r:(r*cos(t),r*sin(t),.19*t),u=(-TAU,TAU),v=(.58,1.32),color=LILAC,nu=100,nv=6),
            tube(lambda t:(1.32*cos(t),1.32*sin(t),.19*t),(-TAU,TAU),.035,GOLD)])
    record("curve-tangent-developable","Helical tangent developable","X(t,s)=c(t)+s c′(t); c=(cos t,sin t,0.25t)",
           "One-sided patch; the helix is the singular edge of this parametrization.",
           [dict(fn=lambda t,s:(cos(t)-s*sin(t),sin(t)+s*cos(t),.25*(t+s)),u=(-pi,pi),v=(0,1.6),color=AQUA,nu=84,nv=8),
            tube(lambda t:(cos(t),sin(t),.25*t),(-pi,pi),.04,GOLD)])
    record("curve-helical-screw-lines","Helical screw trajectories","(r cos t,r sin t,0.18t), r∈{0.55,1,1.45}",
           "Three initial radii under the same screw displacement.",
           [tube(lambda t,r=r:(r*cos(t),r*sin(t),.18*t),(-TAU,TAU),.038,c) for r,c in [(.55,GOLD),(1,AQUA),(1.45,ROSE)]])
    record("curve-spherical-orthoframe","Orthogonal great circles","Coordinate-plane intersections with x²+y²+z²=1",
           "A great circle cuts the sphere through its center.",
           [tube(f,color=c,closed=True) for f,c in [(lambda t:(cos(t),sin(t),0),AQUA),
             (lambda t:(cos(t),0,sin(t)),GOLD),(lambda t:(0,cos(t),sin(t)),ROSE)]])
    def stereo(t):
        x,y=1.2+.8*cos(t),.8*sin(t)
        d=1+x*x+y*y
        return 2*x/d,2*y/d,(d-2)/d
    record("curve-stereographic-lift","Stereographic circle lift","(X,Y) ↦ (2X,2Y,X²+Y²−1)/(1+X²+Y²)",
           "Gold is the planar source at z=0; cyan is the inverse stereographic image.",
           [tube(lambda t:(1.2+.8*cos(t),.8*sin(t),0),color=GOLD,closed=True),
            tube(stereo,color=AQUA,closed=True)])
    one("curve-seam","Spherical wavy seam","latitude=0.55sin(2t), longitude=t",
        "A closed path on a unit sphere.",lambda t:(cos(.55*sin(2*t))*cos(t),cos(.55*sin(2*t))*sin(t),sin(.55*sin(2*t))),closed=True)
    one("curve-epicycle-lift","Lifted epicycle","(cos t+0.45cos 4t,sin t+0.45sin 4t,0.55sin 3t)",
        "Two planar rotating vectors and a harmonic height coordinate.",
        lambda t:(cos(t)+.45*cos(4*t),sin(t)+.45*sin(4*t),.55*sin(3*t)),closed=True)
    one("curve-damped-helix","Exponentially damped helix","(0.19t,r cos t,r sin t), r=exp(−0.09t)",
        "The transverse radius decays monotonically along the axis.",
        lambda t:(.19*t,exp(-.09*t)*cos(t),exp(-.09*t)*sin(t)),(0,3*TAU))
    one("curve-saddle-contour","Lifted saddle contour family path","(cos t,sin t,cos 2t)",
        "Space intersection of z=x²−y² and x²+y²=1; height varies around the circle.",
        lambda t:(cos(t),sin(t),cos(2*t)),closed=True)
    record("curve-cylindrical-slices","Skew plane sections of a cylinder","(cos t,sin t,a cos t+b sin t+h)",
           "Two ellipses are sections of a common unit cylinder by distinct planes.",
           [tube(lambda t:(cos(t),sin(t),.7*cos(t)+.4),color=AQUA,closed=True),
            tube(lambda t:(cos(t),sin(t),.7*sin(t)-.4),color=GOLD,closed=True)])
    record("curve-cubic-bezier","Spatial cubic Bézier and control polygon",
           "B(t)=Σ binom(3,i)(1−t)^(3−i)t^i P_i",
           "Gold traces the control polygon. The cyan curve interpolates the two end controls.",
           [])
    pts=[(-1.5,-.8,-1),(-1,1.4,1.6),(1.2,-1.2,1.2),(1.5,.8,-.7)]
    def bezier(t):
        w=[(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3]
        return tuple(sum(w[k]*pts[k][j] for k in range(4)) for j in range(3))
    out[-1]["layers"].append(tube(bezier,(0,1)))
    for a,b in zip(pts,pts[1:]):
        out[-1]["layers"].append(tube(lambda t,a=a,b=b:add(mul(a,1-t),mul(b,t)),(0,1),.028,GOLD,steps=6))
    record("curve-cycloidal-lift","Cycloid and screw lift","(t−sin t,1−cos t,0.32t) with axial scale 0.45 on x",
           "The positive vertical pitch regularizes the planar projection's cusps.",
           [tube(lambda t:(.45*(t-sin(t)),1-cos(t),.32*t),(0,2*TAU)),
            tube(lambda t:(.45*(t-sin(t)),1-cos(t),-.4),(0,2*TAU),.035,GOLD,steps=127)])
    return out
