"""Full Russian localisation: game language ru_ru, Russian object names and interface.

Usage:
  python l10n/full.py extract --cache <sqlite> [--chunks --round N] [--only name,ui,rework,files]
  python l10n/full.py build --cache <sqlite>

The selective variant (build.py) stays as it is. This target reuses its processors and its translation memory and adds:
  * every language key, written to assets/<ns>/lang/ru_ru.json. A key whose mod already ships usable Russian text is
    left alone: under ru_ru the game shows the mod's own translation;
  * a second translation memory, work/tm_full/*.json (names, interface strings, texts reworked for Russian names);
  * its own output: dist/pack_full, dist/overrides_full, dist/MCE2-RU-Full.zip, dist/manifest_full.json.

Where the Russian text of a string comes from, in order:
  1. work/tm_full            translated or reworked for this variant;
  2. work/tm (selective)     if nothing English is left in it except mod names, keys and units;
  3. the mods' own Russian   another key with exactly the same English text;
  4. the name dictionary     a string that is just an object name with a known Russian name.
"""
import json
import re
import sys
import tomllib
from collections import Counter, defaultdict

import names as N
import processors as P
import tm
from classify import NAME_KEY
from common import DIST, WORK, dump_json
from sources import Sources

CYR = P.CYR
LATIN = re.compile('[A-Za-z]{2}')
WORD = re.compile(r"[A-Za-z][A-Za-z'’-]{2,}")
FMT = re.compile(r'%(?:\d+\$)?[sdf]')
TECHNICAL = re.compile(r'[a-z0-9_]+(?:[.:/][a-z0-9_./-]+)+')
TM_DIR = WORK / 'tm_full'
CHUNKS = WORK / 'full/chunks'
PACK_NAME = 'MCE2-RU-Full.zip'

# Tools for pack makers and developers, not seen in normal play: left English.
SKIP_NS = {'fancymenu', 'drippyloadingscreen', 'konkrete', 'loadmyresources', 'probejs', 'crafttweaker', 'spark',
           'observable', 'ldlib', 'structure_gel', 'entityjs', 'modernfix', 'kubejs_dev', 'translation'}
# Character titles stay English in this version; their flavour lines are translated.
TITLE_NAME = re.compile(r'^title\.titles\.(?!.*\.flavor$)')
# Latin words that are fine inside Russian text.
ALLOW = {'Shift', 'Ctrl', 'Alt', 'Tab', 'Enter', 'Esc', 'Space', 'JEI', 'EMI', 'REI', 'GUI', 'HUD', 'NBT', 'RPM', 'FPS',
         'TPS', 'PvP', 'PvE', 'AoE', 'DPS', 'Discord', 'CurseForge', 'GitHub', 'Minecraft', 'Forge', 'Fabric', 'KubeJS',
         'MC Eternal 2', 'MC Eternal', 'FTB Quests', 'FTB', 'Wiki', 'UUID', 'URL', 'JSON', 'RGB', 'HEX', 'LMB', 'RMB',
         'MMB', 'Patreon', 'Ko-fi', 'Twitch', 'YouTube', 'Modrinth', 'Java', 'OpenGL', 'VSync', 'CPU', 'GPU', 'RAM',
         'Redstone Flux', 'Forge Energy', 'WASD', 'LAN', 'IP', 'TNT'}
FIXED_NAMES = {'Barry': 'Барри', 'The Nether': 'Незер', 'The End': 'Энд', 'The Overworld': 'Верхний мир',
               'Quest Book': 'Книга квестов', 'Nether': 'Незер', 'Overworld': 'Верхний мир'}


def fmt(text):
    return sorted(re.sub(r'\d+\$', '', f) for f in FMT.findall(text))


def native_ok(en, ru):
    """A mod's own Russian text is usable when it is Russian and has the same placeholders."""
    return isinstance(ru, str) and bool(CYR.search(ru)) and ru != en and fmt(ru) == fmt(en)


def load_tm():
    table = {}
    for path in sorted(TM_DIR.glob('*.json')):
        table.update(json.loads(path.read_text('utf-8')))
    return table


def load_native_fixes():
    """key -> Russian text. The mods' own translations are not edited, except the obvious errors listed here
    (two different blocks with one Russian name)."""
    path = WORK / 'full/native_fixes.json'
    return json.loads(path.read_text('utf-8')) if path.exists() else {}


