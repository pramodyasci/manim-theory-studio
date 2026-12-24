"""Pure mathematical models: no dependency on the rendering engine."""
import math

def parabola(x: float) -> float:
    return x*x/2

def secant_slope(x: float, h: float) -> float:
    if h == 0:
        raise ValueError("secant requires nonzero h")
    # Algebraically identical to (f(x+h)-f(x))/h without cancellation.
    return x + h/2

def square_wave_partial(x: float, terms: int) -> float:
    """Square wave: sign(sin x), represented by odd sine harmonics."""
    if terms < 1:
        raise ValueError("terms must be positive")
    return (4/math.pi)*sum(math.sin((2*k+1)*x)/(2*k+1) for k in range(terms))

def shear(x: float, y: float, factor: float) -> tuple[float, float]:
    return x+factor*y, y

def right_wave(x: float, t: float, k: float=1, omega: float=1) -> float:
    return math.sin(k*x-omega*t)

def left_wave(x: float, t: float, k: float=1, omega: float=1) -> float:
    return math.sin(k*x+omega*t)

def standing_wave(x: float, t: float, k: float=1, omega: float=1) -> float:
    return 2*math.sin(k*x)*math.cos(omega*t)

def lorentz_boost(x: float, ct: float, beta: float) -> tuple[float, float]:
    """Standard 1+1D boost (c=1): return x', ct'."""
    if abs(beta) >= 1:
        raise ValueError("abs(beta) must be less than 1")
    gamma = 1/math.sqrt(1-beta*beta)
    return gamma*(x-beta*ct), gamma*(ct-beta*x)

def interval_squared(x: float, ct: float) -> float:
    return ct*ct-x*x

def well_probability(x: float, n: int, length: float=1) -> float:
    """Normalized probability density of eigenstate n in an infinite square well."""
    if n < 1 or length <= 0:
        raise ValueError("n >= 1 and length > 0 are required")
    if not 0 <= x <= length:
        return 0.0
    return (2/length)*math.sin(n*math.pi*x/length)**2
