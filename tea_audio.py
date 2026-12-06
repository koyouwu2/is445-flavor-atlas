"""AI-assisted original synthesized data sounds; no external recordings or music."""
import io, wave
import numpy as np

RATE = 22050

def pitch_hz(share):
    """Map a 0–100% catalog share to 220–660 Hz (linear)."""
    return 220 + 440 * min(100, max(0, float(share))) / 100

def wav_bytes(samples):
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes((np.clip(samples,-1,1)*32767).astype('<i2').tobytes())
    return buf.getvalue()

def cue(share, volume=0.35):
    t = np.arange(int(RATE*0.75))/RATE
    f = pitch_hz(share)
    envelope = np.minimum(t/0.025,1)*np.exp(-5*t)*np.minimum((0.75-t)/0.045,1)
    return volume*envelope*(0.75*np.sin(2*np.pi*f*t)+0.15*np.sin(2*np.pi*f*2.01*t))

def selection_audio(share):
    return wav_bytes(cue(share))

def distribution_audio(shares):
    if not shares: return wav_bytes(np.zeros(RATE//4))
    return wav_bytes(np.concatenate([np.concatenate([cue(p),np.zeros(RATE//8)]) for p in shares]))

def ambient_audio(seconds=20):
    # Original water-like filtered noise with soft movement, not a field recording.
    rng = np.random.default_rng(445)
    t = np.arange(int(seconds*RATE))/RATE
    white = rng.normal(0,1,len(t)); smooth = np.convolve(white,np.ones(48)/48,mode='same')
    soft = np.convolve(white,np.ones(240)/240,mode='same')
    fade = np.minimum(t/1.2,1)*np.minimum((seconds-t)/1.2,1)
    signal = (0.17*smooth+0.42*soft)*(0.75+0.25*np.sin(2*np.pi*0.19*t))*fade
    return wav_bytes(signal)
