"""Report English sentences that the installed pack leaves untranslated (the honest remainder).

Usage: python l10n/residual.py --cache <sqlite>
Writes work/reports/residual.json: long English strings (5+ words) that are not object names and are not overridden
by dist/MCE2-RU-Localization.zip, grouped by the first key segment.
"""
import json
import re
import zipfile
from collections import Counter, defaultdict

import names as N
from classify import NAME_KEY
from common import DIST, WORK, dump_json
from sources import Sources

WORDS = re.compile(r"[A-Za-z][a-z']+")


def main():
    sources = Sources()
    names = N.Names(sources)
    done = set()
    with zipfile.ZipFile(DIST / 'MCE2-RU-Localization.zip') as z:
        for entry in z.namelist():
            if entry.endswith('/lang/en_us.json'):
                done.update(json.loads(z.read(entry).decode('utf-8')))
    groups = defaultdict(list)
    chars = Counter()
    for key, value in sources.en.items():
        if key in done or NAME_KEY.match(key) or names.is_name(value) or len(WORDS.findall(value)) < 5:
            continue
        ns, label = sources.origin[key]
        head = key.split('.')[0] if '.' in key else '(no dots)'
        groups[head].append((key, value, ns))
        chars[head] += len(value)
    report = {head: {'strings': len(items), 'chars': chars[head],
                     'mods': Counter(ns for _, _, ns in items).most_common(6),
                     'sample': [f'{k} = {v[:110]}' for k, v, _ in items[:4]]}
              for head, items in sorted(groups.items(), key=lambda kv: -chars[kv[0]])}
    dump_json(WORK / 'reports/residual.json', report)
    dump_json(WORK / 'reports/residual_keys.json', {k: v for items in groups.values() for k, v, _ in items}, indent=0)
    total = sum(len(v) for v in groups.values())
    print('untranslated long strings', total, 'chars', sum(chars.values()), 'of', len(sources.en), 'keys')
    for head, info in list(report.items())[:45]:
        print(f"{head:22} {info['strings']:5} {info['chars']:7}  {info['mods'][:4]}")
        print('      ', info['sample'][0][:150])


if __name__ == '__main__':
    main()
