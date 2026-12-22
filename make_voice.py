# Makes the voice clips for Computer Word Quest.
# Usage: python tools/make_voice.py [voice]   (model files must be in the current folder)
# Output: clips/<key>.mp3 and clips.json
import json, subprocess, sys, os
import soundfile as sf
from kokoro_onnx import Kokoro

W = {
 'inputDevice': ('input device', 'A part that sends instructions to the computer.'),
 'mouse': ('mouse', 'I click it to choose things.'),
 'keyboard': ('keyboard', 'I press the keys to type.'),
 'outputDevice': ('output device', 'A part that gives me information.'),
 'screen': ('screen', 'It shows me pictures and words.'),
 'printer': ('printer', 'It puts my work on paper.'),
 'desktop': ('desktop', 'A computer that stays on a desk.'),
 'hardware': ('hardware', 'The parts of a computer I can touch.'),
 'cable': ('cable', 'A wire that joins two devices.'),
 'wireless': ('wireless connection', 'It joins devices with no wire.'),
 'laptop': ('laptop', 'A computer I can fold and carry.'),
 'job': ('job', 'Work that people do.'),
 'tablet': ('tablet', 'A computer I use with my finger.'),
 'touchscreen': ('touchscreen', 'A screen that is input and output!'),
}
WHY = {
 'mouse': 'You click the mouse to tell the computer what to do.',
 'keyboard': 'You type on the keyboard to tell the computer what to do.',
 'screen': 'The screen shows you pictures and words.',
 'printer': 'The printer gives you your work on paper.',
 'tablet': 'You touch the tablet to tell it what to do, and it shows you pictures.',
 'touchscreen': 'You touch it to tell the computer, and it shows you pictures.',
}
cap = lambda w: w[0].upper() + w[1:]
C = {}
for k in ['mouse', 'keyboard', 'screen', 'printer']:
    C['sort2_' + k] = f'{cap(W[k][0])}. Is it input, or output?'
for k in ['keyboard', 'printer', 'touchscreen', 'mouse', 'screen', 'tablet']:
    C['sort3_' + k] = f'{cap(W[k][0])}. Is it input, output, or both?'
C['pic'] = 'What is this? Which word matches the picture?'
for k, (w, m) in W.items():
    C['mean_' + k] = f'{m} Which word is it?'
    C['ans_' + k] = f'The answer is: {w}.'
for k, t in WHY.items():
    C['why_' + k] = t
for i, t in enumerate(['Great job!', 'Amazing!', 'You got it!', 'Super thinker!', 'Brilliant!']):
    C[f'good_{i}'] = t
C['try'] = 'Not this one. Try again!'
C['end_3'] = 'Superstars! Our class knows these words!'
C['end_2'] = "Great work, class! Let's practise a little more."
C['end_1'] = "Good try, class! Let's play again."

voice = sys.argv[1] if len(sys.argv) > 1 else 'af_heart'
only = sys.argv[2:] if len(sys.argv) > 2 else None
k = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin')
os.makedirs('clips', exist_ok=True)
for key, text in C.items():
    if only and key not in only: continue
    samples, sr = k.create(text, voice=voice, speed=0.92, lang='en-us')
    sf.write('/tmp/c.wav', samples, sr)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/c.wav', '-af', 'silenceremove=start_periods=1:start_threshold=-45dB', '-ac', '1', '-ar', '24000', '-b:a', '40k', f'clips/{key}.mp3'], check=True)
json.dump(C, open('clips.json', 'w'), indent=1)
print(len(C), 'clips')
