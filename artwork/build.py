"""Build the original Via Brevis diagram library using Python's standard library."""
import json
from math import (asinh, atan, atan2, ceil, cos, cosh, erf, exp, floor, hypot,
                  log, pi, sin, sinh, sqrt, tanh)
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
CYAN, GOLD, PINK, GRID = "#51DBE7", "#FFCE76", "#EE8EC2", "#66839C"
items = []
sheets = {}


def path(points, color=CYAN, width=2.2):
    coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f'<path d="M {coords}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def samples(lo, hi, n):
    return [lo + (hi-lo)*i/n for i in range(n+1)]


def save(group, name, formula, body):
    key = name.lower().replace(" ", "-")
    folder = ROOT/group
    folder.mkdir(exist_ok=True)
    (folder/f"{key}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 180" width="240" height="180"><title>{escape(name)}</title>{body}</svg>\n')
    items.append(dict(id=key, title=name, family=group, model=formula, file=f"{group}/{key}.svg"))
    sheets.setdefault(group, []).append((name, body))


def planar(points, axes=False):
    xs, ys = zip(*points)
    xmin,xmax,ymin,ymax = min(xs),max(xs),min(ys),max(ys)
    scale = min(208/max(xmax-xmin,.01),148/max(ymax-ymin,.01))
    def project(x,y):
        return (120+(x-(xmin+xmax)/2)*scale,90-(y-(ymin+ymax)/2)*scale)
    body = ""
    if axes:
        if ymin<=0<=ymax:
            body += path([project(xmin,0),project(xmax,0)], GRID,1)
        if xmin<=0<=xmax:
            body += path([project(0,ymin),project(0,ymax)], GRID,1)
    return body+path([project(x,y) for x,y in points])


def graphs():
    cases = [
        ("Parabola","x²",lambda x:x*x),("Cubic","x³",lambda x:x**3),
        ("Quartic wells","(x²−1)²",lambda x:(x*x-1)**2),
        ("Absolute value","|x|",abs),("Cube root","real cube root of x",lambda x:abs(x)**(1/3)*(1 if x>=0 else -1)),
        ("Sine","sin(πx)",lambda x:sin(pi*x)),("Cosine","cos(πx)",lambda x:cos(pi*x)),
        ("Gaussian","exp(−x²)",lambda x:exp(-x*x)),("Lorentzian","1/(1+x²)",lambda x:1/(1+x*x)),
        ("Logistic","1/(1+exp(−3x))",lambda x:1/(1+exp(-3*x))),
        ("Hyperbolic tangent","tanh(2x)",lambda x:tanh(2*x)),("Catenary","cosh(x)",cosh),
        ("Arctangent","atan(x)",atan),("Inverse hyperbolic sine","asinh(x)",asinh),
        ("Sinc","sin(πx)/(πx), continuous extension at zero",lambda x:sin(pi*x)/(pi*x) if x else 1),
        ("Error function","erf(x)",erf),("Exponential decay","exp(−x)",lambda x:exp(-x)),
        ("Damped oscillation","exp(−0.65(x+2)) cos(6x)",lambda x:exp(-.65*(x+2))*cos(6*x)),
        ("Tent pulse","max(0,1−|x|)",lambda x:max(0,1-abs(x))),
        ("Chirp waveform","sin(2(x+2)²)",lambda x:sin(2*(x+2)**2))]
    for name, rule, f in cases:
        save("graphs",name,"y = "+rule+", −2 ≤ x ≤ 2",planar([(x,f(x)) for x in samples(-2,2,220)], True))


def curves():
    cases = [
        ("Ellipse","(2cos t,sin t)",lambda t:(2*cos(t),sin(t)),2*pi),
        ("Astroid","(cos³t,sin³t)",lambda t:(cos(t)**3,sin(t)**3),2*pi),
        ("Deltoid","(2cos t+cos 2t,2sin t−sin 2t)",lambda t:(2*cos(t)+cos(2*t),2*sin(t)-sin(2*t)),2*pi),
        ("Nephroid","(3cos t−cos 3t,3sin t−sin 3t)",lambda t:(3*cos(t)-cos(3*t),3*sin(t)-sin(3*t)),2*pi),
        ("Cycloid","(t−sin t,1−cos t)",lambda t:(t-sin(t),1-cos(t)),4*pi),
        ("Curtate cycloid","(t−0.6sin t,1−0.6cos t)",lambda t:(t-.6*sin(t),1-.6*cos(t)),4*pi),
        ("Prolate cycloid","(t−1.6sin t,1−1.6cos t)",lambda t:(t-1.6*sin(t),1-1.6*cos(t)),4*pi),
        ("Circle involute","(cos t+t sin t,sin t−t cos t)",lambda t:(cos(t)+t*sin(t),sin(t)-t*cos(t)),3*pi),
        ("Gerono lemniscate","(sin t,sin t cos t)",lambda t:(sin(t),sin(t)*cos(t)),2*pi),
        ("Trigonometric knot projection","(sin t+2sin 2t,cos t−2cos 2t)",lambda t:(sin(t)+2*sin(2*t),cos(t)-2*cos(2*t)),2*pi)]
    for a,b in [(1,2),(2,3),(3,4),(3,5),(4,5),(2,5),(4,7),(5,6),(5,7),(3,8)]:
        cases.append((f"Lissajous {a} by {b}",f"(sin({a}t+π/4),sin({b}t))",lambda t,a=a,b=b:(sin(a*t+pi/4),sin(b*t)),2*pi))
    for name,rule,f,end in cases:
        save("curves",name,rule+f", 0 ≤ t ≤ {end/pi:g}π",planar([f(t) for t in samples(0,end,360)]))


def polar():
    cases=[("Cardioid","1−cos θ",lambda t:1-cos(t),2*pi),
           ("Inner loop limacon","0.5+cos θ",lambda t:.5+cos(t),2*pi),
           ("Dimpled limacon","1.2+cos θ",lambda t:1.2+cos(t),2*pi),
           ("Archimedean spiral","θ",lambda t:t,5*pi),
           ("Fermat spiral","√θ",sqrt,5*pi),
           ("Logarithmic spiral","exp(0.18θ)",lambda t:exp(.18*t),5*pi),
           ("Hyperbolic spiral","1/(1+θ)",lambda t:1/(1+t),5*pi),
           ("Lituus segment","1/√(1+θ)",lambda t:1/sqrt(1+t),5*pi),
           ("Polar ellipse","1/(1+0.65cos θ)",lambda t:1/(1+.65*cos(t)),2*pi),
           ("Butterfly curve","exp(sin θ)−2cos 4θ+sin⁵((2θ−π)/24)",lambda t:exp(sin(t))-2*cos(4*t)+sin((2*t-pi)/24)**5,24*pi)]
    for k in range(2,8):
        cases.append((f"Rose harmonic {k}",f"cos({k}θ)",lambda t,k=k:cos(k*t),pi if k%2 else 2*pi))
    for k in (3,4,5,6):
        cases.append((f"Ripple ring {k}",f"1+0.2cos({k}θ)",lambda t,k=k:1+.2*cos(k*t),2*pi))
    for name,rule,f,end in cases:
        save("polar",name,"r = "+rule+f", 0 ≤ θ ≤ {end/pi:g}π",planar([(f(t)*cos(t),f(t)*sin(t)) for t in samples(0,end,ceil(65*end/pi))]))


def fields():
    cases=[
        ("Source","(x,y)",lambda x,y:(x,y)),("Sink","(−x,−y)",lambda x,y:(-x,-y)),
        ("Positive rotation","(−y,x)",lambda x,y:(-y,x)),("Negative rotation","(y,−x)",lambda x,y:(y,-x)),
        ("Saddle field","(x,−y)",lambda x,y:(x,-y)),("Diagonal saddle","(y,x)",lambda x,y:(y,x)),
        ("Spiral sink","(−x−2y,2x−y)",lambda x,y:(-x-2*y,2*x-y)),
        ("Spiral source","(x−2y,2x+y)",lambda x,y:(x-2*y,2*x+y)),
        ("Horizontal shear","(y,0)",lambda x,y:(y,0)),("Vertical shear","(0,x)",lambda x,y:(0,x)),
        ("Uniform flow","(1,0)",lambda x,y:(1,0)),("Parabolic channel","(1−y²,0)",lambda x,y:(1-y*y,0)),
        ("Cellular flow","(sin πx cos πy,−cos πx sin πy)",lambda x,y:(sin(pi*x)*cos(pi*y),-cos(pi*x)*sin(pi*y))),
        ("Potential bowl","(2x,4y)",lambda x,y:(2*x,4*y)),("Complex square field","(x²−y²,2xy)",lambda x,y:(x*x-y*y,2*x*y)),
        ("Pendulum phase field","(y,−sin x)",lambda x,y:(y,-sin(x))),
        ("Double well phase field","(y,x−x³)",lambda x,y:(y,x-x**3)),
        ("Damped oscillator","(y,−x−0.7y)",lambda x,y:(y,-x-.7*y)),
        ("Tilted transport","(1,x)",lambda x,y:(1,x)),("Sinusoidal transport","(1,cos πx)",lambda x,y:(1,cos(pi*x)))]
    for name,rule,f in cases:
        body=""
        for j in range(-3,4):
            for i in range(-4,5):
                u,v=f(i/3,j/3)
                length=hypot(u,v)
                if length<1e-8: continue
                dx,dy=u/length,-v/length
                x,y=120+i*24,90-j*24
                tx,ty=x+8*dx,y+8*dy
                body+=path([(x-8*dx,y-8*dy),(tx,ty)],CYAN,1.6)
                body+=path([(tx-5*dx+3*dy,ty-5*dy-3*dx),(tx,ty),(tx-5*dx-3*dy,ty-5*dy+3*dx)],GOLD,1.6)
        save("fields",name,rule+"; normalized direction arrows, zeros omitted; x=i/3, y=j/3.",body)


def surfaces():
    cases=[("Elliptic bowl","x²+y²",lambda x,y:x*x+y*y),("Hyperbolic paraboloid","x²−y²",lambda x,y:x*x-y*y),
           ("Cone","√(x²+y²)",hypot),("Gaussian hill","exp(−2r²)",lambda x,y:exp(-2*(x*x+y*y))),
           ("Radial wave","cos(5r)",lambda x,y:cos(5*hypot(x,y))),
           ("Radial sinc","sin(6r)/(6r)",lambda x,y:sin(6*hypot(x,y))/(6*hypot(x,y)) if hypot(x,y) else 1),
           ("Corrugated sheet","sin(4x)",lambda x,y:sin(4*x)),("Interference sheet","sin(4x)+sin(4y)",lambda x,y:sin(4*x)+sin(4*y)),
           ("Standing mode","cos(πx)cos(πy)",lambda x,y:cos(pi*x)*cos(pi*y)),
           ("Monkey saddle","x³−3xy²",lambda x,y:x**3-3*x*y*y),
           ("Saddle product","xy",lambda x,y:x*y),("Folded sheet","|x|",lambda x,y:abs(x)),
           ("Pyramid","max(|x|,|y|)",lambda x,y:max(abs(x),abs(y))),
           ("Double trough","(x²−0.5)²+0.2y²",lambda x,y:(x*x-.5)**2+.2*y*y),
           ("Ring trough","(r²−0.6)²",lambda x,y:(x*x+y*y-.6)**2),
           ("Tilted plane","x+0.4y",lambda x,y:x+.4*y),
           ("Parabolic cylinder","x²",lambda x,y:x*x),("Cubic ridge","x³",lambda x,y:x**3),
           ("Twisted ripple","sin(5xy)",lambda x,y:sin(5*x*y)),("Smooth step","tanh(4x+y)",lambda x,y:tanh(4*x+y))]
    for name,rule,f in cases:
        grid=samples(-1,1,12)
        values=[f(x,y) for x in grid for y in grid]
        low,high=min(values),max(values)
        def proj(x,y):
            z=(f(x,y)-low)/(high-low)-.5
            return (120+62*x+42*y,90+21*x-32*y-66*z)
        body=""
        for t in grid:
            body+=path([proj(t,s) for s in samples(-1,1,32)],CYAN,1.3)
            body+=path([proj(s,t) for s in samples(-1,1,32)],PINK,1.1)
        save("surfaces",name,"z = "+rule+" on [−1,1]²; r = hypot(x,y); oblique wireframe, height scaled per plate.",body)


def build():
    graphs()
    curves()
    polar()
    fields()
    surfaces()
    (ROOT/"catalog.json").write_text(json.dumps(items,ensure_ascii=False,indent=2)+"\n")
    for group,plates in sheets.items():
        rows = [f"# {group.title()}", "", "| Diagram | Diagram |", "|---|---|"]
        cells = [f"![{name}]({group}/{name.lower().replace(' ', '-')}.svg)<br>{name}" for name, _ in plates]
        rows.extend(f"| {cells[i]} | {cells[i+1]} |" for i in range(0,len(cells),2))
        (ROOT/f"{group}-index.md").write_text("\n".join(rows)+"\n")


if __name__=="__main__":
    build()
