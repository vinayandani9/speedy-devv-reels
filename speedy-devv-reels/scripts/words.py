# Word timings for the final voice-over (any Whisper server with the OpenAI-style /v1/audio/transcriptions API; set WHISPER_URL), cleaned of Whisper's habits:
# hallucinated tails ("Subtitles by ...", "see you next time") and words that start after the audio ends.
#   python3 words.py <voice.wav> <out_words.json> [prompt="Claude, YouTube, DM"]
# Then compare the word list with the script: index i of this file is word i of the scene timings (T(i)).
import os, json, subprocess, sys
voice, out = sys.argv[1], sys.argv[2]
prompt = next((a.split('=', 1)[1] for a in sys.argv[3:] if a.startswith('prompt=')), '')
cmd = ['curl', '-s', '-m', '600', os.environ.get('WHISPER_URL', 'http://127.0.0.1:3900').rstrip('/') + '/v1/audio/transcriptions', '-F', f'file=@{voice}', '-F', 'model=whisper-1',
       '-F', 'language=en', '-F', 'response_format=verbose_json', '-F', 'timestamp_granularities[]=word']
if prompt: cmd += ['--form-string', f'prompt={prompt}']
d = json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout)
end = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice], capture_output=True, text=True).stdout)
BAD = ('subtitles by', 'amara', 'see you next time', 'thanks for watching', 'thank you for watching')
ws = [w for w in d.get('words', []) if w['start'] < end - 0.05]
txt = ' '.join(w['word'] for w in ws).lower()
for b in BAD:
    if b in txt:
        print('dropping hallucinated tail:', b)
        n = len(b.split()); toks = [w['word'].lower().strip('.,!?') for w in ws]
        for i in range(len(toks) - n + 1):
            if ' '.join(toks[i:i + n]) == b: ws = ws[:i]; break
d['words'] = [{'word': w['word'].strip(), 'start': round(w['start'], 2), 'end': round(w['end'], 2)} for w in ws]
json.dump(d, open(out, 'w'))
print(len(d['words']), 'words, last:', d['words'][-1] if d['words'] else None)
