import numpy as np
from scipy.io.wavfile import write
from phase_vocoder import stretch

def main():
    fs=48000
    t=np.arange(2*fs)/fs
    x=.3*np.sin(2*np.pi*440*t)+.15*np.sin(2*np.pi*660*t)
    x*=np.minimum(1,np.minimum(t,2-t)*20)
    write("original.wav",fs,x.astype(np.float32))
    write("stretched.wav",fs,stretch(x,1.75).astype(np.float32))

if __name__=="__main__": main()
