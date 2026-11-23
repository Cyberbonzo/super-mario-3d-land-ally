"""Use the local Henriko Magnifico ZIP with the native v1.0.9 install."""
import argparse
import hashlib
from pathlib import Path
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="v1.0.9 source checkout")
parser.add_argument("archive", type=Path, help="original 1080p texture ZIP")
parser.add_argument("game", type=Path, help="private game directory")
args = parser.parse_args()
sys.path.insert(0, str(args.source.resolve() / "tools"))
import hd_pack

with args.archive.open("rb") as stream:
    digest = hashlib.file_digest(stream, "sha256").hexdigest()
if digest != hd_pack.PACK_SHA256:
    raise SystemExit("The archive does not match the supported 1080p pack.")
user = args.game / "userdata"
root = user / "hd-textures"
root.mkdir(parents=True, exist_ok=True)
target = root / hd_pack.PACK_NAME
if not target.exists():
    with tempfile.TemporaryDirectory(dir=root) as work:
        staging = Path(work) / "textures"
        staging.mkdir()
        hd_pack.extract_textures(args.archive, staging)
        (staging / ".archive-sha256").write_text(digest + "\n", encoding="ascii")
        staging.rename(target)
if ((target / ".archive-sha256").read_text().strip() != digest
        or len(list(target.glob("*.png"))) != 297):
    raise SystemExit("Existing texture directory failed verification.")
settings = user / "settings.ini"
lines = settings.read_text(encoding="utf-8-sig").splitlines() if settings.exists() else []
options = dict(language=1, hd_textures=1, aspect_ratio=1, widescreen=1,
               single_screen=1, smart_layout=0, swap_screens=0, picture_in_picture=0,
               fullscreen=1, resolution=4, gpu_renderer=1)
lines = [line for line in lines if line.partition("=")[0].strip() not in options]
lines.extend(f"{key}={value}" for key, value in options.items())
with tempfile.NamedTemporaryFile("w", dir=user, encoding="utf-8", delete=False) as file:
    file.write("\n".join(lines) + "\n")
Path(file.name).replace(settings)
print(f"Installed 297 HD textures in {target}")
