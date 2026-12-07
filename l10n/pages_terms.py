"""Full variant, whole pages (the AE2 guide): do the pages call the mod's objects what the game calls them?

For every translated page it lists the mod's objects mentioned in the English page whose Russian name (the mod's own,
the one the game shows and the one an <ItemLink> tag renders) is missing from the Russian page.

    python l10n/pages_terms.py --cache <sqlite>      report + work/full/chunks/files/<id>.terms.json for pages to fix
"""
import json
import re
import sys
from collections import Counter

import full as F
import names as N
from common import WORK, dump_json
from names_check import stems
from sources import Sources

PREFIX_EN = re.compile(r'^ME ')
PREFIX_RU = re.compile(r'^(?:МЭ|Мэ)[ -]')
SKIP = {'chest', 'terminal', 'interface', 'cable', 'memory card', 'wrench', 'pattern', 'facade', 'storage', 'energy',
        'crafting', 'drive', 'network tool'}


def terms(sources, ns):
    table = {}
    for key, en in sources.en.items():
        if not re.match(rf'(?:item|block)\.{ns}\.[a-z0-9_]+$', key):
            continue
        ru = F.native(sources, key)
        if not F.native_ok(en, ru):
            continue
        name, name_ru = N.clean(en), N.clean(ru)
        short, short_ru = PREFIX_EN.sub('', name), PREFIX_RU.sub('', name_ru)
        name_ru = re.sub(r'^Мэ ', 'МЭ ', name_ru)
        for a, b in ((name, name_ru), (short, short_ru[:1].upper() + short_ru[1:])):
            if a.lower() not in SKIP and stems(b):
                table.setdefault(a.lower(), (a, b))
    return table


def plain(text):
    text = re.sub(r'\A---\n.*?\n---\n', '', text, flags=re.S)       # front matter
    text = re.sub(r'<[^>]*>', ' ', text)                              # tags
    text = re.sub(r'`[^`]*`', ' ', text)                              # code
    return re.sub(r'\]\([^)]*\)', '] ', text)                         # link targets


def main():
    sources = Sources()
    index = json.loads((WORK / 'full/chunks/files/index.json').read_text('utf-8'))
    tables = {}
    report, freq = {}, Counter()
    for uid, info in index.items():
        ns = info['path'].split('/')[1]
        if ns not in tables:
            tables[ns] = terms(sources, ns)
        table = tables[ns]
        if not table:
            continue
        en_path = WORK / 'full/chunks/files' / (uid + info['ext'])
        ru_path = WORK / 'full/out/files' / (uid + info['ext'])
        if not ru_path.exists():
            continue
        en = plain(en_path.read_text('utf-8')).lower()
        ru = plain(ru_path.read_text('utf-8')).lower().replace('ё', 'е')
        bad = {}
        for low in sorted(table, key=len, reverse=True):
            m = re.search(r'(?<![a-z])' + re.escape(low) + r'(?:e?s)?(?![a-z])', en)
            if not m:
                continue
            en = re.sub(r'(?<![a-z])' + re.escape(low) + r'(?:e?s)?(?![a-z])', ' ', en)
            name, name_ru = table[low]
            if not all(s in ru for s in stems(name_ru)):
                bad[name] = name_ru
                freq[f'{name} -> {name_ru}'] += 1
        target = WORK / 'full/chunks/files' / (uid + '.terms.json')
        if bad:
            report[uid] = {'path': info['path'], 'terms': bad}
            dump_json(target, bad)
        elif target.exists():
            target.unlink()
    print('pages', len(index), 'with other names', len(report), 'terms', sum(len(v['terms']) for v in report.values()))
    for name, n in freq.most_common(70):
        print(f'{n:4} {name}')
    dump_json(WORK / 'reports/full_pages_terms.json', report)


if __name__ == '__main__':
    main()
