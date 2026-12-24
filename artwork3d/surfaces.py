"""Original, parameterized geometry for Via Brevis surface demonstrations.

Parameters use radians. Coordinates use a right-handed Euclidean frame.
Surface boundaries deliberately expose the selected finite domain.
"""
from math import atan, atan2, cos, cosh, exp, hypot, log, pi, sin, sinh, sqrt

TAU = 2*pi
TURN = (0, TAU)
CYAN = "#37CBCD"
BLUE = "#4987E5"
PINK = "#E868AD"
GOLD = "#F7B855"
PURPLE = "#926BE2"


def patch(fn, u, v, color=CYAN, nu=48, nv=28):
    return dict(fn=fn, u=u, v=v, color=color, nu=nu, nv=nv)


def spin(radius, height, interval, color=CYAN, angles=TURN):
    return patch(lambda t,s: (radius(s)*cos(t), radius(s)*sin(t), height(s)), angles, interval, color)


def graph(fn, urange, vrange, color):
    return patch(lambda x,y: (x,y,fn(x,y)), urange, vrange, color)


def sgnpow(x, exponent):
    return (1 if x >= 0 else -1) * abs(x)**exponent


def models():
    result = []

    def add(key, title, family, formula, note, *layers):
        result.append(dict(id=key,title=title,family=family,formula=formula,note=note,layers=list(layers)))

    add("torus-ring", "Ring torus", "Geometry of revolution",
        "((1.5+0.54 cos v) cos u, (1.5+0.54 cos v) sin u, 0.54 sin v)",
        "Revolve a radius-0.54 circle about an axis 1.5 units from its center.",
        spin(lambda s:1.5+.54*cos(s), lambda s:.54*sin(s), TURN))
    add("elliptic-hyperboloid", "One-sheet hyperboloid", "Quadrics",
        "(1.05 cosh v cos u, 0.78 cosh v sin u, 1.15 sinh v)",
        "Horizontal sections are ellipses. The depicted surface stops at v=±1.15.",
        patch(lambda u,v:(1.05*cosh(v)*cos(u),.78*cosh(v)*sin(u),1.15*sinh(v)), TURN, (-1.15,1.15), BLUE))
    add("two-sheet-hyperboloid", "Two-sheet hyperboloid", "Quadrics",
        "(sinh v cos u, 0.76 sinh v sin u, ±0.9 cosh v)",
        "Two independently selectable sheets. Their tips lie at z=±0.9.",
        *[patch(lambda u,v,s=s:(sinh(v)*cos(u),.76*sinh(v)*sin(u),s*.9*cosh(v)),TURN,(0,1.25),color)
          for s,color in [(1,PINK),(-1,BLUE)]])
    add("elliptic-paraboloid", "Elliptic paraboloid", "Quadrics",
        "(1.2v cos u, 0.8v sin u, 0.7v²)",
        "z≥0. Each positive horizontal level gives an ellipse.",
        patch(lambda u,v:(1.2*v*cos(u),.8*v*sin(u),.7*v*v),TURN,(0,1.8),GOLD))
    add("doubly-ruled-saddle", "Doubly ruled saddle", "Quadrics",
        "(u,v,0.85uv)", "Fix either parameter to obtain a straight ruling.",
        graph(lambda x,y:.85*x*y,(-1.45,1.45),(-1.45,1.45),PURPLE))
    add("triaxial-ellipsoid", "Triaxial ellipsoid", "Quadrics",
        "(1.65 cos v cos u, 1.1 cos v sin u, 0.76 sin v)",
        "The three principal semiaxes are unequal; compare orthogonal projections.",
        patch(lambda u,v:(1.65*cos(v)*cos(u),1.1*cos(v)*sin(u),.76*sin(v)),TURN,(-pi/2,pi/2),BLUE))
    add("double-elliptic-cone", "Double elliptic cone", "Quadrics",
        "(1.25v cos u, 0.82v sin u, v)", "The origin is a singular vertex. Both nappes share it.",
        patch(lambda u,v:(1.25*v*cos(u),.82*v*sin(u),v),TURN,(-1.55,1.55),GOLD))
    add("catenoid-neck", "Catenoid neck", "Minimal surfaces",
        "(a cosh(v/a) cos u, a cosh(v/a) sin u, v), a=0.68",
        "Truncated minimal surface of revolution. The smallest circle has radius a.",
        spin(lambda s:.68*cosh(s/.68),lambda s:s,(-1.12,1.12),CYAN))
    add("helicoid-sheet", "Ruled helicoid", "Minimal surfaces",
        "(v cos u, v sin u, 0.19u)",
        "Finite patch of the minimal helicoid. Each fixed u determines a straight ruling.",
        patch(lambda u,v:(v*cos(u),v*sin(u),.19*u),(-2*pi,2*pi),(-1.3,1.3),BLUE,76,24))
    angle = pi/3
    add("associate-minimal", "Catenoid–helicoid associate", "Minimal surfaces",
        "cos(a) C + sin(a) H; C=(cosh v cos u, cosh v sin u, v), H=(sinh v sin u, −sinh v cos u, u), a=π/3",
        "A local isometric associate-family patch. Its parameter cuts are free boundaries.",
        patch(lambda u,v:(cos(angle)*cosh(v)*cos(u)+sin(angle)*sinh(v)*sin(u),
                          cos(angle)*cosh(v)*sin(u)-sin(angle)*sinh(v)*cos(u),
                          cos(angle)*v+sin(angle)*u),(-pi,pi),(-1.15,1.15),PINK))
    add("enneper-patch", "Enneper minimal patch", "Minimal surfaces",
        "(u−u³/3+uv², v−v³/3+vu², u²−v²)",
        "An immersed minimal surface. Extending this local patch can introduce self-intersections.",
        patch(lambda u,v:(u-u**3/3+u*v*v,v-v**3/3+v*u*u,u*u-v*v),(-1.15,1.15),(-1.15,1.15),GOLD))
    add("scherk-graph", "Scherk minimal graph", "Minimal surfaces",
        "z=log(cos y / cos x)", "Interior patch strictly inside |x|,|y|<π/2; the vertical asymptotes are excluded.",
        graph(lambda x,y:log(cos(y)/cos(x)),(-1.35,1.35),(-1.35,1.35),PURPLE))
    add("mobius-band", "Möbius band", "Topology",
        "((1.5+v cos(u/2)) cos u, (1.5+v cos(u/2)) sin u, v sin(u/2))",
        "The two parameter ends match after v changes sign. The band has one boundary component.",
        patch(lambda u,v:((1.5+v*cos(u/2))*cos(u),(1.5+v*cos(u/2))*sin(u),v*sin(u/2)),TURN,(-.57,.57),CYAN))
    add("figure-eight-klein", "Figure-eight Klein immersion", "Topology",
        "s=2.4+cos(u/2)sin v−sin(u/2)sin(2v); (s cos u,s sin u,sin(u/2)sin v+cos(u/2)sin(2v))",
        "Immersion in three-space. Visibly crossing sheets correspond to distinct parameters.",
        patch(lambda u,v:((2.4+cos(u/2)*sin(v)-sin(u/2)*sin(2*v))*cos(u),
                          (2.4+cos(u/2)*sin(v)-sin(u/2)*sin(2*v))*sin(u),
                          sin(u/2)*sin(v)+cos(u/2)*sin(2*v)),TURN,TURN,PURPLE,72,48))
    add("whitney-umbrella", "Whitney umbrella", "Singular surfaces",
        "(uv,u,v²)", "A double curve for v and −v at u=0 meets the pinch point at the origin.",
        patch(lambda u,v:(u*v,u,v*v),(-1.25,1.25),(-1.5,1.5),PINK))
    add("cross-cap-veronese", "Roman surface", "Singular surfaces",
        "(bc,ca,ab), (a,b,c)=(cos v cos u,cos v sin u,sin v)",
        "Antipodal points map together. The hemisphere parameter domain avoids a second full covering; singular curves remain.",
        patch(lambda u,v:(cos(v)*sin(u)*sin(v),sin(v)*cos(v)*cos(u),
                          cos(v)**2*sin(u)*cos(u)),TURN,(0,pi/2),GOLD,64,36))
    add("helical-developable", "Helix tangent developable", "Ruled surfaces",
        "c(u)+v c′(u); c=(cos u,sin u,0.3u)",
        "The edge v=0 is singular. Only the positive-v side is included.",
        patch(lambda u,v:(cos(u)-v*sin(u),sin(u)+v*cos(u),.3*(u+v)),(-1.5*pi,1.5*pi),(0,1.6),BLUE))
    add("conoid-ruling", "Plücker conoid", "Ruled surfaces",
        "(v cos u,v sin u,sin(2u))", "Fixed-u rulings are horizontal. Multiple parameter points meet on the central axis.",
        patch(lambda u,v:(v*cos(u),v*sin(u),sin(2*u)),(0,pi),(-1.7,1.7),CYAN))
    add("twisted-cubic-developable", "Twisted cubic tangent surface", "Ruled surfaces",
        "(u,u²,u³)+v(1,2u,3u²)",
        "Straight tangent generators form the surface. The curve v=0 is its edge of regression.",
        patch(lambda u,v:(u+v,u*u+2*u*v,u**3+3*u*u*v),(-1,1),(-.8,.8),GOLD))
    add("oblique-cone", "Oblique cone", "Ruled surfaces",
        "((1−v)cos u+0.82v,(1−v)sin u,1.9v)",
        "Generators join a circular base rim to an off-axis apex. The base is open.",
        patch(lambda u,v:((1-v)*cos(u)+.82*v,(1-v)*sin(u),1.9*v),TURN,(0,1),PINK))
    add("spherical-wedge", "Spherical volume wedge", "Coordinate geometry",
        "r≤1.6, −0.35≤φ≤1.9, 0.45≤θ≤2.5; coordinates=(r sin θ cos φ,r sin θ sin φ,r cos θ)",
        "All five outer faces are separate patches. Use to explain the r² sin θ volume factor.",
        patch(lambda u,v:(1.6*sin(v)*cos(u),1.6*sin(v)*sin(u),1.6*cos(v)),(-.35,1.9),(.45,2.5),CYAN),
        *[patch(lambda r,v,p=p:(r*sin(v)*cos(p),r*sin(v)*sin(p),r*cos(v)),(0,1.6),(.45,2.5),BLUE) for p in [-.35,1.9]],
        *[patch(lambda r,u,t=t:(r*sin(t)*cos(u),r*sin(t)*sin(u),r*cos(t)),(0,1.6),(-.35,1.9),GOLD) for t in [.45,2.5]])
    add("logarithm-helicoid", "Complex logarithm sheets", "Complex analysis",
        "(r cos θ,r sin θ,θ/π), 0.2≤r≤1.5",
        "Height shows the unwrapped argument divided by π. The real logarithmic magnitude is absent; the origin is excluded.",
        patch(lambda t,r:(r*cos(t),r*sin(t),t/pi),(-2*pi,2*pi),(.2,1.5),PINK,72,24))
    add("square-root-sheet", "Square root real-part sheets", "Complex analysis",
        "(r cos θ,r sin θ,√r cos(θ/2)), 0≤θ≤4π",
        "Height represents Re sqrt(z) on both branches. Coincident projected heights need not denote identical complex values.",
        patch(lambda t,r:(r*cos(t),r*sin(t),sqrt(r)*cos(t/2)),(0,4*pi),(0,1.7),BLUE,96,24))
    add("cube-root-sheet", "Cube root imaginary-part sheets", "Complex analysis",
        "(r cos θ,r sin θ,r^(1/3) sin(θ/3)), 0≤θ≤6π",
        "Three branches shown by one continuous parameter. Only the imaginary part is encoded in height.",
        patch(lambda t,r:(r*cos(t),r*sin(t),r**(1/3)*sin(t/3)),(0,6*pi),(0,1.5),GOLD,144,24))
    add("reciprocal-real", "Reciprocal real-part surface", "Complex analysis",
        "(r cos θ,r sin θ,cos θ/r), 0.35≤r≤2",
        "Height is Re(1/z). A central hole removes the pole and its unbounded neighborhood.",
        patch(lambda t,r:(r*cos(t),r*sin(t),cos(t)/r),TURN,(.35,2),PURPLE))
    add("complex-sine-real", "Real part of complex sine", "Complex analysis",
        "z=sin x cosh y", "Only the real component of sin(x+iy) appears as vertical displacement.",
        graph(lambda x,y:sin(x)*cosh(y),(-pi,pi),(-1.25,1.25),CYAN))
    add("complex-square-magnitude", "Modulus of a factored polynomial", "Complex analysis",
        "z=|(x+iy)²−1|=√((x−1)²+y²)√((x+1)²+y²)",
        "The two zero-height points at x=±1 indicate distinct roots. Magnitude alone discards phase.",
        graph(lambda x,y:hypot(x-1,y)*hypot(x+1,y),(-1.7,1.7),(-1.2,1.2),PINK))
    add("monkey-saddle", "Monkey saddle", "Critical points",
        "z=x³−3xy²", "Three descending valleys meet at a degenerate critical point at the origin.",
        graph(lambda x,y:x**3-3*x*y*y,(-1,1),(-1,1),BLUE))
    add("sombrero-potential", "Ring of potential minima", "Potential landscapes",
        "V(r)=(r²−1)²", "Height represents potential in dimensionless units; the minimum set is r=1.",
        spin(lambda r:r,lambda r:(r*r-1)**2,(0,1.55),GOLD))
    add("tilted-double-well", "Asymmetric double well", "Potential landscapes",
        "V(x,y)=(x²−1)²+0.65y²+0.23x",
        "A dimensionless toy potential. The linear tilt breaks the symmetry of the two wells.",
        graph(lambda x,y:(x*x-1)**2+.65*y*y+.23*x,(-1.5,1.5),(-1.3,1.3),PURPLE))
    add("gaussian-mixture", "Two Gaussian peaks", "Scalar fields",
        "z=e^[−3((x+0.8)²+y²)]+0.78e^[−4((x−0.65)²+(y−0.35)²)]",
        "A scalar mixture with unequal amplitudes. This profile is unnormalized.",
        graph(lambda x,y:exp(-3*((x+.8)**2+y*y))+.78*exp(-4*((x-.65)**2+(y-.35)**2)),(-1.9,1.8),(-1.4,1.7),CYAN))
    add("gaussian-derivative", "Gaussian derivative lobes", "Scalar fields",
        "z=−2x exp(−x²−y²)", "The x derivative of a Gaussian changes sign on x=0.",
        graph(lambda x,y:-2*x*exp(-x*x-y*y),(-2,2),(-1.65,1.65),PINK))
    add("laplacian-gaussian", "Laplacian of a Gaussian", "Scalar fields",
        "z=4(r²−1)e^(−r²)", "This is the two-dimensional Laplacian of exp(−r²); sign changes at r=1.",
        spin(lambda r:r,lambda r:4*(r*r-1)*exp(-r*r),(0,2.4),BLUE))
    add("airy-like-sinc", "Radial sinc surface", "Scalar fields",
        "z=sin(5r)/(5r), z(0)=1", "Radial sinc amplitude. An Airy diffraction pattern uses a different radial function.",
        spin(lambda r:r,lambda r:sin(5*r)/(5*r) if r else 1,(0,2.5),GOLD))
    add("standing-membrane", "Square membrane mode (2,3)", "Wave geometry",
        "z=sin(2πx)sin(3πy), 0≤x,y≤1",
        "Dimensionless displacement snapshot of a fixed-edge square membrane mode; every edge is nodal.",
        graph(lambda x,y:sin(TAU*x)*sin(3*pi*y),(0,1),(0,1),PURPLE))
    add("azimuthal-wave", "Annular angular standing pattern", "Wave geometry",
        "(r cos θ,r sin θ,0.45 sin(4θ)sin(π(r−0.6)/1.1))",
        "Illustrative separable field, zero on both annular boundaries; no eigenfrequency is asserted.",
        patch(lambda t,r:(r*cos(t),r*sin(t),.45*sin(4*t)*sin(pi*(r-.6)/1.1)),TURN,(.6,1.7),CYAN))
    add("superellipsoid", "Rounded superellipsoid", "Shape families",
        "(1.4 C(v)C(u),1.05 C(v)S(u),0.95 S(v)), C(t)=sgn(cos t)|cos t|^0.45, S analogous",
        "Coordinate sections are superellipses. The exponent controls the transition toward a box.",
        patch(lambda u,v:(1.4*sgnpow(cos(v),.45)*sgnpow(cos(u),.45),
                          1.05*sgnpow(cos(v),.45)*sgnpow(sin(u),.45),.95*sgnpow(sin(v),.45)),
              TURN,(-pi/2,pi/2),BLUE))
    add("dini-patch", "Dini pseudospherical patch", "Differential geometry",
        "(cos u sin v, sin u sin v, cos v+log(tan(v/2))+0.16u)",
        "A finite constant-negative-curvature patch. The singular end at v=0 is excluded.",
        patch(lambda u,v:(cos(u)*sin(v),sin(u)*sin(v),cos(v)+log(sin(v/2)/cos(v/2))+.16*u),
              (-2*pi,2*pi),(.17,1.4),GOLD,80,32))
    add("pseudosphere", "Tractricoid", "Differential geometry",
        "(sech v cos u,sech v sin u,v−tanh v)",
        "Revolution of a tractrix branch. The rim and finite terminal cut bound this displayed patch.",
        spin(lambda v:1/cosh(v),lambda v:v-sinh(v)/cosh(v),(.04,2.25),PINK))
    add("spiral-shell", "Self-similar spiral shell", "Shape families",
        "(e^(0.14u)(1+0.34cos v)cos u,e^(0.14u)(1+0.34cos v)sin u,e^(0.14u)(0.75+0.34sin v))",
        "A swept circle grows exponentially with azimuth. A geometric construction in arbitrary units.",
        patch(lambda u,v:(exp(.14*u)*(1+.34*cos(v))*cos(u),exp(.14*u)*(1+.34*cos(v))*sin(u),
                          exp(.14*u)*(.75+.34*sin(v))),(-3*pi,pi),TURN,PURPLE,96,32))
    return result
