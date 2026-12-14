"""Export the approved edit and sound markers. Frames and bars start at zero."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return (ROOT / 'docs' / name).read_text(encoding='utf-8-sig')

def build():
    shots = {}
    cursor = 0
    for key, a, b, bars in re.findall(r'^- \*\*(S\d+) \(`(\d+)–(\d+)`, (\d+) bars', read('director-bible.md'), re.M):
        if int(a) != cursor or int(b)-cursor != int(bars)*40 or key != f'S{len(shots)+1:02d}':
            raise ValueError(f'Inconsistent edit at {key}')
        cursor = int(b)
        shots[key] = dict(start=int(a), end=cursor)
    if len(shots)!=28 or cursor!=5760:
        raise ValueError('Expected 28 shots spanning 5760 frames')
    events = []
    for line in read('music-and-sound-guide.md').splitlines():
        if not line.startswith('| `') or ' / S' not in line:
            continue
        frames, label, name, description = (s.strip(' `') for s in line.strip('|').split('|'))
        bar, key = label.split(' / ')
        onsets = [int(s) for s in frames.split(',')]
        for frame in onsets:
            start = shots[key]['start']
            if not start <= frame < shots[key]['end'] or bar != f'Bar {onsets[0]//40}':
                raise ValueError(line)
            events.append(dict(id=name, frame=frame, bar=frame//40, shot=key, local_frame=frame-start,
                               sample=frame*2000, description=description))
    if len(events)!=19 or len({e['id'] for e in events})!=17:
        raise ValueError('Expected 17 distinct sound cues with 19 onsets')
    return dict(fps=24, sample_rate=48000, bpm=144, shots=shots, events=events)

if __name__ == '__main__':
    data = build()
    path = ROOT / 'out' / 'timing.json'
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(path, len(data['shots']), len(data['events']))

