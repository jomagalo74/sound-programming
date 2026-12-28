"""Generate a synthetic modulator/carrier vocoder demonstration."""
import numpy as np
from scipy.io.wavfile import write
from vocoder import vocode

def main():
    fs=48000
    t=np.arange(4*fs)/fs
    mod=(.5+.5*np.sin(2*np.pi*3*t))*np.sin(2*np.pi*(400*t+100*t*t))
    carrier=sum(np.sin(2*np.pi*110*k*t)/k for k in range(1,55))/3
    y=vocode(mod,carrier,fs)
    peak=np.max(np.abs(y))
    if peak>0: y=.8*y/peak
    write("vocoder-demo.wav",fs,np.rint(y*32767).astype(np.int16))

if __name__=="__main__": main()
