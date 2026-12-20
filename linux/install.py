#!/usr/bin/env python3
"""Stage selected user data only. Never change the running desktop."""

import argparse
import os
from pathlib import Path
from shutil import copyfile, copytree
from subprocess import run
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
DAY = HERE.parent / 'backgrounds/1-evening-flight.png'
NIGHT = HERE.parent / 'night/backgrounds/1-west-lake.jpg'


def prepare(stage, data, target):
    outputs = []
    if target in ('gnome', 'all'):
        pictures = Path('backgrounds/evening-flight')
        descriptor = Path('gnome-background-properties/evening-flight.xml')
        (stage / pictures).mkdir(parents=True)
        (stage / descriptor).parent.mkdir()
        xml = ET.parse(HERE / 'gnome/evening-flight.xml')
        for tag, image in [('filename', DAY), ('filename-dark', NIGHT)]:
            copyfile(image, stage / pictures / image.name)
            xml.find('wallpaper/' + tag).text = str(data / pictures / image.name)
        xml.write(stage / descriptor, encoding='utf-8', xml_declaration=True)
        outputs.extend([pictures, descriptor])

    if target in ('kde', 'all'):
        package = Path('wallpapers/EveningFlight')
        copytree(HERE / 'kde/EveningFlight', stage / package)
        for folder, image in [('images', DAY), ('images_dark', NIGHT)]:
            dest = stage / package / 'contents' / folder
            dest.mkdir(parents=True)
            copyfile(image, dest / ('3840x2160' + image.suffix))
        outputs.append(package)
        (stage / 'color-schemes').mkdir()
        for variant in ('Day', 'Night'):
            scheme = Path(f'color-schemes/EveningFlight{variant}.colors')
            copyfile(HERE / 'kde' / scheme, stage / scheme)
            outputs.append(scheme)

    if target in ('hyprland', 'all'):
        if any(c in str(data) for c in '#$\n\r'):
            raise SystemExit('Choose a data path without #, $, or line breaks for Hyprlock.')
        pack = Path('evening-flight/hyprland')
        copytree(HERE / 'hyprland', stage / pack)
        for variant, image in [('day', DAY), ('night', NIGHT)]:
            folder = pack / variant
            copyfile(image, stage / folder / image.name)
            lock = stage / folder / 'hyprlock.conf'
            text = lock.read_text(encoding='utf-8')
            lock.write_text(text.replace('@WALLPAPER@', str(data / folder / image.name)), encoding='utf-8')
        outputs.append(pack)
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', choices=['gnome', 'kde', 'hyprland', 'all'])
    target = parser.parse_args().target
    if os.geteuid() == 0:
        parser.error('Install as your desktop user, not root.')
    data = Path(os.getenv('XDG_DATA_HOME') or Path.home() / '.local/share')
    if not data.is_absolute():
        parser.error('Use an absolute XDG_DATA_HOME.')
    data.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix='.evening-flight-', dir=data) as tmp:
        stage = Path(tmp)
        outputs = prepare(stage, data, target)
        for item in outputs:
            dest = data / item
            if dest.exists() or dest.is_symlink():
                raise SystemExit(f'Already exists: {dest}. Move it aside first.')
        for item in outputs:
            (data / item).parent.mkdir(parents=True, exist_ok=True)
        for item in outputs:
            # GNU mv -n can report success even when a competing install won.
            run(['mv', '-Tn', '--', stage / item, data / item], check=True)
            if (stage / item).exists():
                raise SystemExit(f'Could not install {item}.')
            print(f'Installed {data / item}')


if __name__ == '__main__':
    main()
