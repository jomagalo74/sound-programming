"""Reproducible WAV audio inspection and format checks."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.io.wavfile import read

def normalize(data):
    x=np.asarray(data)
    if x.dtype.kind=="u":
        midpoint=(np.iinfo(x.dtype).max+1)/2
        return (x.astype(float)-midpoint)/midpoint
    if x.dtype.kind=="i":
        return x.astype(float)/(-float(np.iinfo(x.dtype).min))
    if x.dtype.kind=="f":
        return x.astype(float)
    raise ValueError("Unsupported sample type")

def db(value):
    return float(20*np.log10(value)) if value>0 else None

def analyze(data, sample_rate, quiet_db=-60):
    x=normalize(data)
    if x.ndim==1: x=x[:,None]
    if x.ndim!=2 or not x.size or not np.isfinite(x).all() or not isinstance(sample_rate,(int,np.integer)) or sample_rate<=0 or not np.isfinite(quiet_db):
        raise ValueError("Invalid audio or sample rate")
    channels=[]
    frame=max(1,round(.02*sample_rate))
    threshold=10**(quiet_db/20)
    for c in x.T:
        peak=float(np.max(np.abs(c)))
        rms=float(np.sqrt(np.mean(c*c)))
        quiet=sum(np.sqrt(np.mean(c[i:i+frame]**2))<=threshold for i in range(0,len(c),frame))
        spectrum=np.abs(np.fft.rfft(c*np.hanning(len(c))))
        freq=np.fft.rfftfreq(len(c),1/sample_rate)
        centroid=float(np.dot(freq,spectrum)/spectrum.sum()) if spectrum.sum()>0 else None
        channels.append(dict(peak_dbfs=db(peak),rms_dbfs=db(rms),full_scale_fraction=float(np.mean(np.abs(c)>=1-1e-7)),dc_offset=float(np.mean(c)),quiet_frame_fraction=float(quiet/((len(c)+frame-1)//frame)),spectral_centroid_hz=centroid))
    return dict(sample_rate=int(sample_rate),channels=x.shape[1],samples=x.shape[0],duration_seconds=x.shape[0]/sample_rate,quiet_threshold_dbfs=quiet_db,channel_metrics=channels)

def inspect(path, expected_rate=None, expected_channels=None):
    fs,data=read(path)
    report=analyze(data,fs)
    report["checks"]={k:report[k]==v for k,v in (("sample_rate",expected_rate),("channels",expected_channels)) if v is not None}
    report["format_pass"]=all(report["checks"].values())
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("--sample-rate",type=int); p.add_argument("--channels",type=int); p.add_argument("--output")
    args=p.parse_args()
    try:
        report=inspect(args.input,args.sample_rate,args.channels)
        payload=json.dumps(report,indent=2,allow_nan=False)
        if args.output: Path(args.output).write_text(payload+"\n",encoding="utf-8")
        else: print(payload)
        return 0 if report["format_pass"] else 1
    except (OSError,ValueError) as e:
        p.exit(2,str(e)+"\n")

if __name__=="__main__": raise SystemExit(main())
