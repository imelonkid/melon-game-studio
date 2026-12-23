"""Create a fresh project. No network, install, upload or global settings."""
import argparse
import json
import re
from pathlib import Path
from shutil import copyfile

SKILL = Path(__file__).resolve().parents[1]
CATALOG = json.loads((SKILL / 'assets/catalog.json').read_text())


def create(root, slug, engine, kitchen=False, godot_ai=False):
    if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', slug):
        raise ValueError('Use a lowercase kebab-case slug')
    if godot_ai and engine != 'godot':
        raise ValueError('Godot AI requires Godot')
    root.mkdir()
    def write(path, value):
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(value, dict):
            value = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
        file.write_text(value, encoding='utf-8')

    write('.gitignore', '.godot/\nnode_modules/\ndist/\ndist-vendor/\n.env*\n.DS_Store\n')
    write('docs/game.md', f'# {slug}\n\n引擎 {engine} · Godot AI {godot_ai} · 厨房适配 {kitchen}\n\n'
          '## 目标设备与选型理由\n\n## 核心操作、胜负与重开\n\n## 素材来源及授权\n\n## 实机验收记录\n')
    if engine == 'godot':
        write('project.godot', f'config_version=5\n[application]\nconfig/name="{slug}"\n'
              'run/main_scene="res://scenes/main.tscn"\n')
        write('scenes/main.tscn', '[gd_scene format=3]\n[node name="Main" type="Node2D"]\n'
              f'[node name="Title" type="Label" parent="."]\ntext = "{slug}"\n')
        for name in ('scripts', 'assets'):
            (root / name).mkdir()
    else:
        write('index.html', f'<!doctype html><meta charset="utf-8"><title>{slug}</title>'
              '<script type="module" src="./src/main.js"></script>\n')
        package = dict(name=slug, private=True, type='module',
                       scripts=dict(dev='vite', build='vite build'),
                       devDependencies={'vite': CATALOG['vite']['version']})
        entries = ['index.html']
        if kitchen:
            entries.append('embed.html')
        write('vite.config.js', "export default { base: './', publicDir: 'public', "
              + "build: { rollupOptions: { input: " + json.dumps(entries) + " } } }\n")
        if engine == 'three':
            package['dependencies'] = {'three': CATALOG['three']['version']}
        if kitchen:
            package['scripts']['build'] += ' && node -e "require(\'node:fs\').copyFileSync(\'exhibit.json\',\'dist/exhibit.json\')"'
        write('package.json', package)
        write('src/main.js', "import { createStage } from './stage.js'\ncreateStage().mount()\n")
        copyfile(SKILL / 'assets/stage.js', root / 'src/stage.js')
        copyfile(SKILL / f'assets/{engine}.js', root / 'src/render.js')
    if godot_ai:
        args = ['godot-ai==' + CATALOG['godot-ai']['version'], 'attach', '--disable-telemetry']
        entry = {'mcpServers':{'godot-ai':{'command':'uvx', 'args':args}}}
        write('.agents/mcp_config.json', entry)
        write('.mcp.json', entry)
        write('.codex/config.toml', '[mcp_servers.godot-ai]\ncommand = "uvx"\n'
              f'args = {json.dumps(args)}\nstartup_timeout_sec = 60\ntool_timeout_sec = 360\n')
        write('docs/godot-ai.md',
              '安装并核验下列编辑器插件，再在项目设置中启用。需要 uvx。\n\n' +
              json.dumps(CATALOG['godot-ai'], ensure_ascii=False, indent=2) + '\n')
    if kitchen:
        meta = dict(schemaVersion=1, id=slug, version='v0.1.0', title=slug,
                    cover='cover.webp', thumbnail='thumb.webp')
        write(f'public/{slug}/manifest.json', meta)
        card = dict(title=slug, subtitle='', summary='', specs=[], creatorNotes={})
        write('exhibit.json', dict(meta, mode='iframe', category='interactive',
              modes=['cover','interactive'], capabilities=[], entry='./embed.html',
              assetBaseUrl='./'+slug, cdnPrefix=f'works/{slug}/v0.1.0',
              i18n=dict(version=1, cn=card, en=card)))
        copyfile(SKILL / 'assets/bridge.mjs', root / 'bridge.mjs')
        write('embed.html', '<!doctype html><meta charset="utf-8">'
              '<script type="module" src="./embed.mjs"></script>\n')
        if engine == 'godot':
            write('embed.mjs', "// Connect the Godot Web export after engine startup.\n"
                  "export { connect } from './bridge.mjs'\n")
        else:
            write('embed.mjs', """import { connect } from './bridge.mjs'
import { createStage } from './src/stage.js'
const origin = import.meta.env.VITE_HOST_ORIGIN
if (!origin || new URL(origin).origin !== origin) throw new Error('Set VITE_HOST_ORIGIN')
connect(origin, createStage())
""")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slug')
    parser.add_argument('--engine', required=True, choices=['canvas','three','godot'])
    parser.add_argument('--kitchen', action='store_true')
    parser.add_argument('--godot-ai', action='store_true')
    args = parser.parse_args()
    create(Path(args.slug), args.slug, args.engine, args.kitchen, args.godot_ai)
