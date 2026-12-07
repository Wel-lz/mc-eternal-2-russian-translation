"""Full variant: do the texts call the objects what the game itself calls them?

The game shows the names from the mods' own Russian files (and vanilla). A text that mentions «ифрит» while the mob
is «Всполох» in the game reads as a different thing. This tool walks every text of the full build, finds the English
names of objects that have a Russian name of their own and reports the texts where that Russian name is not used.

    python l10n/names_check.py --cache <sqlite>                 report -> work/reports/full_names_check.json
    python l10n/names_check.py --cache <sqlite> --chunks 2      also write review chunks work/full/chunks/fix/fix_r2_*
"""
import json
import re
import sys
from collections import Counter, defaultdict

import full as F
import names as N
import tm
from common import WORK, dump_json

WORDS = re.compile(r"[A-Za-z][\w'’-]*")
RU_WORD = re.compile(r'[а-яё]+')
# Single words are checked only for these vanilla names: the ones whose official Russian is easy to get wrong.
SINGLE = {'villager', 'wither', 'blaze', 'enderman', 'creeper', 'piglin', 'hoglin', 'zoglin', 'evoker', 'vindicator',
          'pillager', 'ravager', 'illusioner', 'shulker', 'endermite', 'silverfish', 'strider', 'spawner', 'dispenser',
          'dropper', 'netherrack', 'glowstone', 'elytra', 'composter', 'grindstone', 'stonecutter', 'lectern',
          'cauldron', 'campfire', 'smoker', 'netherite', 'prismarine', 'purpur', 'lodestone', 'axolotl', 'sniffer',
          'endermen', 'villagers'}
# Extra spellings accepted for a name (regular expressions on the lower-cased Russian text).
ALSO = {'wither': r'визер|иссушени|иссуша', 'nether': r'незер', 'end': r'энд', 'redstone': r'редстоун',
        'spawner': r'рассадник', 'monster spawner': r'рассадник'}


def stems(name):
    out = []
    for word in RU_WORD.findall(name.lower().replace('ё', 'е')):
        if len(word) >= 4:
            out.append(word[:max(3, len(word) - 3)] if len(word) >= 6 else word[:3])
    return out


def native_names(sources):
    """lower-cased English name -> (Russian name the game shows, 'vanilla' | 'mod', single-word mob?)."""
    votes = defaultdict(Counter)
    kind = {}
    for key, en in sources.en.items():
        if not F.is_object_name(key):
            continue
        name = N.clean(en)
        if not (3 <= len(name) <= 60) or '%' in name or '\n' in name or not re.search('[A-Za-z]', name):
            continue
        ru = F.native(sources, key)
        if F.native_ok(en, ru) and tm.tokens(en) == tm.tokens(ru):
            vanilla = sources.origin[key][1] == 'vanilla'
            votes[name.lower()][N.clean(ru)] += 100000 if vanilla else 100
            if vanilla:
                kind[name.lower()] = 'vanilla'
    table = {}
    for name, c in votes.items():
        ru, n = c.most_common(1)[0]
        if n / sum(c.values()) >= 0.6 and stems(ru):
            table[name] = (ru, kind.get(name, 'mod'))
    return table


def find(text, table, stay):
    """Names of the table used in an English text: {English as written: (Russian name, kind)}."""
    plain = N.FORMAT.sub(' ', tm.TOKEN.sub(' ', text))
    words = list(WORDS.finditer(plain))
    found, i = {}, 0
    while i < len(words):
        step = 1
        for n in range(min(6, len(words) - i), 0, -1):
            cand = plain[words[i].start():words[i + n - 1].end()]
            low = cand.lower()
            hit = table.get(low)
            if not hit:
                for end in ('es', 's'):
                    if low.endswith(end) and len(low) > 5 and low[:-len(end)] in table:
                        low = low[:-len(end)]
                        hit = table[low]
                        break
            if not hit or cand in stay:
                continue
            ru, kind = hit
            if n == 1:
                if low not in SINGLE or kind != 'vanilla':
                    continue
            elif kind != 'vanilla' and (not cand[0].isupper() or low.startswith('the ')):
                continue
            found[cand] = (ru, kind, low)
            step = n
            break
        i += step
    return found


def main(argv):
    seen = {}

    class Recorder(F.FullTr):
        def __call__(self, src, cls, ctx='', native=None, ref=None):
            ru = super().__call__(src, cls, ctx, native, ref)
            if ru and src not in seen:
                seen[src] = (ru, cls, ctx, self.lookup(src)[1])
            return ru

    F.FullTr = Recorder
    sources, tr, out, names = F.walk(record=False)
    table = native_names(sources)
    stay = tr.mods | tr.titles
    print('texts', len(seen), 'names with a Russian name of their own', len(table))
    issues, by_name = [], Counter()
    for src, (ru, cls, ctx, origin) in seen.items():
        low_ru = ru.lower().replace('ё', 'е')
        bad = {}
        for cand, (name_ru, kind, low) in find(src, table, stay).items():
            also = ALSO.get(low)
            if also and re.search(also, low_ru):
                continue
            if all(s in low_ru for s in stems(name_ru)):
                continue
            if cand in ru:
                continue                     # left English on purpose (a title, a name typed in game, code)
            bad[cand] = name_ru
            by_name[f'{low} -> {name_ru} [{kind}]'] += 1
        if bad:
            issues.append({'en': src, 'ru': ru, 'cls': cls, 'ctx': ctx, 'origin': origin, 'names': bad})
    by_origin = Counter(i['origin'] for i in issues)
    by_cls = Counter(i['cls'] for i in issues)
    print('texts with a different name', len(issues), dict(by_origin), dict(by_cls))
    for name, n in by_name.most_common(60):
        print(f'{n:5} {name}')
    dump_json(WORK / 'reports/full_names_check.json', {'issues': issues, 'by_name': by_name.most_common()})
    if '--chunks' in argv:
        rnd = argv[argv.index('--chunks') + 1]
        units = [i for i in issues if i['cls'] not in ('guide', 'booktxt')]
        units.sort(key=lambda i: (i['ctx'], i['en']))
        size, folder = 150, WORK / 'full/chunks/fix'
        folder.mkdir(parents=True, exist_ok=True)
        for n in range(0, len(units), size):
            part = []
            for k, i in enumerate(units[n:n + size], n):
                why = '; '.join(f'in the game {en} is «{ru}»' for en, ru in i['names'].items())
                part.append({'id': f'x{rnd}_{k:05}', 'en': i['en'], 'ru': i['ru'], 'ctx': i['ctx'][-90:],
                             'why': 'game name not used: ' + why})
            dump_json(folder / f'fix_r{rnd}_{n // size:03}.json', part)
        print('review units', len(units), 'chunks', (len(units) + size - 1) // size)
        pages = [i for i in issues if i['cls'] in ('guide', 'booktxt')]
        dump_json(WORK / 'reports/full_names_pages.json', [{'ctx': i['ctx'], 'names': i['names']} for i in pages])
        print('pages with a different name', len(pages))


if __name__ == '__main__':
    main(sys.argv[1:])
