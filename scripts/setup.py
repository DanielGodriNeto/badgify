"""One-time setup: pip deps + OFL fonts + resvg into a tools folder.
   python setup.py <tools_dir>     then:  set BADGIFY_FONTS=<tools_dir>/fonts  BADGIFY_RESVG=<tools_dir>/resvg[.exe]
Downloads (ask the user before running): Poppins + JetBrains Mono (OFL) and resvg release. Check URLs still resolve."""
import io, os, platform, subprocess, sys, urllib.request, zipfile

FONTS = {
    'Poppins-ExtraBold.ttf': 'https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-ExtraBold.ttf',
    'Poppins-Bold.ttf': 'https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-Bold.ttf',
    'Poppins-SemiBold.ttf': 'https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-SemiBold.ttf',
    'JetBrainsMono-Bold.ttf': 'https://github.com/JetBrains/JetBrainsMono/raw/master/fonts/ttf/JetBrainsMono-Bold.ttf',
    'JetBrainsMono-ExtraBold.ttf': 'https://github.com/JetBrains/JetBrainsMono/raw/master/fonts/ttf/JetBrainsMono-ExtraBold.ttf'}
RESVG = {'Windows': 'resvg-win64.zip', 'Linux': 'resvg-linux-x86_64.tar.gz', 'Darwin': 'resvg-macos-x86_64.zip'}


def main(root):
    subprocess.run([sys.executable, '-m', 'pip', 'install', 'fonttools', 'uharfbuzz', 'shapely', 'pillow', 'playwright'], check=True)
    os.makedirs(os.path.join(root, 'fonts'), exist_ok=True)
    for n, u in FONTS.items():
        urllib.request.urlretrieve(u, os.path.join(root, 'fonts', n))
    asset = RESVG.get(platform.system())
    url = f'https://github.com/linebender/resvg/releases/latest/download/{asset}'
    if asset.endswith('.zip'):
        zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url).read())).extractall(root)
    else:
        print('Linux: download and extract', url, 'manually')
    print('Done. Set BADGIFY_FONTS and BADGIFY_RESVG as in the docstring.')


if __name__ == '__main__':
    main(sys.argv[1])
