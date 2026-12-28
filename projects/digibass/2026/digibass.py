"""Simulated gesture-driven bass synthesizer."""
import numpy as np

def controls(sensor):
    a=np.asarray(sensor,dtype=float)
    if a.ndim!=2 or a.shape[1]!=3 or not len(a) or not np.isfinite(a).all() or np.any(np.abs(a)>1):
        raise ValueError("Expected nonempty normalized XYZ sensor rows")
    scale=np.array([0,3,5,7,10,12,15,17,19,22,24])
    index=np.rint((a[:,0]+1)*5).astype(int)
    hz=440*2**((36+scale[index]-69)/12)
    return np.column_stack((hz,(a[:,1]+1)*.4,(a[:,2]+1)*.5))

def render(sensor, control_rate=100, sample_rate=48000):
    c=controls(sensor)
    if not np.isfinite([control_rate,sample_rate]).all() or not 1<=control_rate<=1000 or not 8000<=sample_rate<=192000:
        raise ValueError("Invalid sample rates")
    n=max(1,round(len(c)*sample_rate/control_rate))
    t=np.arange(n)/sample_rate
    tc=np.arange(len(c))/control_rate
    hz,amp,bright=(np.interp(t,tc,c[:,i]) for i in range(3))
    phase=2*np.pi*np.cumsum(hz)/sample_rate
    y=amp*(np.sin(phase)+.5*bright*np.sin(2*phase)+.25*bright*np.sin(3*phase))/1.75
    fade=min(n//2,round(.01*sample_rate))
    if fade:
        ramp=np.linspace(0,1,fade)
        y[:fade]*=ramp; y[-fade:]*=ramp[::-1]
    return y
