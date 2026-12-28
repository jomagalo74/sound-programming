import wave
import numpy as np
from digibass import render

def main():
    t=np.arange(800)/100
    sensor=np.column_stack((np.sin(2*np.pi*.25*t),.5+.4*np.sin(2*np.pi*2*t),np.cos(2*np.pi*.5*t)))
    y=render(sensor)
    with wave.open("digibass-demo.wav","wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(48000)
        f.writeframes(np.rint(y*32767).astype("<i2").tobytes())

if __name__=="__main__": main()
