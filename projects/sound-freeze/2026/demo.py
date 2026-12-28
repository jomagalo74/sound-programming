import numpy as np
from scipy.io.wavfile import write
from freeze import freeze

def main():
    fs=48000
    t=np.arange(2*fs)/fs
    x=.3*np.sin(2*np.pi*(220*t+110*t*t))+.15*np.sin(2*np.pi*660*t)
    write("original.wav",fs,x.astype(np.float32))
    for mode in ("granular","spectral"):
        write(mode+"-freeze.wav",fs,freeze(x,fs,.8,4,mode).astype(np.float32))

if __name__=="__main__": main()
