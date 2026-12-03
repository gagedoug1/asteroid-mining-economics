"""Limited local publication checks, not a full security/scientific audit."""
import argparse
import ast
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ('app.py', 'asteroid_main_driver.py', 'research_updates.py',
           'research_controls.py', 'presentation.py')


def hashes():
    return {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in SOURCES}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--update-manifest', action='store_true',
        help='Intentionally replace hashes after reviewing source changes')
    args = parser.parse_args()
    manifest = ROOT / 'SOURCE_MANIFEST.json'
    if args.update_manifest:
        manifest.write_text(json.dumps({'algorithm': 'sha256', 'application_files': hashes()}, indent=2) + '\n')
        print('Updated source manifest; review the diff before committing.')
    errors = []
    if not manifest.exists():
        errors.append('SOURCE_MANIFEST.json is missing')
    elif json.loads(manifest.read_text())['application_files'] != hashes():
        errors.append('Application source differs from the manifest; review before updating it')
    for name in SOURCES:
        try:
            ast.parse((ROOT / name).read_text(), filename=name)
        except SyntaxError as error:
            errors.append(f'{name}: syntax error on line {error.lineno}')
    # Local file links only; external links, anchors and service availability are not checked.
    for doc in [ROOT / 'README.md', *sorted((ROOT / 'docs').glob('*.md'))]:
        for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)\)', doc.read_text()):
            target = target.split('#', 1)[0]
            if not target or '://' in target or target.startswith('mailto:'):
                continue
            if not (doc.parent / target).resolve().exists():
                errors.append(f'{doc.relative_to(ROOT)}: missing local link {target}')
    patterns = (re.compile(r'sk-[A-Za-z0-9_-]{24,}'),
                re.compile(r'gh[pousr]_[A-Za-z0-9]{24,}'),
                re.compile(r'github_pat_[A-Za-z0-9_]{24,}'),
                re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'))
    public = [ROOT / name for name in SOURCES]
    public += [ROOT / 'README.md', ROOT / '.env.example']
    for folder in ('docs', 'scripts', 'tests', 'examples', 'data', '.github'):
        public += [p for p in (ROOT / folder).rglob('*') if p.is_file() and p.suffix in
                   ('.py', '.md', '.txt', '.json', '.csv', '.yml', '.yaml', '.toml')]
    for path in public:
        if any(pattern.search(path.read_text()) for pattern in patterns):
            errors.append(f'{path.relative_to(ROOT)}: possible credential; inspect privately (value not printed)')
    for name in ('README.md', '.gitignore', '.env.example', 'requirements-reviewed.txt', 'CITATION.cff'):
        if not (ROOT / name).is_file():
            errors.append(f'Missing release file: {name}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print('Source hashes/syntax, local documentation links and basic credential patterns: OK')
    print('Still review staged files/history, licensing, external sources and model limitations manually.')


if __name__ == '__main__':
    main()
