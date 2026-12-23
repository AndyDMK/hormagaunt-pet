"""Install just the Hormagaunt pack, without modifying agent configuration."""

import argparse
import os
from pathlib import Path
import shutil
import tempfile

SOURCE = Path(__file__).resolve().parent
FILES = ("pet.json", "spritesheet.webp")


def install(root):
    parent = root.expanduser() / "pets"
    dest = parent / "hormagaunt"
    for name in FILES:
        if not (SOURCE / name).is_file():
            raise SystemExit(f"Missing {name}. Extract the whole pack before installing.")
    if dest.is_symlink() or dest.exists():
        if not dest.is_symlink() and all(
            (dest / name).is_file()
            and (dest / name).read_bytes() == (SOURCE / name).read_bytes()
            for name in FILES
        ):
            print(f"Already installed at {dest}")
            return
        raise SystemExit(f"Refusing to overwrite {dest}. Move it aside and retry.")
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        stage = Path(tmp) / "pack"
        stage.mkdir()
        for name in FILES:
            shutil.copyfile(SOURCE / name, stage / name)
        stage.rename(dest)
    print(f"Installed at {dest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("claude", "codex"), default="claude")
    args = parser.parse_args()
    key = "CLAUDE_CONFIG_DIR" if args.target == "claude" else "CODEX_HOME"
    install(Path(os.environ.get(key) or Path.home() / ("." + args.target)))
