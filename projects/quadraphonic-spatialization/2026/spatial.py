"""Four-channel circular constant-power amplitude panning."""
import numpy as np

def gains(azimuth):
    a = np.asarray(azimuth, dtype=float)
    if not np.isfinite(a).all():
        raise ValueError("Angles must be finite")
    sector = ((a + 45) % 360) / 90
    left = np.floor(sector).astype(int)
    phase = (sector-left)*np.pi/2
    eye = np.eye(4)
    return eye[left]*np.cos(phase)[...,None] + eye[(left+1)%4]*np.sin(phase)[...,None]

def spatialize(signal, azimuth):
    x = np.asarray(signal, dtype=float)
    a = np.asarray(azimuth, dtype=float)
    if x.ndim != 1 or not x.size or not np.isfinite(x).all():
        raise ValueError("Expected nonempty finite mono signal")
    if a.ndim != 0 and a.shape != x.shape:
        raise ValueError("Provide scalar angle or one angle per sample")
    return x[:,None]*gains(a)