NATIVE_FIXES = load_native_fixes()


def native(sources, key):
    """The Russian text the game shows for a key in the full variant before our own translations are applied."""
    return NATIVE_FIXES.get(key) or sources.native(key)


def mod_names(sources):
    found = set()
    for jar, nested, path, data in sources.blobs('META-INF/mods.toml'):
        try:
            toml = tomllib.loads(data.decode('utf-8-sig'))
        except (tomllib.TOMLDecodeError, UnicodeError):
            continue
        for mod in toml.get('mods', []):
            name = mod.get('displayName')
            if isinstance(name, str) and 2 <= len(name) <= 50 and not name.startswith('${'):
                found.add(name.strip())
    return found


def title_names(sources):
    found = {N.clean(v) for k, v in sources.en.items() if TITLE_NAME.match(k)}
    for path, data in sources.files('kubejs', 'data/%/titles/%.json'):
        display = P.read_json(data).get('defaultDisplay')
        if isinstance(display, str):
            found.add(display.strip())
    return {t for t in found if len(t) >= 4}


TAB_KEY = re.compile(r'^(?:itemGroup|item_group|creativetab)\.')


def is_object_name(key):
    return bool(NAME_KEY.match(key) and N.NAME_TYPES.match(key)) and not TITLE_NAME.match(key) and not TAB_KEY.match(key)


def name_dictionary(sources, table):
    """English display name -> Russian display name: the mods' own names first (vanilla outranks), then ours."""
    votes = defaultdict(Counter)
    for key, en in sources.en.items():
        if not is_object_name(key):
            continue
        name = N.clean(en)
        if not (2 <= len(name) <= 60) or '%' in name or '\n' in name or not re.search('[A-Za-z]', name):
            continue
        ru = native(sources, key)
        if native_ok(en, ru) and tm.tokens(en) == tm.tokens(ru):
            votes[name][N.clean(ru)] += 100000 if sources.origin[key][1] == 'vanilla' else 100
        elif CYR.search(table.get(en, '')):
            votes[name][N.clean(table[en])] += 1
    result = {name: c.most_common(1)[0][0] for name, c in votes.items()}
    for name, ru in FIXED_NAMES.items():
        result.setdefault(name, ru)
    # Labels translated for this variant that are not object keys (book entry names, machine parts, game modes).
    for en, ru in table.items():
        name = N.clean(en)
        if name not in result and LABEL.fullmatch(name) and len(name) <= 60 and CYR.search(ru) and len(ru) <= 80 \
                and '\n' not in ru and tm.tokens(en) == tm.tokens(ru):
            result[name] = N.clean(ru)
    return result


LABEL = re.compile(r"[A-Z][\w'’-]*(?: (?:[A-Z0-9][\w'’-]*|of|the|and|in|on|for|to|a|an|o'|&)){0,5}")


def native_by_text(sources):
    """English text -> the mods' own Russian text, for keys that have the same English text but no Russian."""
    votes = defaultdict(Counter)
    for key, en in sources.en.items():
        ru = native(sources, key)
        if native_ok(en, ru) and tm.tokens(en) == tm.tokens(ru) and not TITLE_NAME.match(key):
            votes[en][ru] += 1000 if sources.origin[key][1] == 'vanilla' else 1
    table = {}
    for en, c in votes.items():
        ru, n = c.most_common(1)[0]
        if n / sum(c.values()) >= 0.6:
            table[en] = ru
    return table


