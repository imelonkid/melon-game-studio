import json
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/melon-game-init/scripts/init.py'


class Projects(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)

    def build(self, slug, *args, ok=True):
        p = subprocess.run([sys.executable, SCRIPT, slug, '--engine', *args],
                           cwd=self.base, capture_output=True, text=True)
        self.assertEqual(p.returncode == 0, ok, p.stderr)
        return self.base / slug

    def test_standalone(self):
        for engine in ['canvas', 'three', 'godot']:
            root = self.build(engine, engine)
            self.assertTrue((root / ('project.godot' if engine == 'godot' else 'index.html')).exists())
            for name in ('.codex', '.agents', '.mcp.json', 'exhibit.json', 'embed.html'):
                self.assertFalse((root / name).exists())

    def test_no_overwrite(self):
        root = self.build('game', 'canvas')
        (root / 'index.html').write_text('mine')
        self.build('game', 'three', ok=False)
        self.assertEqual((root / 'index.html').read_text(), 'mine')
        self.build('bad', 'three', '--godot-ai', ok=False)
        self.assertFalse((self.base / 'bad').exists())
        self.build('../bad', 'canvas', ok=False)

    def test_mcp(self):
        root = self.build('game', 'godot', '--godot-ai')
        codex = tomllib.loads((root / '.codex/config.toml').read_text())['mcp_servers']['godot-ai']
        for name in ['.mcp.json', '.agents/mcp_config.json']:
            entry = json.loads((root / name).read_text())['mcpServers']['godot-ai']
            self.assertEqual(entry, {k:codex[k] for k in ['command','args']})
        self.assertFalse((root / 'embed.html').exists())

    def test_embed(self):
        for engine in ['three','godot','canvas']:
            root = self.build(engine, engine, '--kitchen')
            card = json.loads((root / 'exhibit.json').read_text())
            self.assertTrue((root / card['entry']).exists())
            media = json.loads((root / 'public' / card['assetBaseUrl'] / 'manifest.json').read_text())
            for key in ['id','version','cover','thumbnail']:
                self.assertEqual(card[key], media[key])
            self.assertEqual(card['i18n']['cn'].keys(),card['i18n']['en'].keys())
            self.assertFalse((root / '.mcp.json').exists())
