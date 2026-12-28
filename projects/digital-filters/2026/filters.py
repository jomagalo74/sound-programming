"""Digital filter design and analysis in second-order sections."""
import numpy as np
from scipy.signal import butter, sosfilt, sosfreqz

def design(kind, cutoff, sample_rate, order=4):
    if kind not in ("lowpass","highpass","bandpass","bandstop"):
        raise ValueError("Unknown filter type")
    c=np.asarray(cutoff,dtype=float)
    count=2 if kind.startswith("band") else 1
    if not np.isfinite(sample_rate) or sample_rate<=0 or c.ndim>1 or c.size!=count or not np.isfinite(c).all() or np.any(c<=0) or np.any(c>=sample_rate/2):
        raise ValueError("Invalid cutoff or sample rate")
    c=c.reshape(-1)
    if count==2 and c[0]>=c[1]:
        raise ValueError("Cutoffs must increase")
    if not isinstance(order,int) or not 1<=order<=12:
        raise ValueError("Order must be 1–12")
    return butter(order,c[0] if count==1 else c,btype=kind,fs=sample_rate,output="sos")

def peaking(frequency,gain_db,q,sample_rate):
    if not np.isfinite([frequency,gain_db,q,sample_rate]).all() or not 0<frequency<sample_rate/2 or not .1<=q<=30 or not -24<=gain_db<=24:
        raise ValueError("Invalid EQ parameters")
    a=10**(gain_db/40)
    w=2*np.pi*frequency/sample_rate
    alpha=np.sin(w)/(2*q)
    b=np.array([1+alpha*a,-2*np.cos(w),1-alpha*a])
    den=np.array([1+alpha/a,-2*np.cos(w),1-alpha/a])
    return np.concatenate((b,den))[None,:]/den[0]

def apply(signal,sos):
    x=np.asarray(signal,dtype=float)
    if x.ndim!=1 or not x.size or not np.isfinite(x).all():
        raise ValueError("Expected finite nonempty mono signal")
    return sosfilt(sos,x)

def response(sos,sample_rate,points=4096):
    return sosfreqz(sos,worN=points,fs=sample_rate)
