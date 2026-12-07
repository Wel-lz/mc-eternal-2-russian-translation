"""Build the localisation: a resource pack (dist/pack + zip) and the minimal instance overrides (dist/overrides).

Usage: python l10n/build.py --cache <sqlite>
"""
import hashlib
import json
import re
import shutil
import zipfile
from collections import Counter

import tm
from classify import NAME_KEY
from common import DIST, WORK, dump_json
from processors import run_all
from sources import Sources

PACK_NAME = 'MCE2-RU-Localization.zip'
WITHER_HEART_KEY = 'item.kubejs.mobdrop_endermanheart_beating'


def snbt_shape(text):
    """SNBT with every quoted string blanked out: must be identical before and after patching."""
    return re.sub(r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*\'''', '""', text)


def write(out, pack_name, pack_sub, overrides_sub, manifest_name, lang_file, description, extra=None):
    """Write the resource pack (folder and zip), the instance overrides and the manifest of one variant."""
    for sub in (pack_sub, overrides_sub):
        shutil.rmtree(DIST / sub, ignore_errors=True)
    pack = DIST / pack_sub
    pack.mkdir(parents=True)
    dump_json(pack / 'pack.mcmeta', {'pack': {'pack_format': 15, 'description': description}})
    for ns, entries in sorted(out.lang.items()):
        dump_json(pack / 'assets' / ns / f'lang/{lang_file}.json', dict(sorted(entries.items())))
    for path, data in out.pack_files.items():
        target = pack / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    for path, data in out.overrides.items():
        target = DIST / overrides_sub / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    zip_path = DIST / pack_name
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for file in sorted(pack.rglob('*')):
            if file.is_file():              # fixed timestamps: the same content always gives the same archive
                info = zipfile.ZipInfo(file.relative_to(pack).as_posix(), date_time=(2020, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, file.read_bytes())
    with zipfile.ZipFile(zip_path) as z:
        assert z.testzip() is None
        assert 'pack.mcmeta' in z.namelist()
        for n in z.namelist():
            if n.endswith('.json') or n.endswith('.mcmeta'):
                json.loads(z.read(n).decode('utf-8'))
    sha = lambda b: hashlib.sha256(b).hexdigest()
    manifest = {
        'resource_pack': {'file': pack_name, 'sha256': sha(zip_path.read_bytes())},
        'overrides': {path: sha(data) for path, data in sorted(out.overrides.items())},
    }
    manifest['language'] = lang_file
    manifest.update(extra or {})
    dump_json(DIST / manifest_name, manifest)
    return manifest


def main():
    sources = Sources()
    table = tm.load()
    missing = Counter()

    def tr(src, cls, ctx='', native=None, ref=None):
        ru = table.get(src)
        if ru is None:
            missing[cls] += 1
        return ru

    out, names = run_all(sources, tr)
    problems = []
    kept = Counter()
    for ns, entries in out.lang.items():
        for key, ru in entries.items():
            if key.startswith('mce2_adv.'):
                continue
            en = sources.en.get(key)
            if en is None:
                problems.append(f'unknown key {key}')
                continue
            if NAME_KEY.match(key) and not re.match(r'^(?:skill|perk|refinement|title)\.', key):
                problems.append(f'object name would be overridden: {key}')
            if tm.tokens(en) != tm.tokens(ru):
                problems.append(f'format tokens differ: {key}')
            for name in names.find(en):
                kept['names_total'] += 1
                if name.casefold() in ru.casefold():
                    kept['names_kept'] += 1
                else:
                    kept['names_lost'] += 1
                    out.report['name_not_kept'].append(f'{key}: {name}')
    flat = {k: v for entries in out.lang.values() for k, v in entries.items()}
    if WITHER_HEART_KEY in flat:
        problems.append('Wither Heart item name is overridden')
    wither = {k: v for k, v in sources.en.items() if 'wither heart' in v.lower() and k != WITHER_HEART_KEY and not k.startswith('entity.')}
    wither_report = {k: {'en': v, 'ru': flat.get(k)} for k, v in wither.items()}
    for k, pair in wither_report.items():
        if pair['ru'] is not None and 'Wither Heart' not in pair['ru']:
            problems.append(f'Wither Heart name lost in {k}')
    for path, data in out.overrides.items():
        if path.endswith('.json'):
            json.loads(data.decode('utf-8'))
        elif path.endswith('.snbt'):
            original = sources.file('config/ftbquests', path[len('config/ftbquests/'):]).decode('utf-8')
            if snbt_shape(original) != snbt_shape(data.decode('utf-8')):
                problems.append(f'SNBT structure changed: {path}')

    write(out, PACK_NAME, 'pack', 'overrides', 'manifest.json', 'en_us',
          'MC Eternal 2: выборочная русская локализация поверх en_us')
    report = {
        'lang_entries': sum(len(v) for v in out.lang.values()),
        'lang_namespaces': len(out.lang),
        'pack_files': len(out.pack_files),
        'overrides': len(out.overrides),
        'counts': dict(out.count),
        'untranslated_by_class': dict(missing),
        'names': dict(kept),
        'problems': problems,
        'wither_heart': wither_report,
        'reports': {k: v for k, v in out.report.items()},
    }
    dump_json(WORK / 'reports/build.json', report)
    print({k: v for k, v in report.items() if k not in ('reports', 'wither_heart', 'problems', 'counts')})
    print('reports', {k: len(v) for k, v in out.report.items()})
    print('problems', len(problems), problems[:12])


if __name__ == '__main__':
    main()
