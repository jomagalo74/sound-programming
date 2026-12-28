"""Offline granular and spectral sound freeze."""
import numpy as np

def freeze(signal, sample_rate, position, duration, mode="spectral", n_fft=2048):
    x=np.asarray(signal,dtype=float)
    if x.ndim!=1 or not x.size or not np.isfinite(x).all():
        raise ValueError("Expected finite nonempty mono audio")
    if not np.isfinite([sample_rate,position,duration]).all() or not 8000<=sample_rate<=192000 or not 0<=position<len(x)/sample_rate or not 0<duration<=60:
        raise ValueError("Invalid time or sample rate")
    if mode not in ("spectral","granular") or not isinstance(n_fft,int) or not 32<=n_fft<=16384 or n_fft%4:
        raise ValueError("Invalid mode or FFT size")
    hop=n_fft//4
    n=max(1,round(duration*sample_rate))
    center=min(len(x)-1,round(position*sample_rate))
    padded=np.pad(x,(n_fft,n_fft))
    start=center+n_fft//2
    frame=padded[start:start+n_fft]
    previous=padded[start-hop:start-hop+n_fft]
    w=np.hanning(n_fft)
    z=np.fft.rfft(frame*w)
    phase=np.angle(z)
    expected=2*np.pi*hop*np.arange(len(z))/n_fft
    delta=phase-np.angle(np.fft.rfft(previous*w))-expected
    advance=expected+(delta+np.pi)%(2*np.pi)-np.pi
    out=np.zeros(n+n_fft); weight=np.zeros_like(out)
    for k,s in enumerate(range(0,n+n_fft//2,hop)):
        end=min(s+n_fft,len(out)); length=end-s
        if mode=="spectral":
            grain=np.fft.irfft(np.abs(z)*np.exp(1j*(phase+k*advance)),n_fft)*w
            norm=w*w
        else:
            grain=frame*w
            norm=w
        out[s:end]+=grain[:length]
        weight[s:end]+=norm[:length]
    y=out[n_fft//2:n_fft//2+n]/np.maximum(weight[n_fft//2:n_fft//2+n],1e-12)
    fade=min(n//2,round(.01*sample_rate))
    if fade:
        ramp=np.linspace(0,1,fade)
        y[:fade]*=ramp; y[-fade:]*=ramp[::-1]
    return y
