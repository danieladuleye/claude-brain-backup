"""Transcribe a video that has no YouTube captions (CPU faster-whisper, 'small' int8).

usage: py -3.14 -I transcribe.py VIDEO_DIR [--model small]
Reads VIDEO_DIR/v.mp4 and writes VIDEO_DIR/transcript.txt as '[mm:ss.s] text' lines, the same format vidqueue makes from
captions, then sets status.json subs = 'whisper'. Roughly 1-2x real time on this laptop, so run it in the background.
"""
import argparse, json, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vidqueue import FFMPEG, NOWIN  # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--model', default='small')
    a = ap.parse_args()
    src = os.path.join(a.dir, 'v.mp4')
    wav = os.path.join(tempfile.gettempdir(), f'vq_{os.path.basename(os.path.normpath(a.dir))}.wav')
    subprocess.run([FFMPEG, '-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-ac', '1', '-ar', '16000', wav], check=True, creationflags=NOWIN)
    from faster_whisper import WhisperModel
    model = WhisperModel(a.model, device='cpu', compute_type='int8')
    segs, info = model.transcribe(wav, vad_filter=True, beam_size=1)
    out = os.path.join(a.dir, 'transcript.txt')
    n = 0
    with open(out + '.part', 'w', encoding='utf-8') as f:
        for s in segs:
            f.write(f'[{int(s.start // 60):02d}:{s.start % 60:04.1f}] {s.text.strip()}\n'); f.flush(); n += 1
    os.replace(out + '.part', out)
    os.remove(wav)
    p = os.path.join(a.dir, 'status.json')
    st = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    st['subs'] = 'whisper'; st['whisper_lang'] = info.language
    json.dump(st, open(p, 'w', encoding='utf-8'), indent=1)
    print(f'{n} segments, language {info.language}, wrote {out}')


if __name__ == '__main__':
    main()
