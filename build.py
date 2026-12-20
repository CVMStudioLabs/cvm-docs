"""Build from tracked sources only, keeping local files out of the public site."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

repo = Path(sys.argv[1]).resolve()
target = Path(__file__).resolve().parent/'site'
with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)/'source'
    root.mkdir()
    archive = Path(temp)/'source.tar'
    subprocess.run(['git', '-C', repo, 'archive', 'HEAD', '-o', archive], check=True)
    subprocess.run(['tar', '-xf', archive, '-C', root], check=True)
    subprocess.run(['sh', 'scripts/build-docs'], cwd=root, check=True)
    html = root/'doc/out/html'
    pages = ['index.html', 'md_docs*studio.html', 'md_docs*install.html', 'md_docs*vm.html']
    for page in pages:
        if not any(p.is_file() and p.stat().st_size for p in html.glob(page)):
            raise SystemExit('Missing documentation page ' + page)
    if any(p.is_symlink() for p in html.rglob('*')):
        raise SystemExit('Unexpected symbolic link in generated documentation')
    if target.exists():
        if not (target/'.cvm-site').is_file():
            raise SystemExit('Refusing to replace an unrelated site directory')
        shutil.rmtree(target)
    shutil.copytree(html, target)
    (target/'.cvm-site').touch()
    print('Generated', len(list(target.glob('*.html'))), 'pages')