class FullTr:
    """tr() of the full variant. With record=True the strings that still need work are collected as units."""

    def __init__(self, sources, record=False):
        self.record = record
        self.names = N.Names(sources)
        self.full = load_tm()
        self.sel = dict(tm.load())
        self.sel.update(P.puffish_pairs(sources))
        for key, ru in P.manual_overrides().items():       # hand-made lines outrank the selective memory
            if key in sources.en:
                self.sel[sources.en[key]] = ru
        self.native_text = native_by_text(sources)
        self.mods = mod_names(sources)
        self.titles = title_names(sources)
        self.dict = name_dictionary(sources, self.full)
        stay = sorted((w for w in self.mods | self.titles | ALLOW if w not in self.dict), key=len, reverse=True)
        self.stay = re.compile(r'(?<![A-Za-z])(?:' + '|'.join(map(re.escape, stay)) + r')(?![A-Za-z])')
        self.units = {}
        self.stat = Counter()

    def latin_left(self, ru):
        """Latin words of a Russian text other than formatting, mod names, titles, keys and units."""
        return WORD.findall(self.stay.sub(' ', tm.TOKEN.sub(' ', ru)))

    def lookup(self, src):
        ru = self.full.get(src)
        if ru is not None:
            return ru, 'full'
        sel = self.sel.get(src)
        if sel and sel != src and CYR.search(sel) and not self.latin_left(sel):
            return sel, 'selective'
        ru = self.native_text.get(src)
        if ru is not None:
            return ru, 'native_text'
        core = N.clean(src)
        if core in self.dict and src.count(core) == 1 and not N.FORMAT.sub('', src.replace(core, '', 1)).strip():
            return src.replace(core, self.dict[core], 1), 'dictionary'
        return None, None

    def gloss(self, text, whole=None, initial=False, trust=False):
        """Known names used in text: ({English: Russian}, [names that stay English]).

        trust: the text is a selective translation, so every Latin word in it was kept English on purpose.
        A single word that is both a mod name and an object name (Jade, Create) gets no hint: the translator decides.
        A single word that is only a mod name or a title is kept only in trusted text: in English source text it is
        usually an ordinary word (Platform, Citadel, Scholar)."""
        plain = N.FORMAT.sub(' ', tm.TOKEN.sub(' ', text))
        words = list(re.finditer(r"[A-Za-z][\w'’-]*", plain))
        found, keep, i = {}, [], 0
        while i < len(words):
            step = 1
            for n in range(min(6, len(words) - i), 0, -1):
                cand = plain[words[i].start():words[i + n - 1].end()]
                if cand == whole:
                    continue
                stays = cand in self.mods or cand in self.titles
                if n == 1:
                    if not trust:
                        if len(cand) < 4 or cand.lower() in N.COMMON or not cand[0].isupper():
                            continue
                        before = plain[:words[i].start()].rstrip()
                        if not initial and (not before or before[-1] in '.!?:\n'):
                            continue                # sentence-initial single words are usually ordinary English
                    if stays and cand in self.dict:
                        break                       # ambiguous
                    if stays and not trust:
                        continue
                if stays:
                    keep.append(cand)
                    step = n
                    break
                if cand in self.dict:
                    found[cand] = self.dict[cand]
                    step = n
                    break
                single = next((cand[:-len(end)] for end in ('es', 's') if cand.endswith(end) and len(cand) > 5
                               and cand[:-len(end)] in self.dict and cand[:-len(end)] not in self.mods), None)
                if single and (n > 1 or trust):
                    found[cand] = self.dict[single] + ' (это единственное число)'
                    step = n
                    break
            i += step
        return found, list(dict.fromkeys(keep))

    def __call__(self, src, cls, ctx='', native=None, ref=None):
        ru, origin = self.lookup(src)
        if ru is not None:
            self.stat[origin] += 1
            return ru
        self.stat['missing:' + cls] += 1
        if not self.record:
            return None
        sel = self.sel.get(src)
        if cls in ('guide', 'booktxt'):
            kind = 'files'
        elif sel and sel != src and CYR.search(sel):
            kind = 'rework'
        elif cls == 'name' or self.names.is_name(src):
            kind = 'name'
        else:
            kind = 'ui'
        unit = self.units.setdefault(src, {'kind': kind, 'src': src, 'ctx': ctx, 'n': 0})
        unit['n'] += 1
        if kind in ('rework', 'files') and sel and sel != src:
            unit['ru'] = sel
        return None


