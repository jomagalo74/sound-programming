"""Deterministic offline granular synthesis."""
import numpy as np

def render(source, sample_rate, duration, grain_ms=80, density=30,
           semitones=0, position=.5, jitter=.1, spread=1, seed=0):
    x = np.asarray(source, dtype=float)
    params = [sample_rate,duration,grain_ms,density,semitones,position,jitter,spread]
    if x.ndim != 1 or len(x)<2 or not np.isfinite(x).all() or not np.isfinite(params).all():
        raise ValueError("Expected finite mono source and parameters")
    if not (8000<=sample_rate<=192000 and 0<duration<=120 and 1<=grain_ms<=2000
            and 0<density<=1000 and -48<=semitones<=48
            and 0<=position<=1 and 0<=jitter<=1 and 0<=spread<=1):
        raise ValueError("Parameter outside supported range")
    n = round(duration*sample_rate)
    g = max(3,round(grain_ms*sample_rate/1000))
    hop = sample_rate/density
    rng = np.random.default_rng(seed)
    out = np.zeros((n,2)); weight = np.zeros(n)
    window = np.hanning(g)
    offsets = np.arange(g)*2**(semitones/12)
    truncated = False
    for k in range(int(np.ceil(n/hop))):
        start = round(k*hop)
        length = min(g,n-start)
        if length<=0: continue
        truncated |= length<g
        pos = ((position+rng.uniform(-jitter,jitter))*len(x)+offsets[:length])%len(x)
        i = np.floor(pos).astype(int); frac = pos-i
        grain = (x[i]*(1-frac)+x[(i+1)%len(x)]*frac)*window[:length]
        angle = (1+rng.uniform(-spread,spread))*np.pi/4
        out[start:start+length] += grain[:,None]*[np.cos(angle),np.sin(angle)]
        weight[start:start+length] += window[:length]
    out /= np.maximum(weight,1)[:,None]
    if truncated:
        # A grain cut by the end of the buffer stops mid-window, which clicks.
        # Fade after normalization, so dense textures cannot undo the ramp.
        fade = min(n,g//2,round(.01*sample_rate))
        out[n-fade:] *= np.cos(np.pi/2*np.arange(1,fade+1)/fade)[:,None]**2
    return out
