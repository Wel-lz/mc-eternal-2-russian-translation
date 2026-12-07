"""Find translated units where a multi-word object name of the source is missing from the Russian text.

The translator hint list is case-sensitive, so names written in lower case in the source ("cloud chest") can slip
into Russian. This audit matches names without regard to case and writes work/reports/audit_names.json.

Usage: python l10n/audit_names.py --cache <sqlite> [--chunks N]
"""
import json
import re
import sys
from collections import Counter, defaultdict

import names as N
from common import WORK, dump_json
from sources import Sources
from validate import CODES

WORD = re.compile(r"[A-Za-z][A-Za-z'’-]*")
STOP = {'the end', 'right click', 'left click', 'right clicking', 'left clicking', 'shift right', 'at all', 'the one',
        'the other', 'no one', 'the more', 'the first', 'the last', 'as well', 'in the', 'on the', 'the world',
        'the player', 'the game', 'the book', 'this book', 'the void', 'the sun', 'the moon', 'the wild', 'the dark',
        'the deep', 'the beginning', 'the past', 'the future', 'hot air', 'fresh air', 'the sky', 'the ground'}


# Attribute words used in running text are explanations, not labels: "increases attack speed" is translated.
STAT = re.compile(r"(?i)\b(?:speed|power|damage|regen(?:eration)?|toughness|chance|range|reach|capacity|efficiency|"
                  r"duration|cooldown|level|levels|effect|effects|strength|bonus|rate|cost|time|size|limit|protection)$")
LABEL = re.compile(r':$')
EFFECTS = {'fire resistance', 'jump boost', 'night vision', 'water breathing', 'slow falling', 'mining fatigue'}
CHUNK_CHARS = 22000


def main():
    sources = Sources()
    canon = {}
    for name in N.build(sources):
        words = WORD.findall(name)
        key = ' '.join(w.lower() for w in words)
        if len(words) < 2 or len(name) < 8 or LABEL.search(name) or (STAT.search(name) and key not in EFFECTS):
            continue
        if key == 'knockback resistance':
            continue
        canon.setdefault(key, name)
    for s in STOP:
        canon.pop(s, None)
    longest = max(len(k.split()) for k in canon)
    report = defaultdict(list)
    stats = Counter()
    for cls_dir in sorted((WORK / 'chunks').iterdir()):
        if not cls_dir.is_dir() or cls_dir.name == 'files':
            continue
        for chunk_path in sorted(cls_dir.glob('*.json')):
            out_path = WORK / 'out' / cls_dir.name / chunk_path.name
            if not out_path.exists():
                continue
            try:
                out = json.loads(out_path.read_text('utf-8'))
            except ValueError:
                continue                # a translator is still writing this file
            for unit in json.loads(chunk_path.read_text('utf-8')):
                ru = out.get(unit['id'])
                if not isinstance(ru, str) or ru == unit['en']:
                    continue
                words = [w.lower() for w in WORD.findall(CODES.sub(' ', unit['en']))]
                flat_ru = ' '.join(w.lower() for w in WORD.findall(CODES.sub(' ', ru)))
                missing, i = [], 0
                while i < len(words):
                    for n in range(min(longest, len(words) - i), 1, -1):
                        key = ' '.join(words[i:i + n])
                        if key in canon:
                            bare = key[4:] if key.startswith('the ') else key
                            if bare not in flat_ru and canon[key] not in missing:
                                missing.append(canon[key])
                            i += n - 1
                            break
                    i += 1
                stats['units:' + cls_dir.name] += 1
                if missing:
                    stats['flagged:' + cls_dir.name] += 1
                    report[cls_dir.name].append({'id': unit['id'], 'chunk': chunk_path.name, 'en': unit['en'], 'ru': ru,
                                                 'names': missing, 'ctx': unit['ctx']})
    dump_json(WORK / 'reports/audit_names.json', report)
    if '--chunks' in sys.argv:
        tag = sys.argv[sys.argv.index('--chunks') + 1]
        only = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
        done = set()
        for path in (WORK / 'chunks/fix').glob('*.json'):
            done.update(u['en'] for u in json.loads(path.read_text('utf-8')))
        todo, seen = [], set()
        for cls, items in report.items():
            if cls == 'fix' or (only and cls not in only):
                continue
            for it in items:
                if it['en'] not in done and it['en'] not in seen:
                    seen.add(it['en'])
                    todo.append({'id': f'fix{tag}_{len(todo):05}', 'en': it['en'], 'ru': it['ru'], 'ctx': it['ctx'],
                                 'keep': it['names']})
        chunk, size, n = [], 0, 0
        for unit in todo + [None]:
            cost = len(unit['en']) + len(unit['ru']) + 60 if unit else 0
            if chunk and (unit is None or size + cost > CHUNK_CHARS):
                dump_json(WORK / f'chunks/fix/fix_{tag}_{n:03}.json', chunk)
                n, chunk, size = n + 1, [], 0
            if unit:
                chunk.append(unit)
                size += cost
        print('fix units', len(todo), 'chunks', n)
    print(dict(stats))
    top = Counter(n for items in report.values() for it in items for n in it['names'])
    print(top.most_common(60))


if __name__ == '__main__':
    main()
