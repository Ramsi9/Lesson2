# AI 3D Studio
Run from this directory. Use a new output directory per take. Install Node dependencies with pnpm install --frozen-lockfile.

- Blender 5.3 product test (first, middle and final frames): `blender -b -t 8 --python-exit-code 1 -P product.py -- renders/check 360 60 --preview`
- Full sequence: `blender -b -t 8 --python-exit-code 1 -P product.py -- renders/take01 360 60`. Width 1080 and 150 frames give five seconds at 30 fps. Use a positive even width and at least four frames.
- Encode using FFmpeg (install with python -m pip install --target .tools imageio-ffmpeg): `python encode.py renders/take01`. Check the expected frame count before delivery.
- Three.js projection with GSAP and Remotion: `pnpm exec remotion render orbit.jsx Orbit renders/orbit.mp4`. This abstract motion study does not depict a physical molecule.
- Keep local assets, configuration and media outside version control.