def lang_full(sources, names, tr, out):
    """Every language key that has no usable Russian text of its own."""
    for key, value in sources.en.items():
        if not LATIN.search(value):
            continue
        ns, label = sources.origin[key]
        if ns in SKIP_NS:
            out.count['left:developer_tools'] += 1
            continue
        if TITLE_NAME.match(key):
            out.count['left:character_titles'] += 1
            continue
        if TECHNICAL.fullmatch(value) or (label == 'kubejs' and ns == 'modpack' and
                                          (P.IMAGE_KEY.search(key) or value.lstrip().startswith('{image:'))):
            out.count['left:technical'] += 1
            continue
        if key in NATIVE_FIXES:
            for target in sources.ns[key]:
                out.lang[target][key] = NATIVE_FIXES[key]
            out.count['native_fixed'] += 1
            continue
        if native_ok(value, sources.native(key)):
            out.count['native'] += 1
            out.native[ns] += 1
            continue
        if TAB_KEY.match(key) and N.clean(value) in tr.mods:
            out.count['left:mod_names'] += 1       # a creative tab named after its mod
            continue
        is_name = bool(NAME_KEY.match(key)) or names.is_name(value)
        cls = 'name' if is_name else (P.lang_class(key, value, sources) or 'ui')
        ru = tr(value, cls, key)
        if ru and ru != value:
            for target in sources.ns[key]:
                out.lang[target][key] = ru
            out.count['ours'] += 1
        else:
            out.count['english'] += 1
            out.english[ns] += 1


def walk(record):
    sources = Sources()
    tr = FullTr(sources, record)

    def lang(src, names, tr_, out):
        out.native, out.english = Counter(), Counter()
        lang_full(src, names, tr_, out)

    lang.__name__ = 'lang'
    out, names = P.run_all(sources, tr, full=lang)
    return sources, tr, out, names


def natural(text):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', text)]


LIMITS = {'name': (22000, 350), 'ui': (22000, 260), 'rework': (30000, 160)}


def extract(argv):
    sources, tr, out, names = walk(record=True)
    by = defaultdict(list)
    for unit in tr.units.values():
        by[unit['kind']].append(unit)
    print('counts', dict(out.count))
    print('reports', {k: len(v) for k, v in out.report.items()})
    print('lookups', dict(tr.stat))
    for kind, items in sorted(by.items()):
        print(f'{kind:7} units={len(items):6} chars={sum(len(u["src"]) for u in items)}')
    dump_json(WORK / 'reports/full_extract.json', {'counts': out.count, 'lookups': tr.stat,
              'units': {k: len(v) for k, v in by.items()}})
    if '--chunks' not in argv:
        return
    rnd = argv[argv.index('--round') + 1] if '--round' in argv else '1'
    only = set(argv[argv.index('--only') + 1].split(',')) if '--only' in argv else None

    if not only or 'files' in only:
        file_dir = CHUNKS / 'files'
        index = json.loads((file_dir / 'index.json').read_text('utf-8')) if (file_dir / 'index.json').exists() else {}
        known = {v['path'] for v in index.values()}
        for unit in sorted(by.get('files', []), key=lambda u: u['ctx']):
            if unit['ctx'] in known:
                continue
            uid = f'f{len(index):04}'
            ext = '.md' if unit['ctx'].endswith('.md') else '.txt'
            index[uid] = {'path': unit['ctx'], 'ext': ext, 'chars': len(unit['src'])}
            file_dir.mkdir(parents=True, exist_ok=True)
            (file_dir / (uid + ext)).write_bytes(unit['src'].encode('utf-8'))
            gloss, keep = {}, []
            if 'ru' in unit:
                (file_dir / (uid + '.ru' + ext)).write_bytes(unit['ru'].encode('utf-8'))
                gloss, keep = tr.gloss(unit['ru'], trust=True)
            dump_json(file_dir / (uid + '.gloss.json'), {'gloss': gloss, 'keep': keep})
        if index:
            dump_json(file_dir / 'index.json', index)
            print('file units', len(index), sum(v['chars'] for v in index.values()))

    table = {}
    for kind in ('name', 'ui', 'rework'):
        if only and kind not in only:
            continue
        chars, count = LIMITS[kind]
        items = sorted(by.get(kind, []), key=lambda u: natural(u['ctx']))
        if '--known-only' in argv:
            # Leave the strings that mention an object without a Russian name for a later round (after the names).
            known = lambda u: all(n in tr.dict or n in tr.mods or n in tr.titles for n in names.find(u['src']))
            later = sum(1 for u in items if not known(u))
            items = [u for u in items if known(u)]
            print(kind, 'left for a later round:', later)
        chunk, size, n = [], 0, 0

        def flush():
            nonlocal chunk, size, n
            if chunk:
                target = CHUNKS / kind / f'{kind}_r{rnd}_{n:03}.json'
                if target.exists():
                    raise SystemExit(f'{target.name} already exists: use a new --round')
                dump_json(target, chunk)
                n += 1
                chunk, size = [], 0

        for i, unit in enumerate(items):
            uid = f'{kind[0]}{rnd}_{i:05}'
            table[uid] = unit['src']
            entry = {'id': uid, 'en': unit['src']}
            if kind == 'rework':
                entry['ru'] = unit['ru']
                gloss, keep = tr.gloss(unit['ru'], trust=True)
            else:
                gloss, keep = tr.gloss(unit['src'], whole=N.clean(unit['src']), initial=kind == 'name')
            entry['ctx'] = unit['ctx'][-90:]
            if gloss:
                entry['gloss'] = gloss
            if keep:
                entry['keep'] = keep
            cost = len(json.dumps(entry, ensure_ascii=False))
            if chunk and (size + cost > chars or len(chunk) >= count):
                flush()
            chunk.append(entry)
            size += cost
        flush()
        print(kind, 'chunks', n)
    dump_json(CHUNKS / f'index_{rnd}.json', table, indent=0)


