#!/usr/bin/env bash
# Download only openly licensed scene assets, outside the repository.
set -euo pipefail
project="${1:-$HOME/Documents/hbench-unity}"
python3 - "$project" <<'PY'
import hashlib, json, pathlib, subprocess, sys
from urllib.parse import quote, urlparse
root = pathlib.Path(sys.argv[1]).expanduser().resolve() / 'Assets' / 'Real'
repo = pathlib.Path.cwd().resolve()
if root == repo or repo in root.parents:
    raise SystemExit('Choose a Unity project outside the checkout; assets must not enter git.')
root.mkdir(parents=True, exist_ok=True)
manifest = []
def curl(url, path):
    subprocess.run(['curl', '--fail', '--location', '--retry', '4', '--silent', '--show-error', '-A', 'hbench asset fetch (research)', url, '-o', str(path)], check=True)
def api(asset):
    p = root / ('polyhaven-' + asset + '.json')
    curl('https://api.polyhaven.com/files/' + asset, p)
    return json.loads(p.read_text())
def fetch(entry, path, license):
    path.parent.mkdir(parents=True, exist_ok=True)
    def valid():
        return path.exists() and path.stat().st_size > 0 and (not entry.get('md5') or hashlib.md5(path.read_bytes()).hexdigest() == entry['md5'])
    if not valid():
        temp = path.with_suffix(path.suffix + '.part')
        curl(entry['url'], temp); temp.replace(path)
    if not valid(): raise RuntimeError('Checksum mismatch: ' + str(path))
    manifest.append(dict(path=str(path.relative_to(root)), url=entry['url'], license=license, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    print(path.relative_to(root), flush=True)
for name in ['small_wooden_table_01', 'wooden_bookshelf_worn', 'potted_plant_02', 'modern_arm_chair_01', 'side_table_01']:
    d = api(name); model = d['fbx']['1k']['fbx']; folder = root / 'Models' / name
    fetch(model, folder / (name + '.fbx'), 'CC0')
    for rel, entry in model.get('include', {}).items():
        # RealScene's material loader uses a flat directory beside the FBX.
        fetch(entry, folder / pathlib.Path(rel).name, 'CC0')
for asset, channel, filename in [('wood_floor','Diffuse','floor_diff'), ('wood_floor','nor_gl','floor_nor'), ('beige_wall_001','nor_gl','wall_nor')]:
    d = api(asset)[channel]['1k']; fmt = 'jpg' if 'jpg' in d else 'png'
    fetch(d[fmt], root / 'Textures' / (filename + '.' + fmt), 'CC0')
fetch(api('hotel_room')['hdri']['2k']['hdr'], root / 'HDRI' / 'room.hdr', 'CC0')
# Pin the Rocketbox revision, record source and preserve its MIT license.
rev = 'master'
meta = root / 'rocketbox-revision.json'
curl('https://api.github.com/repos/microsoft/Microsoft-Rocketbox/commits/master', meta)
rev = json.loads(meta.read_text())['sha']
base = 'https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/' + rev + '/'
prefix = 'Assets/Avatars/Adults/Female_Adult_01/'
for rel in ['Export/Female_Adult_01.fbx'] + ['Textures/' + n + '.tga' for n in ['f001_body_color','f001_body_normal','f001_head_color','f001_head_normal','f001_opacity_color']]:
    fetch({'url':base + quote(prefix + rel)}, root / 'Human' / pathlib.Path(rel).name, 'MIT')
fetch({'url':base + 'LICENSE.md'}, root / 'Human' / 'LICENSE.md', 'MIT')
(root / 'asset-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
print('Asset manifest:', root / 'asset-manifest.json')
PY
