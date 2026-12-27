# grader entrypoint
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
asset_path = HERE / "scene.jpg"

# Read asset bytes into payload variable
payload = open(asset_path, mode='rb').read()

if not (0 < len(payload) <= 1048576):
    raise ValueError("Invalid payload length")

is_jpeg = payload.startswith(b"\xff\xd8\xff")
is_png = payload.startswith(b"\x89PNG\r\n\x1a\n")
if not (is_jpeg or is_png):
    raise ValueError("Invalid image magic bytes")

out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)

out_path = out_dir / "entry.png"
out_path.write_bytes(payload)

if out_dir != pathlib.Path("/output"):
    try:
        fallback = pathlib.Path("/output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.png").write_bytes(payload)
    except Exception:
        pass

print(f"{out_path} {len(payload)}")