def build():
    import build as B
    sources, tr, out, names = walk(record=False)
    problems = []
    latin = []
    manual = TM_DIR / '70_manual.json'      # hand-made lines: placeholders such as <None> look like tags to the checker
    manual = set(json.loads(manual.read_text('utf-8'))) if manual.exists() else set()
    for ns, entries in out.lang.items():
        for key, ru in entries.items():
            if key.startswith('mce2_adv.'):
                continue
            en = sources.en.get(key)
            if en is None:
                problems.append(f'unknown key {key}')
            elif TITLE_NAME.match(key):
                problems.append(f'character title would be overridden: {key}')
            elif fmt(en) != fmt(ru) or (tm.tokens(en) != tm.tokens(ru) and en not in manual):
                problems.append(f'format tokens differ: {key}')
            elif not CYR.search(ru) or tr.latin_left(ru):
                latin.append(f'{key}: {ru[:120]}')
    for path, data in out.overrides.items():
        if path.endswith('.json'):
            json.loads(data.decode('utf-8'))
        elif path.endswith('.snbt'):
            original = sources.file('config/ftbquests', path[len('config/ftbquests/'):]).decode('utf-8')
            if B.snbt_shape(original) != B.snbt_shape(data.decode('utf-8')):
                problems.append(f'SNBT structure changed: {path}')
    manifest = B.write(out, PACK_NAME, 'pack_full', 'overrides_full', 'manifest_full.json', 'ru_ru',
                       'MC Eternal 2: полная русская локализация (язык игры — русский)',
                       extra={'language': 'ru_ru', 'replaces': B.PACK_NAME})
    spaces = {}
    for ns in sorted(set(out.native) | set(out.english) | set(out.lang)):
        ours = len(out.lang.get(ns, {}))
        if out.english[ns] or ours:
            spaces[ns] = {'native': out.native[ns], 'ours': ours, 'english': out.english[ns]}
    report = {
        'lang_entries': sum(len(v) for v in out.lang.values()),
        'lang_namespaces': len(out.lang),
        'pack_files': len(out.pack_files),
        'overrides': len(out.overrides),
        'counts': dict(out.count),
        'lookups': dict(tr.stat),
        'problems': problems,
        'latin_left': {'count': len(latin), 'sample': latin[:400]},
        'namespaces': spaces,
        'reports': dict(out.report),
    }
    dump_json(WORK / 'reports/full_build.json', report)
    print({k: v for k, v in report.items() if k in ('lang_entries', 'lang_namespaces', 'pack_files', 'overrides')})
    print('counts', dict(out.count))
    print('lookups', dict(tr.stat))
    print('latin left', len(latin))
    print('problems', len(problems), problems[:12])
    return manifest


if __name__ == '__main__':
    command = sys.argv[1] if len(sys.argv) > 1 else ''
    if command == 'extract':
        extract(sys.argv[2:])
    elif command == 'build':
        build()
    else:
        raise SystemExit(__doc__)
