"""Checks every plugin in this repository, and finds the versions to release.

    plugins.py check     fails, listing each problem, when a plugin's manifests,
                         files, skills or catalog entries don't line up
    plugins.py pending   prints "<plugin> <version>" for each plugin whose newest
                         changelog version has no tag yet; the Release workflow
                         tags those <plugin>/vX.Y.Z

A plugin is a folder at the root with .claude-plugin/plugin.json. Its version is
the newest "## vX.Y.Z" in its CHANGELOG.md, and 0.0.0 before the first. Run it
from the repository's root.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HARNESSES = ('.claude-plugin', '.cursor-plugin')
VERSION = re.compile(r'^## v(\d+\.\d+\.\d+)\s*$', re.M)
LINK = re.compile(r'\]\(([^)#\s]+)(?:#[^)]*)?\)')


def plugins(root):
    """Every plugin's name: the folders at the root that hold a Claude Code manifest."""
    return sorted(p.parent.parent.name for p in root.glob('*/.claude-plugin/plugin.json'))


def version(root, name):
    """A plugin's newest released version from its changelog, or 0.0.0."""
    found = VERSION.search((root / name / 'CHANGELOG.md').read_text())
    return found.group(1) if found else '0.0.0'


def front_matter(text):
    """A SKILL.md's front matter as a dict of its top-level keys."""
    if not text.startswith('---\n') or '\n---\n' not in text[4:]:
        return {}
    block = text[4:text.index('\n---\n', 4)]
    return dict(line.split(':', 1) for line in block.split('\n') if ':' in line and not line.startswith(' '))


def check(root):
    """Every problem in the repository's plugins and catalogs, as lines to print."""
    problems = []
    names = plugins(root)
    described = {}
    for name in names:
        folder = root / name
        for file in ('README.md', 'CHANGELOG.md', 'LICENSE', '.cursor-plugin/plugin.json'):
            if not (folder / file).is_file():
                problems.append(f'{name}: {file} is missing')
        if problems and problems[-1].startswith(name + ':'):
            continue
        manifests = [json.loads((folder / h / 'plugin.json').read_text()) for h in HARNESSES]
        for key, want in (('name', name), ('version', version(root, name)), ('license', 'MIT')):
            for harness, manifest in zip(HARNESSES, manifests):
                if manifest.get(key) != want:
                    problems.append(f'{name}: {harness}/plugin.json has {key} {manifest.get(key)!r}, not {want!r}')
        if manifests[0].get('description') != manifests[1].get('description'):
            problems.append(f'{name}: its two manifests describe it differently')
        described[name] = manifests[0].get('description')
        skills = sorted((folder / 'skills').glob('*/SKILL.md'))
        if not skills:
            problems.append(f'{name}: no skills/<name>/SKILL.md')
        for skill in skills:
            meta = front_matter(skill.read_text())
            if meta.get('name', '').strip() != skill.parent.name:
                problems.append(f'{skill.relative_to(root)}: front matter name must be {skill.parent.name!r}')
            if not meta.get('description', '').strip():
                problems.append(f'{skill.relative_to(root)}: front matter needs a description')
        for doc in [folder / 'README.md', *skills]:
            for target in LINK.findall(doc.read_text()):
                if '://' not in target and not target.startswith('<') and not (doc.parent / target).exists():
                    problems.append(f'{doc.relative_to(root)}: links to {target}, which is not there')
    for harness in HARNESSES:
        listed = {p['name']: p for p in json.loads((root / harness / 'marketplace.json').read_text())['plugins']}
        for name in sorted(set(names) ^ set(listed)):
            problems.append(f'{harness}/marketplace.json: {name} is {"missing" if name in names else "not a plugin here"}')
        for name in sorted(set(names) & set(listed)):
            if listed[name].get('source') != f'./{name}':
                problems.append(f'{harness}/marketplace.json: {name} needs source "./{name}"')
            if listed[name].get('description') != described.get(name):
                problems.append(f'{harness}/marketplace.json: {name} has a different description from its manifest')
    readme = (root / 'README.md').read_text()
    problems += [f'README.md: {name} is not in the table' for name in names if f'[`{name}`]({name}/)' not in readme]
    return problems


def pending(root):
    """The "<plugin> <version>" pairs whose tag doesn't exist yet."""
    tags = set(subprocess.run(['git', 'tag', '--list'], cwd=root, check=True, capture_output=True, text=True).stdout.split())
    pairs = [(name, 'v' + version(root, name)) for name in plugins(root)]
    return [f'{name} {v}' for name, v in pairs if v != 'v0.0.0' and f'{name}/{v}' not in tags]


if __name__ == '__main__':
    command = sys.argv[1] if len(sys.argv) > 1 else ''
    if command not in ('check', 'pending'):
        sys.exit(__doc__)
    lines = check(Path('.')) if command == 'check' else pending(Path('.'))
    print('\n'.join(lines), end='\n' if lines else '')
    sys.exit(1 if command == 'check' and lines else 0)
