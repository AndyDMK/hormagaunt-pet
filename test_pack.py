import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parent


class PackTests(unittest.TestCase):
    def test_lossless_v2_sheet(self):
        manifest = json.loads((ROOT / "pet.json").read_text())
        self.assertEqual(manifest["id"], "hormagaunt")
        self.assertEqual(manifest["spriteVersionNumber"], 2)
        with Image.open(ROOT / manifest["spritesheetPath"]) as sheet:
            self.assertEqual(sheet.size, (1536, 2288))
            self.assertEqual(sheet.mode, "RGBA")
            with Image.open(ROOT / "pet.png") as original:
                self.assertTrue(sheet.tobytes() == original.convert("RGBA").tobytes())
            for y, count in enumerate([7, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8]):
                for x in range(8):
                    tile = sheet.crop((192*x, 208*y, 192*(x+1), 208*(y+1)))
                    self.assertEqual(bool(tile.getbbox()), x < count, (x, y))

    def test_install_repeat_and_protect_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, CLAUDE_CONFIG_DIR=tmp + "/Claude Home",
                       CODEX_HOME=tmp + "/Codex Home")
            for key, args in [("CLAUDE_CONFIG_DIR", []), ("CODEX_HOME", ["--target", "codex"])]:
                cmd = [sys.executable, str(ROOT / "install.py"), *args]
                dest = Path(env[key]) / "pets/hormagaunt"
                for _ in range(2):
                    subprocess.run(cmd, env=env, cwd=tmp, check=True, capture_output=True)
                self.assertEqual(sorted(p.name for p in dest.iterdir()),
                                 ["pet.json", "spritesheet.webp"])
                for name in ("pet.json", "spritesheet.webp"):
                    self.assertTrue((dest / name).read_bytes() == (ROOT / name).read_bytes())
                custom = dest / "pet.json"
                custom.write_text("custom")
                result = subprocess.run(cmd, env=env, cwd=tmp, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(custom.read_text(), "custom")


if __name__ == "__main__":
    unittest.main()
