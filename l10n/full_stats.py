"""Measure what a full Russian localisation (game language ru_ru, Russian names and interface) would still need.

Usage: python l10n/full_stats.py --cache <sqlite>
Writes work/reports/full_stats.json and prints a summary.

Every effective English language key of the pack is put into one group:
  vanilla  Minecraft itself (Mojang ships ru_ru)
  name     display names of items, blocks, entities, effects, enchantments, titles... (kept English today)
  scope    quests, advancements, skills, guides, explanations (the selective localisation)
  ui       everything else: interface, settings, messages, short labels
and gets one status:
  pack     already translated by dist/MCE2-RU-Localization.zip
  native   the mod ships its own ru_ru text for the key
  todo     no Russian text exists anywhere
"""
import json
import re
import zipfile
from collections import Counter, defaultdict

import names as N
from classify import NAME_KEY, classify
from common import DIST, WORK, dump_json
from sources import Sources

CYR = re.compile('[А-Яа-яЁё]')
LATIN = re.compile('[A-Za-z]{2}')
WORD = re.compile(r"[A-Za-z][A-Za-z'’-]+")
BOOK_DIR = re.compile(r'(?:assets|data)/([^/]+)/patchouli_books/([^/]+)/(en_us|ru_ru)/')


def main():
    sources = Sources()
    names = N.Names(sources)
    pack = {}
    with zipfile.ZipFile(DIST / 'MCE2-RU-Localization.zip') as z:
        for entry in z.namelist():
            if entry.endswith('/lang/en_us.json'):
                pack.update(json.loads(z.read(entry).decode('utf-8')))

    cells = defaultdict(lambda: {'keys': 0, 'chars': 0, 'values': set()})
    per_ns = defaultdict(Counter)
    todo_heads = defaultdict(Counter)
    name_ru = {}                      # English display name -> True when some key with this name has a native Russian name
    skipped = 0
    for key, value in sources.en.items():
        if not LATIN.search(value):
            skipped += 1
            continue
        ns, label = sources.origin[key]
        native = bool(CYR.search(sources.ru.get(key, '')))
        is_name = bool(NAME_KEY.match(key)) or names.is_name(value)
        in_pack = bool(CYR.search(pack.get(key, '')))
        if label == 'vanilla':
            group = 'vanilla'
        elif is_name and not in_pack:
            group = 'name'
        elif in_pack or classify(key, value):      # quest texts live under ftbquests.* keys: the pack decides, not the key
            group = 'scope'
        else:
            group = 'ui_long' if len(WORD.findall(value)) >= 5 else 'ui_short'
        status = 'pack' if in_pack else 'native' if native else 'todo'
        cell = cells[group, status]
        cell['keys'] += 1
        cell['chars'] += len(value)
        cell['values'].add(value)
        if label != 'vanilla':
            per_ns[ns]['keys'] += 1
            per_ns[ns][status] += 1
            if status == 'todo':
                todo_heads[group][key.split('.')[0]] += 1
        if NAME_KEY.match(key) and N.NAME_TYPES.match(key):
            name = N.clean(value)
            name_ru[name] = name_ru.get(name, False) or native

    # English names inside the texts that are already translated: each of them needs a Russian name and a case form.
    mention_keys = mentions = 0
    mentioned = Counter()
    for key in pack:
        en = sources.en.get(key)
        if not en:
            continue
        found = names.find(en)
        if found:
            mention_keys += 1
            mentions += len(found)
            mentioned.update(found)
    with_ru = sum(1 for n in mentioned if name_ru.get(n))

    books = defaultdict(set)
    for (path,) in sources.db.execute("select distinct path from names where path like '%/patchouli_books/%'"):
        m = BOOK_DIR.match(path)
        if m:
            books[m[1], m[2]].add(m[3])

    buckets = Counter()
    for ns, c in per_ns.items():
        share = (c['native'] + c['pack']) / c['keys']
        buckets['no Russian at all' if not c['native'] and not c['pack'] else
                'below 50%' if share < 0.5 else 'from 50% to 95%' if share < 0.95 else '95% and more'] += 1

    table = {f'{g}/{s}': {'keys': c['keys'], 'chars': c['chars'], 'unique': len(c['values'])}
             for (g, s), c in sorted(cells.items())}
    todo_unique = {g: len(set().union(*(c['values'] for (gg, s), c in cells.items() if gg == g and s == 'todo')) or set())
                   for g in ('name', 'scope', 'ui_short', 'ui_long')}
    report = {
        'keys_total': len(sources.en), 'keys_without_text': skipped,
        'table': table, 'todo_unique_values': todo_unique,
        'todo_top_prefixes': {g: c.most_common(25) for g, c in todo_heads.items()},
        'namespaces': {'total': len(per_ns), 'coverage': dict(buckets)},
        'namespaces_largest_todo': sorted(((ns, c['todo'], c['keys']) for ns, c in per_ns.items()), key=lambda t: -t[1])[:40],
        'names_in_translated_text': {'keys_with_names': mention_keys, 'mentions': mentions, 'distinct_names': len(mentioned),
                                     'distinct_with_native_russian_name': with_ru,
                                     'most_frequent': mentioned.most_common(40)},
        'display_names': {'distinct': len(name_ru), 'with_native_russian_name': sum(name_ru.values())},
        'patchouli_books': {'total': len(books), 'with_native_ru_ru_folder': sum('ru_ru' in v for v in books.values())},
    }
    dump_json(WORK / 'reports/full_stats.json', report)
    print('keys', len(sources.en), 'without text', skipped)
    for name, c in table.items():
        print(f"{name:18} keys {c['keys']:6}  unique {c['unique']:6}  chars {c['chars']:8}")
    print('todo unique values', todo_unique)
    for key in ('namespaces', 'names_in_translated_text', 'display_names', 'patchouli_books'):
        print(key, json.dumps({k: v for k, v in report[key].items() if k != 'most_frequent'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
