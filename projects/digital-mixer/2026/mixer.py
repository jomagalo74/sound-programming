"""Offline reference mixer inspired by the 2011 Pure Data coursework."""
from dataclasses import dataclass
import numpy as np
from scipy.signal import butter, sosfilt

@dataclass(frozen=True)
class Channel:
    gain_db: float = 0
    pan: float = 0
    mute: bool = False
    solo: bool = False
    eq_db: tuple = (0, 0, 0)
    aux: tuple = (0, 0)

def mix(signals, channels, sample_rate, master_db=-6, returns=(0, 0)):
    """Equal-length mono arrays; pre-fader aux sends follow mute/solo.
    Returns unclipped stereo, two mono aux buses and peak/RMS diagnostics.
    """
    if not np.isfinite(sample_rate) or sample_rate < 32000:
        raise ValueError('sample rate must be at least 32000 Hz')
    x = np.asarray(signals, dtype=float)
    if x.ndim != 2 or not x.shape[0] or not x.shape[1] or len(channels) != len(x) or not np.isfinite(x).all():
        raise ValueError('expected finite equal-length mono signals and matching channels')
    if len(returns)!=2 or not np.isfinite([master_db,*returns]).all():
        raise ValueError('invalid master controls')
    stereo = np.zeros((x.shape[1], 2)); aux = np.zeros((2,x.shape[1]))
    solo = any(c.solo for c in channels)
    for signal,c in zip(x,channels):
        if len(c.eq_db)!=3 or len(c.aux)!=2 or not np.isfinite([c.gain_db,c.pan,*c.eq_db,*c.aux]).all() or not -1<=c.pan<=1 or any(not 0<=a<=1 for a in c.aux):
            raise ValueError('invalid channel controls')
        if c.mute or (solo and not c.solo): continue
        y=signal.copy()
        for db, cutoff, kind in zip(c.eq_db,[100,(1000,2000),12000],['lowpass','bandpass','highpass']):
            if db:
                y += (10**(db/20)-1)*sosfilt(butter(2,cutoff,btype=kind,fs=sample_rate,output='sos'),y)
        aux += np.asarray(c.aux)[:,None]*y
        angle=(c.pan+1)*np.pi/4
        stereo += y[:,None]*10**(c.gain_db/20)*np.array([np.cos(angle),np.sin(angle)])
    stereo += (np.asarray(returns)@aux)[:,None]/np.sqrt(2)
    stereo *= 10**(master_db/20)
    return stereo,aux,{'peak':np.max(np.abs(stereo),axis=0),'rms':np.sqrt(np.mean(stereo**2,axis=0)),'overload_samples':np.count_nonzero(np.abs(stereo)>1,axis=0)}
