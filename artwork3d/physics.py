"""Original sampled geometry for physics explanations. Coordinates use model units."""
from math import cos, sin, exp, hypot, sqrt, pi

TAU = 2 * pi
TEAL, CORAL, GOLD, BLUE, PURPLE = "#45D8D3", "#FF806F", "#FFD080", "#668AF7", "#BA83FF"


def layer(fn, u, v, color, nu=48, nv=28):
    return dict(fn=fn, u=u, v=v, color=color, nu=nu, nv=nv)


def sphere(center, radius, color):
    def shell(a, b):
        return (center[0] + radius * cos(a) * sin(b),
                center[1] + radius * sin(a) * sin(b), center[2] + radius * cos(b))
    return layer(shell, (0, TAU), (0, pi), color, 24, 12)


def tube(curve, bounds, radius, color, segments=64):
    """Tube around a centerline. Only the centerline encodes scientific data."""
    def skin(u, v):
        p = curve(u)
        a = curve(u - 1e-5)
        b = curve(u + 1e-5)
        tx, ty, tz = (b[i] - a[i] for i in range(3))
        norm = hypot(tx, ty, tz) or 1
        tx, ty, tz = tx/norm, ty/norm, tz/norm
        # For a near-vertical tangent, switch the reference axis.
        nx, ny, nz = (-ty, tx, 0) if abs(tz) < .96 else (0, -tz, ty)
        norm = hypot(nx, ny, nz) or 1
        nx, ny, nz = nx/norm, ny/norm, nz/norm
        bx, by, bz = ty*nz-tz*ny, tz*nx-tx*nz, tx*ny-ty*nx
        return tuple(value + radius*(n*cos(v) + k*sin(v))
                     for value,n,k in zip(p,(nx,ny,nz),(bx,by,bz)))
    return layer(skin, bounds, (0, TAU), color, segments, 8)


