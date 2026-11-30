import os
import subprocess

UPLOAD_DIR = r"C:\Users\a\.gemini\antigravity\brain\507b0a9b-c11c-4a9e-a9ab-0b97eff9541e\.user_uploaded"
OUT_DIR = r"C:\Censure\OnizoukShop\media\extracted_frames"
os.makedirs(OUT_DIR, exist_ok=True)

vname = "media_1796034656379_ec74bde9.mp4"
vpath = os.path.join(UPLOAD_DIR, vname)
ffmpeg_bin = r"C:\Users\a\AppData\Local\Microsoft\WinGet\Links\ffmpeg.EXE"

out_pattern = os.path.join(OUT_DIR, "table_marbre_6p_%02d.jpg")
cmd = [ffmpeg_bin, "-y", "-i", vpath, "-vf", "fps=1", out_pattern]
res = subprocess.run(cmd, capture_output=True, text=True)

print("Frames extracted for table marbre:")
for f in sorted(os.listdir(OUT_DIR)):
    if f.startswith("table_marbre"):
        fp = os.path.join(OUT_DIR, f)
        print(f" - {f} ({os.path.getsize(fp)} bytes)")
