"""Collect every string that still needs translation and write translator chunks.

Usage: python l10n/extract.py --cache <sqlite> [--chunks]
"""
import json
import re
import sys
from collections import Counter, defaultdict

from common import WORK, dump_json
from processors import run_all
from sources import Sources
from tm import Recorder

CHUNK_CHARS = 24000


def main():
    sources = Sources()
    rec = Recorder()
    out, names = run_all(sources, rec)
    units = list(rec.units.values())
    native = {u['src']: u['native'] for u in units if 'native' in u}
    todo = [u for u in units if 'native' not in u]
    by = defaultdict(list)
    for u in todo:
        by[u['cls']].append(u)
    print('counts', dict(out.count))
    print('reports', {k: len(v) for k, v in out.report.items()})
    print('tm hits', rec.hits, 'misses', rec.misses, 'native reuse', len(native), sum(map(len, native)))
    for cls, items in by.items():
        print(f'{cls:8} units={len(items):6} chars={sum(len(u["src"]) for u in items)}')
    dump_json(WORK / 'reports/extract.json', {'counts': out.count, 'reports': out.report})
    if '--chunks' not in sys.argv:
        return
    rnd = sys.argv[sys.argv.index('--round') + 1] if '--round' in sys.argv else '1'
    only = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
    tag = '' if rnd == '1' else f'r{rnd}_'
    files = {}
    file_dir = WORK / 'chunks/files'
    if (file_dir / 'index.json').exists():
        files = json.loads((file_dir / 'index.json').read_text('utf-8'))
    known = {v['path'] for v in files.values()}
    for cls in ('guide', 'booktxt'):
        if only and cls not in only:
            continue
        for u in sorted(by.pop(cls, []), key=lambda u: u['ctx']):
            if u['ctx'] in known:
                continue
            uid = f'f{len(files):04}'
            ext = '.md' if u['ctx'].endswith('.md') else '.txt'
            files[uid] = {'path': u['ctx'], 'ext': ext, 'chars': len(u['src'])}
            file_dir.mkdir(parents=True, exist_ok=True)
            (file_dir / (uid + ext)).write_bytes(u['src'].encode('utf-8'))
            if '/lang/bestiary/' in u['ctx']:
                # Ice and Fire draws these pages line by line without wrapping; the mod's own Russian page is the
                # layout reference for the translator and for check_file.py.
                ref = sources.db.execute('select data from blobs where path=?',
                                         (u['ctx'].replace('/en_us_', '/ru_ru_'),)).fetchone()
                if ref:
                    (file_dir / (uid + '.ref.txt')).write_bytes(ref[0])
                    files[uid]['layout'] = 'bestiary'
    if files:
        dump_json(file_dir / 'index.json', files)
        print('file units', len(files), sum(v['chars'] for v in files.values()))
    for cls in ('guide', 'booktxt'):
        by.pop(cls, None)
    if only:
        by = {k: v for k, v in by.items() if k in only}
    if native:
        target = WORK / 'tm/10_native.json'
        merged = json.loads(target.read_text('utf-8')) if target.exists() else {}
        merged.update(native)
        dump_json(target, merged)
    index = {}
    for cls, items in by.items():
        chunk, size, n = [], 0, 0
        def flush():
            nonlocal chunk, size, n
            if chunk:
                target = WORK / f'chunks/{cls}/{cls}_{tag}{n:03}.json'
                if target.exists():
                    raise SystemExit(f'{target.name} already exists: use a new --round')
                dump_json(target, chunk)
                n += 1
                chunk, size = [], 0
        items.sort(key=lambda u: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', u['ctx'])])
        for i, u in enumerate(items):
            uid = f'{cls}{tag}{i:05}'
            index[uid] = u['src']
            entry = {'id': uid, 'en': u['src'], 'ctx': u['ctx'][-90:]}
            keep = names.find(u['src'])
            if keep:
                entry['keep'] = keep
            if 'ref' in u:
                entry['ref'] = u['ref']
            cost = len(u['src']) + len(u.get('ref', '')) // 2 + 40
            if size + cost > CHUNK_CHARS:
                flush()
            chunk.append(entry)
            size += cost
        flush()
        print(cls, 'chunks', n)
    dump_json(WORK / f'chunks/index_{rnd}.json', index, indent=0)


if __name__ == '__main__':
    main()
