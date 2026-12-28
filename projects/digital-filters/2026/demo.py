import numpy as np
from scipy.io.wavfile import write
from filters import design, apply, response

def main():
    fs=48000
    x=np.random.default_rng(2026).uniform(-.2,.2,fs*3)
    write("original.wav",fs,x.astype(np.float32))
    for kind,cutoff in (("lowpass",1000),("highpass",1000),("bandpass",[500,2000]),("bandstop",[500,2000])):
        sos=design(kind,cutoff,fs)
        write(kind+".wav",fs,apply(x,sos).astype(np.float32))
        f,h=response(sos,fs)
        np.savetxt(kind+"-response.csv",np.column_stack((f,20*np.log10(np.maximum(abs(h),1e-12)))),delimiter=",",header="frequency_hz,gain_db",comments="")

if __name__=="__main__": main()