def models():
    result = []

    def add(key, title, family, formula, note, layers):
        result.append(dict(id="phys-"+key, title=title, family=family,
                           formula=formula, note=note, layers=layers))

    waves = [
        ("plane-wave", "Traveling plane wave", "h=0.52 cos(2.8x+1.6y)",
         lambda x,y:.52*cos(2.8*x+1.6*y)),
        ("crossing-waves", "Crossing coherent waves", "h=0.32[cos(4x)+cos(4y)]",
         lambda x,y:.32*(cos(4*x)+cos(4*y))),
        ("wave-beats", "Spatial beat envelope", "h=0.34[cos(5x)+cos(6.5x)]",
         lambda x,y:.34*(cos(5*x)+cos(6.5*x))),
        ("two-sources", "Two coherent circular sources", "h=0.3[cos(6r1)+cos(6r2)], sources at (±0.8,0)",
         lambda x,y:.3*(cos(6*hypot(x-.8,y))+cos(6*hypot(x+.8,y)))),
        ("localized-packet", "Gaussian wave packet", "h=exp(−x²−2y²) cos(7x)",
         lambda x,y:exp(-x*x-2*y*y)*cos(7*x)),
        ("membrane-12", "Membrane mode (1,2)", "h=sin(π(x+2)/4) sin(2π(y+2)/4)",
         lambda x,y:sin(pi*(x+2)/4)*sin(2*pi*(y+2)/4)),
        ("membrane-23", "Membrane mode (2,3)", "h=sin(2π(x+2)/4) sin(3π(y+2)/4)",
         lambda x,y:sin(2*pi*(x+2)/4)*sin(3*pi*(y+2)/4)),
        ("degenerate-pair", "Superposed membrane eigenmodes",
         "h=0.6[sin(X)sin(2Y)+sin(2X)sin(Y)], X=π(x+2)/4, Y=π(y+2)/4",
         lambda x,y:.6*(sin(pi*(x+2)/4)*sin(pi*(y+2)/2)+
                         sin(pi*(x+2)/2)*sin(pi*(y+2)/4))),
    ]
    for key,title,formula,h in waves:
        add(key,title,"Wave surfaces",formula,
            "Snapshot of a scalar displacement field on a finite patch. Height units are arbitrary.",
            [layer(lambda x,y,h=h:(x,y,h(x,y)),(-2,2),(-2,2),TEAL,56,48)])

    def orbit(a, e, tilt=0, phase=0):
        def curve(t):
            x, y = a*(cos(t)-e), a*sqrt(1-e*e)*sin(t)
            return (x*cos(phase)-y*cos(tilt)*sin(phase),
                    x*sin(phase)+y*cos(tilt)*cos(phase), y*sin(tilt))
        return curve

    center = sphere((0,0,0),.14,GOLD)
    near = orbit(1.4,.68,.26)
    add("elliptic-orbit","Kepler ellipse about a focus","Orbital geometry",
        "x=a(cos E−e), y=a√(1−e²) sin E, a=1.4, e=0.68",
        "Inclined display plane. E is eccentric anomaly. Uniform E does not represent uniform time.",
        [center,tube(near,(0,TAU),.045,TEAL),sphere(near(1.8),.09,CORAL)])
    outer,inner = orbit(1.7,0,0),orbit(1.25,0,.92)
    add("inclined-orbits","Intersecting orbital planes","Orbital geometry",
        "Two circular paths of radii 1.7 and 1.25 sharing a center; mutual inclination 0.92 rad.",
        "Their planes intersect along a node line. The unequal-radius paths are disjoint.",
        [center,tube(outer,(0,TAU),.04,BLUE),tube(inner,(0,TAU),.04,CORAL),
         tube(lambda t:(t,0,0),(-1.9,1.9),.025,GOLD)])
    a,e=1.15,.48
    binary=orbit(a,e,.24)
    companion=lambda t:tuple(-1.5*q for q in binary(t))
    add("binary-barycenter","Binary barycentric trajectories","Orbital geometry",
        "r2=−1.5r1; m1/m2=1.5", "Bodies shown at the same eccentric anomaly. Sizes are schematic.",
        [tube(binary,(0,TAU),.035,TEAL),tube(companion,(0,TAU),.035,CORAL),
         sphere(binary(2.5),.16,TEAL),sphere(companion(2.5),.11,CORAL),sphere((0,0,0),.06,GOLD)])
    add("hohmann","Hohmann transfer arc","Orbital geometry",
        "Circular radii 1 and 2; transfer ellipse a=1.5, e=1/3.",
        "Coplanar impulsive transfer. The highlighted half-ellipse runs from periapsis to apoapsis.",
        [center,tube(orbit(1,0),(0,TAU),.03,BLUE),tube(orbit(2,0),(0,TAU),.03,TEAL),
         tube(orbit(1.5,1/3),(0,pi),.055,GOLD)])
    add("apsidal-precession","Precessing apsidal direction","Orbital geometry",
        "r=1.25/(1+0.37 cos(0.92θ))", "Illustrative precessing trajectory; parameters prescribe geometry.",
        [center,tube(lambda t:(1.25*cos(t)/(1+.37*cos(.92*t)),1.25*sin(t)/(1+.37*cos(.92*t)),0),
                     (0,4*TAU),.026,CORAL,240)])

    for key,title,ax,ay,delta in [
        ("linear-polarization","Linear polarization",.72,.55,0),
        ("circular-polarization","Circular polarization",.72,.72,pi/2),
        ("elliptic-polarization","Elliptic polarization",.78,.35,pi/2)]:
        trace=lambda t,ax=ax,ay=ay,delta=delta:(t,ax*cos(3*t),ay*cos(3*t+delta))
        layers=[tube(trace,(-2.3,2.3),.043,TEAL),tube(lambda t:(t,0,0),(-2.4,2.4),.025,GOLD)]
        for k in range(11):
            t=-2.2+.44*k
            p=trace(t)
            if hypot(p[1],p[2])>.02:
                layers.append(tube(lambda s,t=t,p=p:(t,s*p[1],s*p[2]),(0,1),.014,BLUE,2))
        add(key,title,"Field polarization",
            f"E_y={ax}cos(3x), E_z={ay}cos(3x+{delta:.6g})",
            "Spatial snapshot of a transverse vector field. The ribbon of tips encodes vector components.",layers)
    add("magnetic-dipole","Dipole meridian field lines","Field geometry",
        "r=L sin²θ", "Ideal point dipole. Geometry is truncated near the origin; spacing is schematic.",
        [sphere((0,0,0),.18,GOLD)]+[
            tube(lambda t,az=az:(1.65*sin(t)**3*cos(az),1.65*sin(t)**3*sin(az),1.65*sin(t)**2*cos(t)),
                 (.34,pi-.34),.03,TEAL,40) for az in [i*TAU/9 for i in range(9)]])
    add("cyclotron-helix","Helical charged-particle path","Field geometry",
        "(x,y,z)=(0.8cos t,0.8sin t,0.15t)", "Constant speed and uniform longitudinal magnetic field, neglecting losses.",
        [tube(lambda t:(.8*cos(t),.8*sin(t),.15*t),(-3*pi,3*pi),.055,CORAL,100),
         tube(lambda t:(0,0,t),(-1.6,1.6),.02,GOLD)])

    def angular_surface(f,scale=1):
        def surface(a,b):
            x,y,z=cos(a)*sin(b),sin(a)*sin(b),cos(b)
            r=scale*abs(f(x,y,z))
            return (r*x,r*y,r*z)
        return surface
    for key,title,rule,fn in [
        ("p-z","Axial p angular amplitude","cos θ",lambda x,y,z:z),
        ("d-xy","Four-lobed d xy angular amplitude","2xy",lambda x,y,z:2*x*y),
        ("d-z2","Axial d angular amplitude","(3z²−1)/2",lambda x,y,z:(3*z*z-1)/2),
        ("f-xyz","Eight-lobed f xyz angular amplitude","3√3 xyz",lambda x,y,z:3*sqrt(3)*x*y*z),
        ("f-z3","Axial f angular amplitude","(5z³−3z)/2",lambda x,y,z:(5*z**3-3*z)/2)]:
        add(key,title,"Angular amplitudes","r ∝ |"+rule+"| on the unit direction sphere.",
            "Encodes magnitude of the real angular factor only. Radial wavefunction, sign and probability density are omitted.",
            [layer(angular_surface(fn,1.5),(0,TAU),(0,pi),PURPLE,60,40)])

    add("causal-cones","Past and future light cones","Spacetime geometry",
        "ct=±√(x²+y²)", "Flat spacetime with one spatial dimension suppressed; equal coordinate units.",
        [layer(lambda a,r,sgn=sgn:(r*cos(a),r*sin(a),sgn*r),(0,TAU),(0,1.6),col,40,16)
         for sgn,col in [(1,TEAL),(-1,PURPLE)]])
    add("mass-shell","Positive energy mass shell","Relativistic geometry",
        "E=√(1+p_x²+p_y²), m=c=1", "Positive energy branch in two momentum dimensions.",
        [layer(lambda a,r:(r*cos(a),r*sin(a),sqrt(1+r*r)),(0,TAU),(0,2),BLUE,48,18),
         tube(lambda a:(cos(a),sin(a),sqrt(2)),(0,TAU),.034,GOLD)])
    add("flamms-surface","Schwarzschild spatial embedding","Spacetime geometry",
        "z=2√(r_s(r−r_s)), r_s=1", "Equatorial constant Schwarzschild-time exterior slice embedded in Euclidean 3-space.",
        [layer(lambda a,z:((1+z*z/4)*cos(a),(1+z*z/4)*sin(a),z),(0,TAU),(0,2.4),TEAL),
         tube(lambda a:(cos(a),sin(a),0),(0,TAU),.045,GOLD)])

    add("harmonic-phase","Harmonic oscillator energy surface","Phase geometry",
        "H=(q²+p²)/2", "Dimensionless Hamiltonian. Gold level set has H=1/2.",
        [layer(lambda a,r:(r*cos(a),r*sin(a),r*r/2),(0,TAU),(0,1.7),BLUE),
         tube(lambda a:(cos(a),sin(a),.5),(0,TAU),.04,GOLD)])
    add("pendulum-separatrix","Pendulum separatrix on energy surface","Phase geometry",
        "H=p²/2+1−cos q; H=2 gives p=±2cos(q/2) for |q|≤π.",
        "Dimensionless ideal pendulum, one angle period shown.",
        [layer(lambda q,p:(q,p,p*p/2+1-cos(q)),(-pi,pi),(-2.1,2.1),TEAL),
         *[tube(lambda q,s=s:(q,s*2*cos(q/2),2),(-pi,pi),.05,GOLD) for s in [-1,1]]])
    add("double-well-energy","Double-well energy landscape","Phase geometry",
        "H=p²/2+(q²−1)²", "Minima at (±1,0) and saddle at (0,0). Energy axis in model units.",
        [layer(lambda q,p:(q,p,p*p/2+(q*q-1)**2),(-1.55,1.55),(-1.3,1.3),PURPLE),
         sphere((-1,0,0),.055,GOLD),sphere((1,0,0),.055,GOLD)])
    add("bloch-precession","Bloch latitude under axial precession","State geometry",
        "n=(sin θ cos φ,sin θ sin φ,cos θ), θ=0.95",
        "Pure qubit direction. A sparse wire globe exposes the direction vector; tip radius one.",
        [tube(lambda a,z=z:(sqrt(1-z*z)*cos(a),sqrt(1-z*z)*sin(a),z),
              (0,TAU),.012,BLUE,42) for z in [-.75,0,.75]]+
        [tube(lambda a,az=az:(sin(a)*cos(az),sin(a)*sin(az),cos(a)),(0,TAU),.012,BLUE,42)
         for az in [0,pi/3,2*pi/3]]+
        [tube(lambda a:(sin(.95)*cos(a),sin(.95)*sin(a),cos(.95)),(0,TAU),.028,TEAL),
         tube(lambda s:(s*sin(.95),0,s*cos(.95)),(0,1),.025,GOLD,4),
         sphere((sin(.95),0,cos(.95)),.07,GOLD)])
    return result
