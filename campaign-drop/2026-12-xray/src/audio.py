# Synth sound design for the X-RAY reel: ticks on every mark, pops on the tag cards, a sweep, a soft pad.
# Usage: python3 audio.py cues.json out.wav
import json, sys, numpy as np, wave
SR, D = 48000, 22.0
cues = json.load(open(sys.argv[1])); N = int(SR * D); mix = np.zeros(N)
t_all = np.arange(N) / SR
def add(sig, at, gain):
    i = int(at * SR); j = min(N, i + len(sig)); mix[i:j] += sig[:j - i] * gain
def env(n, a, d):  # attack/decay seconds
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def tone(freqs, dur, a, d):
    n = int(dur * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) / (k + 1) for k, f in enumerate(freqs)) * env(n, a, d)
rng = np.random.default_rng(7)
def noise(dur): return rng.standard_normal(int(dur * SR))
def lowpass(x, a):  # one-pole
    y = np.zeros_like(x); acc = 0.0
    for i, v in enumerate(x): acc += a * (v - acc); y[i] = acc
    return y
# soft pad under everything (two notes, slow swell, fades for the question, back for the outro)
pad = (np.sin(2*np.pi*146.83*t_all) + .7*np.sin(2*np.pi*220*t_all) + .4*np.sin(2*np.pi*293.66*t_all)) * (0.75 + 0.25*np.sin(2*np.pi*0.18*t_all))
shape = np.interp(t_all, [0, 1.2, 15.3, 15.6, 17.8, 18.2, 20.2, 21], [0, 1, 1, .45, .45, 1.1, 1.1, 0])
# (the soft pad is replaced by the music bed, see mix.sh)
# hook: one soft pluck on frame 0
add(tone([523.25, 784], 1.2, .005, .35), 0.05, .16)
# push + rolling ball
roll = lowpass(noise(1.1), .02) * env(int(1.1*SR), .2, .6); add(roll, 2.35, .9)
# sweep: rising filtered noise
sw = noise(1.1); n = len(sw); sw = lowpass(sw, .08) * np.linspace(.2, 1, n) * env(n, .05, .9); add(sw, 3.5, .6)
add(tone([1046.5], .6, .002, .15), 4.55, .12)
# tag cards: paper pops
for t in cues['tags']: add(tone([659.25, 987.77], .5, .003, .09), t, .2)
# ticks on every mark, a touch brighter as the count climbs
for k, t in enumerate(cues['marks']):
    add(tone([1800 + 9 * k], .08, .0008, .018), t, .16 + .002 * k)
# plan reveal: warm chord swell
add(tone([261.63, 329.63, 392, 523.25], 3.0, .5, 1.6), cues['plan'] - .3, .22)
# question: one bell
add(tone([880, 1318.5], 2.0, .004, .6), 15.55, .14)
# outro: the ball rolls along the studio line, then one soft chord under the CTA
roll2 = lowpass(noise(.7), .03) * env(int(.7*SR), .05, .4); add(roll2, 18.35, .7)
add(tone([293.66, 369.99, 440, 587.33], 2.5, .2, 1.2), 19.0, .14)
mix = np.tanh(mix * 1.6) / np.tanh(1.6)
mix *= 0.89 / max(1e-6, np.abs(mix).max())
st = np.stack([mix, mix], 1)
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
