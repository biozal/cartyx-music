"""Build the portable Still Waiting comparison with local audio and no server."""
from base64 import b64encode
import json
from pathlib import Path

review = Path(__file__).resolve().parent
song = review.parent
sources = {
    'orchestra': review / 'Still-Waiting-Orchestra.mp3',
    'original': review / 'Still-Waiting.mp3',
    'previous': review / 'Still-Waiting-MP3-Timing.mp3',
    'low': song / 'Still-Waiting-Low-Cello.mp3',
}


def audio(path):
    data = path.read_bytes()
    if data.startswith(b'version https://git-lfs.github.com/spec/v1'):
        raise SystemExit(f'Run git lfs pull before building the player. Missing {path}')
    return b64encode(data).decode('ascii')


tracks = {k: audio(p) for k, p in sources.items()}
template = (review / 'compare.template.html').read_text()
dest = song / 'Still-Waiting-Compare.html'
dest.write_text(template.replace('/* LOCAL_AUDIO */ {}', json.dumps(tracks)))
print(dest)
