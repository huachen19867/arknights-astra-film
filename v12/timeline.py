from functools import lru_cache
from pathlib import Path
import json
import wave
import numpy as np

W, H, FPS, BPM, FPB = 1920, 1080, 24, 144, 10
TOTAL_FRAMES, SR, SAMPLES_PER_FRAME = 2880, 48000, 2000
ROOT = Path(__file__).resolve().parents[1]
TIMING = json.loads((ROOT/'v3/master/timing.json').read_text('utf-8-sig'))
BOUNDS = tuple(beat*FPB for beat in TIMING['act_beats'])
ACTS = tuple(zip(BOUNDS, BOUNDS[1:]))
SFX = tuple((round(event['sample']/SAMPLES_PER_FRAME), event['id']) for event in TIMING['events'])
DIALOGUE = tuple((round(line['start']*FPS), line['text']) for line in
                 json.loads((ROOT/'v4/master/dialogue.json').read_text('utf-8-sig')))


@lru_cache(maxsize=1)
def speech_envelope():
    with wave.open(str(ROOT/'v4/master/dialogue.wav')) as audio:
        if audio.getparams()[:4] != (2, 3, SR, TOTAL_FRAMES*SAMPLES_PER_FRAME):
            raise ValueError('Expected 120 s stereo PCM24 at 48 kHz')
        rms = np.empty(TOTAL_FRAMES, np.float32)
        for start in range(0, TOTAL_FRAMES, FPS):
            raw = np.frombuffer(audio.readframes(SR), np.uint8).reshape(-1, 3)
            pcm = (raw[:, 2].view(np.int8).astype(np.float32)*65536 +
                   raw[:, 1].astype(np.float32)*256 + raw[:, 0])/8388608
            rms[start:start+FPS] = np.sqrt((pcm**2).reshape(FPS, -1).mean(1))
    active = rms[rms > .001]
    peak = np.percentile(active, 95) if active.size else 1
    return np.convolve(np.clip((rms-.001)/peak, 0, 1), [.16, .68, .16], 'same')
