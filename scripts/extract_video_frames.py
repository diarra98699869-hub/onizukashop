import os
import subprocess

UPLOAD_DIR = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded"
OUT_DIR = r"C:\Censure\OnizoukShop\media\extracted_frames"
os.makedirs(OUT_DIR, exist_ok=True)

videos = {
    'armoire_4p': 'media_1796034148897_859695ed.mp4',
    'chambre_vid1': 'media_1796034258862_fa791e12.mp4',
    'chambre_vid2': 'media_1796034266608_bda385a3.mp4',
    'chambre_vid3': 'media_1796034275124_669edc41.mp4',
    'chambre_vid4': 'media_1796034291789_e19c81e1.mp4',
}

ffmpeg_bin = r"C:\Users\a\AppData\Local\Microsoft\WinGet\Links\ffmpeg.EXE"

for name, fname in videos.items():
    vpath = os.path.join(UPLOAD_DIR, fname)
    if not os.path.exists(vpath):
        print(f"Missing: {vpath}")
        continue
    out_pattern = os.path.join(OUT_DIR, f"{name}_%02d.jpg")
    cmd = [ffmpeg_bin, "-y", "-i", vpath, "-vf", "fps=1", out_pattern]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(f"Extracted frames for {name}")

print("\nFiles in OUT_DIR:")
for f in sorted(os.listdir(OUT_DIR)):
    fp = os.path.join(OUT_DIR, f)
    print(f" - {f} ({os.path.getsize(fp)} bytes)")
