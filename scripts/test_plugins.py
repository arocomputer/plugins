"""Tests for plugins.py, each against a small repository built in a temporary folder."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import plugins


def repository(root, changelog='# Changelog\n\n## Unreleased\n\nFirst.\n', version='0.0.0'):
    """One valid plugin, "note", with both catalogs and the README table."""
    manifest = {'name': 'note', 'version': version, 'description': 'Takes notes.', 'license': 'MIT'}
    files = {
        'README.md': '| [`note`](note/) | Takes notes. |\n',
        'note/README.md': '# Note\n',
        'note/CHANGELOG.md': changelog,
        'note/LICENSE': 'MIT\n',
        'note/skills/note/SKILL.md': '---\nname: note\ndescription: Takes notes.\n---\n\n# Note\n',
    }
    entry = {'plugins': [{'name': 'note', 'source': './note', 'description': 'Takes notes.'}]}
    for harness in plugins.HARNESSES:
        files[f'note/{harness}/plugin.json'] = json.dumps(manifest)
        files[f'{harness}/marketplace.json'] = json.dumps(entry)
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text)


class Plugins(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_a_complete_plugin_has_no_problems(self):
        repository(self.root)
        self.assertEqual(plugins.check(self.root), [])

    def test_a_manifest_behind_its_changelog_is_a_problem(self):
        repository(self.root, changelog='# Changelog\n\n## v1.2.0\n\nFirst.\n')
        self.assertTrue(any("version '0.0.0', not '1.2.0'" in p for p in plugins.check(self.root)))

    def test_a_skill_named_differently_from_its_folder_is_a_problem(self):
        repository(self.root)
        skill = self.root / 'note/skills/note/SKILL.md'
        skill.write_text(skill.read_text().replace('name: note', 'name: notes'))
        self.assertTrue(any("front matter name must be 'note'" in p for p in plugins.check(self.root)))

    def test_a_plugin_missing_from_a_catalog_is_a_problem(self):
        repository(self.root)
        (self.root / '.cursor-plugin/marketplace.json').write_text('{"plugins": []}')
        self.assertIn('.cursor-plugin/marketplace.json: note is missing', plugins.check(self.root))

    def test_a_broken_relative_link_is_a_problem(self):
        repository(self.root)
        (self.root / 'note/README.md').write_text('See [the guide](docs/guide.md).\n')
        self.assertTrue(any('links to docs/guide.md' in p for p in plugins.check(self.root)))

    def test_only_an_untagged_version_is_pending(self):
        repository(self.root, changelog='# Changelog\n\n## v1.0.0\n\nFirst.\n', version='1.0.0')
        git = lambda *args: subprocess.run(['git', *args], cwd=self.root, check=True, capture_output=True)
        git('init', '-q')
        self.assertEqual(plugins.pending(self.root), ['note v1.0.0'])
        git('-c', 'user.name=t', '-c', 'user.email=t@example.org', '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null', 'commit', '-q', '--allow-empty', '-m', 'x')
        git('tag', 'note/v1.0.0')
        self.assertEqual(plugins.pending(self.root), [])


if __name__ == '__main__':
    unittest.main()
