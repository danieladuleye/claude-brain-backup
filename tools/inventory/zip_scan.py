"""List-only scan of every zip/unitypackage-like archive under the asset roots. Never extracts, never executes.
  py -3.14 -I zip_scan.py [--out DIR]
Flags: executables/installers/scripts (RISK), Lua/Luau scripts (SCRIPT: review before using in a game), path traversal names,
encrypted entries, zip bombs (ratio > 200x), unreadable archives. Writes DIR/zip_scan.csv and prints a summary.
"""
import argparse, csv, os, zipfile
from collections import Counter

ROOTS = ['C:/Users/Eriol/Documents/Assets', 'D:/Assets']
RISK = {'.exe', '.dll', '.msi', '.bat', '.cmd', '.ps1', '.vbs', '.scr', '.jar', '.com', '.lnk', '.sh', '.js', '.hta', '.apk', '.so', '.dylib', '.py'}
SCRIPT = {'.lua', '.luau', '.rbxm', '.rbxmx'}
SKIPDIR = {'.git', 'node_modules'}


def scan(p):
    r = {'path': p.replace('\\', '/'), 'mb': round(os.path.getsize(p) / 1e6, 1), 'entries': 0, 'risk': '', 'script': 0, 'notes': ''}
    try:
        z = zipfile.ZipFile(p); infos = z.infolist(); r['entries'] = len(infos); ext = Counter(); notes = []
        tot = sum(i.file_size for i in infos); comp = max(sum(i.compress_size for i in infos), 1)
        for i in infos:
            e = os.path.splitext(i.filename)[1].lower(); ext[e] += 1
            if i.filename.startswith(('/', '..')) or '/../' in i.filename.replace('\\', '/'):
                notes.append('path-traversal')
            if i.flag_bits & 1:
                notes.append('encrypted')
        r['risk'] = ';'.join(f'{e}x{n}' for e, n in ext.items() if e in RISK)
        r['script'] = sum(n for e, n in ext.items() if e in SCRIPT)
        if tot / comp > 200 and tot > 2e9:
            notes.append('bomb-ratio')
        r['notes'] = ';'.join(sorted(set(notes)))
        r['top'] = ' '.join(f'{e or "(none)"}:{n}' for e, n in ext.most_common(4))
    except Exception as ex:
        r['notes'] = f'unreadable:{type(ex).__name__}'; r['top'] = ''
    return r


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='.'); a = ap.parse_args(); rows = []
    for root in ROOTS:
        for dp, dn, fs in os.walk(root):
            dn[:] = [d for d in dn if d not in SKIPDIR]
            for f in fs:
                if f.lower().endswith(('.zip', '.unitypackage', '.rbxm_zip', '.vsix', '.nupkg', '.whl')):
                    rows.append(scan(os.path.join(dp, f)))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, 'zip_scan.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['path', 'mb', 'entries', 'risk', 'script', 'notes', 'top']); w.writeheader(); w.writerows(rows)
    flag = [r for r in rows if r['risk'] or r['notes']]
    print(f'archives {len(rows)}, with risk/notes {len(flag)}, with lua/rbxm {sum(1 for r in rows if r["script"])}')
    for r in flag[:25]:
        print(f" {r['mb']:>7} MB  {os.path.basename(r['path'])[:60]:60} risk={r['risk'] or '-'} notes={r['notes'] or '-'}")


if __name__ == '__main__':
    main()
