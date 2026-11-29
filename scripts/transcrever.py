"""Transcreve um audio (pt) com faster-whisper base; grava JSON com tempos absolutos."""
import sys, json
from faster_whisper import WhisperModel
src, dst, off = sys.argv[1], sys.argv[2], float(sys.argv[3])
m = WhisperModel('base', device='cpu', compute_type='int8', cpu_threads=4)
segs, info = m.transcribe(src, language='pt', vad_filter=True, beam_size=1)
out = [{'s': round(s.start + off, 2), 'e': round(s.end + off, 2), 't': s.text.strip()} for s in segs]
json.dump(out, open(dst, 'w'), ensure_ascii=False)
print('segmentos', len(out))
