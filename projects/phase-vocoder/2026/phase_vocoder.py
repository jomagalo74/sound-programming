"""Offline phase-vocoder time stretching."""
import numpy as np
from scipy.signal import stft, istft

def stretch(signal, factor, n_fft=2048, hop=512):
    x=np.asarray(signal,dtype=float)
    if x.ndim!=1 or not x.size or not np.isfinite(x).all():
        raise ValueError("Expected nonempty finite mono audio")
    if not np.isfinite(factor) or not .25<=factor<=4:
        raise ValueError("Factor must be between .25 and 4")
    if not isinstance(n_fft,int) or not isinstance(hop,int) or n_fft<16 or n_fft%2 or not 1<=hop<=n_fft//2:
        raise ValueError("Invalid FFT or hop size")
    length=max(1,round(len(x)*factor))
    if factor==1: return x.copy()
    padded=np.pad(x,(0,max(0,n_fft-len(x))))
    _,_,z=stft(padded,window="hann",nperseg=n_fft,noverlap=n_fft-hop,boundary="zeros",padded=True)
    steps=np.arange(0,z.shape[1]-1,1/factor)
    out=np.empty((z.shape[0],len(steps)),dtype=complex)
    expected=2*np.pi*hop*np.arange(z.shape[0])/n_fft
    phase=np.angle(z[:,0])
    for k,t in enumerate(steps):
        i=int(t); alpha=t-i
        mag=(1-alpha)*np.abs(z[:,i])+alpha*np.abs(z[:,i+1])
        out[:,k]=mag*np.exp(1j*phase)
        delta=np.angle(z[:,i+1])-np.angle(z[:,i])-expected
        delta=(delta+np.pi)%(2*np.pi)-np.pi
        phase+=expected+delta
    _,y=istft(out,window="hann",nperseg=n_fft,noverlap=n_fft-hop,boundary=True)
    return np.pad(y,(0,max(0,length-len(y))))[:length]
