"""Generate a synthetic rotating four-channel WAV."""
import wave
import numpy as np
from spatial import spatialize

def main():
    fs=48000
    t=np.arange(8*fs)/fs
    envelope=np.minimum(1,np.minimum(t,8-t)*20)
    x=.5*envelope*np.sin(2*np.pi*440*t)
    y=spatialize(x,360*t/8)
    pcm=np.rint(np.clip(y,-1,1)*32767).astype("<i2")
    with wave.open("quad-demo.wav","wb") as f:
        f.setnchannels(4)
        f.setsampwidth(2)
        f.setframerate(fs)
        f.writeframes(pcm.tobytes())

if __name__=="__main__": main()
