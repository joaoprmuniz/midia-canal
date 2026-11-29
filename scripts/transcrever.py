"""Transcreve um audio (pt) com faster-whisper; grava JSON com tempos absolutos (soma o offset)."""
import sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
src, dst, off = sys.argv[1], sys.argv[2], float(sys.argv[3])
modelo = sys.argv[4] if len(sys.argv) > 4 else 'base'
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
m = WhisperModel(modelo, device='cpu', compute_type='int8')
segs, info = m.transcribe(audio, language='pt', vad_filter=True, beam_size=1, word_timestamps=True)
out = [{'s': round(s.start + off, 2), 'e': round(s.end + off, 2), 't': s.text.strip(),
        'w': [[round(w.start + off, 2), round(w.end + off, 2), w.word] for w in (s.words or [])]} for s in segs]
json.dump(out, open(dst, 'w'), ensure_ascii=False)
print('segmentos', len(out))
