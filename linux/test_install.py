"""Run with python3 linux/test_install.py as a regular user on Linux."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


class InstallTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.data = self.home / 'data & themes'

    def install(self):
        return subprocess.run(
            [sys.executable, ROOT / 'linux/install.py', 'all'],
            cwd=self.home,
            env=dict(os.environ, HOME=str(self.home), XDG_DATA_HOME=str(self.data)),
            capture_output=True, text=True,
        )

    def test_paired_assets(self):
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        xml = ET.parse(self.data / 'gnome-background-properties/evening-flight.xml')
        plasma = self.data / 'wallpapers/EveningFlight/contents'
        for phase, tag, folder, original in [
            ('day', 'filename', 'images', ROOT / 'backgrounds/1-evening-flight.png'),
            ('night', 'filename-dark', 'images_dark', ROOT / 'night/backgrounds/1-west-lake.jpg'),
        ]:
            lock = self.data / 'evening-flight/hyprland' / phase
            self.assertIn(f'path = {lock / original.name}', (lock / 'hyprlock.conf').read_text())
            gnome = Path(xml.findtext('wallpaper/' + tag))
            self.assertEqual(gnome, self.data / 'backgrounds/evening-flight' / original.name)
            source = original.read_bytes()
            for asset in [gnome, plasma / folder / ('3840x2160' + original.suffix), lock / original.name]:
                self.assertEqual(asset.read_bytes(), source, asset)
        self.assertFalse((self.home / '.config').exists())

    def test_last_target_collision_leaves_all_others_uninstalled(self):
        link = self.data / 'evening-flight/hyprland'
        link.parent.mkdir(parents=True)
        link.symlink_to(self.home / 'missing')
        result = self.install()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Already exists', result.stderr)
        self.assertTrue(link.is_symlink())
        self.assertEqual(list(self.data.iterdir()), [link.parent])


if __name__ == '__main__':
    unittest.main()
