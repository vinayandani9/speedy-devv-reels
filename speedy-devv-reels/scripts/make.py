# make.py <reel dir> : build -> HyperFrames render (silent) -> mix voice + effects -> <reel dir>/reel.mp4
# Needs: ffmpeg, the HyperFrames CLI (on PATH, or set HYPERFRAMES), numpy python for sfx.py.
import json, os, subprocess, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.abspath(sys.argv[1])
F = json.load(open(os.path.join(HERE, '..', 'formula.json')))
import shutil, sys
HF = os.environ.get('HYPERFRAMES') or shutil.which('hyperframes') or 'hyperframes'   # HyperFrames CLI (npm i -g hyperframes, or set HYPERFRAMES)
PY = os.environ.get('NUMPY_PY', sys.executable)   # a python with numpy
run = lambda *a, **k: subprocess.run(*a, check=True, **k)
run([sys.executable, os.path.join(HERE, 'build.py'), RD])
R = json.load(open(os.path.join(RD, 'reel.json')))
if R.get('bg_video'):   # 3D reels: Blender frames (bg/0000.png...) -> hf/<bg_video>; HyperFrames shows a video layer 1 frame late, so lead by one
    run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(F['fps']), '-i', os.path.join(RD, 'bg', '%04d.png'),
         '-vf', 'tpad=start=1:start_mode=clone', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p',
         os.path.join(RD, 'hf', R['bg_video'])])
sfxdir = os.path.join(HERE, '..', 'assets', 'sfx')
if not os.path.exists(os.path.join(sfxdir, 'faint.wav')): run([PY, '-I', os.path.join(HERE, 'sfx.py'), sfxdir])
env = dict(os.environ, DO_NOT_TRACK='1', HYPERFRAMES_NO_TELEMETRY='1', HYPERFRAMES_SKIP_SKILLS='1')
silent = os.path.join(RD, 'silent.mp4')
run([HF, 'render', '-o', silent], cwd=os.path.join(RD, 'hf'), env=env)
man = json.load(open(os.path.join(RD, 'manifest.json'))); dur = man['frames'] / man['fps']
voice = next(os.path.join(RD, v) for v in ('voice.wav', 'voice.mp3') if os.path.exists(os.path.join(RD, v)))
ins = ['-i', silent, '-i', voice]; fl = ['[1:a]aresample=48000,aformat=channel_layouts=mono[v]']; mix = ['[v]']
for k, c in enumerate(man['sfx']):
    ins += ['-i', os.path.join(sfxdir, c['kind'] + '.wav')]; ms = int(c['f'] / man['fps'] * 1000)
    fl.append(f'[{k + 2}:a]aresample=48000,volume={F["sfx"]["gain_db"][c["kind"]]}dB,adelay={ms}|{ms}[s{k}]'); mix.append(f'[s{k}]')
pre = f'{"".join(mix)}amix=inputs={len(mix)}:normalize=0,apad,atrim=0:{dur:.3f}'
import re
lim = 10 ** (F['sfx']['tp'] / 20)
chain = lambda g: pre + f',volume={g:.2f}dB,aresample=192000,alimiter=limit={lim:.4f}:level=disabled:attack=1:release=60,aresample=48000'
def loud(g):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *ins, '-filter_complex', ';'.join(fl + [chain(g) + ',ebur128=peak=true[a]']),
                        '-map', '[a]', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
gain = 0.0
for _ in range(4):   # gain then a true-peak limiter; the limiter takes some loudness back, so measure and correct
    I0 = loud(gain)
    if abs(I0 - F['sfx']['lufs']) <= 0.3: break
    gain += F['sfx']['lufs'] - I0
fl.append(chain(gain) + '[a]')
out = os.path.join(RD, 'reel.mp4')
run(['ffmpeg', '-loglevel', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]',
     '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-r', str(man['fps']), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{dur:.3f}', out])
print('wrote', out)
