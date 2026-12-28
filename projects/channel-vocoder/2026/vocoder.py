"""Offline channel vocoder using a logarithmic analysis/synthesis filter bank."""
import numpy as np
from scipy.signal import butter, sosfilt

def vocode(modulator, carrier, sample_rate, bands=16, low=100, high=6000, envelope_hz=30):
    m=np.asarray(modulator,dtype=float)
    c=np.asarray(carrier,dtype=float)
    if m.ndim!=1 or not m.size or m.shape!=c.shape or not np.isfinite(m).all() or not np.isfinite(c).all():
        raise ValueError("Expected equal-length finite mono signals")
    if not np.isfinite([sample_rate,low,high,envelope_hz]).all() or not isinstance(bands,(int,np.integer)) or not 2<=bands<=64 or not 0<low<high<sample_rate/2 or not 0<envelope_hz<sample_rate/2:
        raise ValueError("Invalid filter bank parameters")
    edges=np.geomspace(low,high,bands+1)
    smooth=butter(2,envelope_hz,fs=sample_rate,output="sos")
    out=np.zeros_like(m)
    for lo,hi in zip(edges[:-1],edges[1:]):
        filt=butter(2,[lo,hi],btype="bandpass",fs=sample_rate,output="sos")
        envelope=np.maximum(0,sosfilt(smooth,np.abs(sosfilt(filt,m))))
        out+=envelope*sosfilt(filt,c)
    return out
