"""Render a synthetic source and its granular version: source.wav and granular.wav."""
import numpy as np
from scipy.io.wavfile import write
from granular import render

def main():
    fs=48000
    t=np.arange(2*fs)/fs
    # Rising plucked notes, so position jitter is audible as changing pitch.
    x=np.zeros_like(t)
    for k,f in enumerate((220,277.18,329.63,440)):
        s=t-k*.5
        on=(s>=0)&(s<.5)
        env=np.minimum(1,s[on]*200)*np.exp(-5*s[on])*np.minimum(1,(.5-s[on])*100)
        x[on]=env*sum(np.sin(2*np.pi*f*h*s[on])/h for h in (1,2,3))
    x*=.4/np.max(np.abs(x))
    y=render(x,fs,4,grain_ms=120,density=25,position=.5,jitter=.4,spread=.8,seed=7)
    for name,data in (("source.wav",x),("granular.wav",y)):
        write(name,fs,np.round(data*32767).astype(np.int16))

if __name__=="__main__": main()
