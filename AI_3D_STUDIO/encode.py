from pathlib import Path
import subprocess,sys,shutil
def encode(folder):
    folder=Path(folder).resolve()
    frames=sorted(folder.glob("frame_*.png"))
    if len(frames)<2 or any(p.name!=f"frame_{i:04}.png" or not p.stat().st_size for i,p in enumerate(frames,1)):
        raise ValueError("Check sequence numbering and file sizes")
    ff=shutil.which("ffmpeg") or next(Path(__file__).parent.glob("node_modules/.pnpm/@remotion+compositor-win32-x64-msvc*/node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe"))
    subprocess.run([str(ff),"-n","-v","error","-framerate","30","-start_number","1","-i",str(folder/"frame_%04d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-crf","16",str(folder/"clip.mp4")],check=True)
    print(len(frames),"frames")
if __name__=="__main__":encode(sys.argv[1])
