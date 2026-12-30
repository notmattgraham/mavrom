"""Builds the /brandbuddy hero video (assets/social-dash/sd-demo.mp4 + its poster) from BrandBuddy's demo-data screen
recordings in assets/brandbuddy/source/screens-demo/videos/ (untracked). Each segment is a stretch of one recording;
neighbors crossfade, and the last moments fade into the first frame so the loop never jumps. Prints where each step
starts in the finished video: copy those into DEMO_CHIPS in social_dash.py. Needs ffmpeg.
    python3 tools/make_demo_video.py"""
import json, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'assets/brandbuddy/source/screens-demo/videos'
OUT = ROOT / 'assets/social-dash/sd-demo.mp4'
POSTER = ROOT / 'assets/social-dash/sd-demo.webp'
X = 0.3      # crossfade between segments, seconds
TAIL = 0.4   # fade from the last frame into the first, so the loop is seamless

# (recording, start, length, chip)
SEGMENTS = [
    ('flow-tight.mp4', 1.5, 4.7, 'Record'),    # camera, hit record, 0:00 to 0:03
    ('flow-tight.mp4', 9.6, 6.2, 'Record'),    # takes, Next, send step: Punch picked, the note typed
    ('flow-tight.mp4', 17.5, 1.1, 'Review'),   # Send to BrandBuddy: the button turns into the mascot
    ('flow-tight.mp4', 19.8, 2.4, 'Review'),   # Editing your video (skips the app's brief flash of Home in between)
    ('flow-tight.mp4', 25.3, 5.0, 'Review'),   # "Here's your video!", the edit plays
    ('flow-tight.mp4', 32.3, 3.9, 'Review'),   # the Report: rings fill, the tip
    ('flow-tight.mp4', 39.8, 2.0, 'Post'),     # Schedule: each video to all four platforms
    ('flow-tight.mp4', 42.8, 2.0, 'Track'),    # Home stats
    ('flow-tight.mp4', 47.6, 3.2, 'Track'),    # Community, scrolling
]

norm = 'scale=600:1304:flags=lanczos,fps=30,format=yuv420p,settb=AVTB'
args, parts = ['ffmpeg', '-v', 'error', '-y'], []
for k, (f, s, d, _) in enumerate(SEGMENTS):
    args += ['-ss', str(s), '-t', str(d), '-i', str(SRC / f)]
    parts.append(f'[{k}:v]setpts=PTS-STARTPTS,{norm}[s{k}]')
# crossfade the segments one after another
cur, length, starts = 's0', SEGMENTS[0][2], [0.0]
for k in range(1, len(SEGMENTS)):
    off = length - X
    parts.append(f'[{cur}][s{k}]xfade=transition=fade:duration={X}:offset={off:.3f}[x{k}]')
    starts.append(off); cur = f'x{k}'; length = off + SEGMENTS[k][2]
# the first frame, held, fades in over the last TAIL seconds
n = len(SEGMENTS)
args += ['-ss', str(SEGMENTS[0][1]), '-t', str(TAIL + 0.5), '-i', str(SRC / SEGMENTS[0][0])]
parts.append(f'[{n}:v]setpts=PTS-STARTPTS,{norm},trim=end_frame=1,loop=loop=60:size=1:start=0,setpts=N/30/TB[first]')
parts.append(f'[{cur}][first]xfade=transition=fade:duration={TAIL}:offset={length - TAIL:.3f},trim=duration={length:.3f},format=yuv420p[out]')
args += ['-filter_complex', ';'.join(parts), '-map', '[out]', '-an', '-c:v', 'libx264', '-profile:v', 'high',
         '-preset', 'slow', '-crf', '26', '-g', '30', '-movflags', '+faststart', str(OUT)]
subprocess.run(args, check=True)
# poster: the first frame, so the phone never shows a blank screen before the video starts
png = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(OUT), '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'],
                     check=True, capture_output=True).stdout
from PIL import Image
import io
Image.open(io.BytesIO(png)).convert('RGB').save(POSTER, quality=82, method=6)
chips = {}
for (f, s, d, chip), t in zip(SEGMENTS, starts):
    chips.setdefault(chip, round(t, 2))
print(json.dumps({'length': round(length, 2), 'chips': chips, 'kb': OUT.stat().st_size // 1024}))
