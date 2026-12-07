"""Walk every localisable source. Each processor calls tr(src, cls, ctx, native=, ref=) for a translatable string
and, when tr returns a translation, records the output. The same code path serves extraction and the final build."""
import ast
import copy
import json
import re
from collections import Counter, defaultdict

import names as N
from classify import NAME_KEY, classify
from common import ROOT, read_json
from sources import vanilla_advancements
from tm import tokens

CYR = re.compile('[А-Яа-яЁё]')
IMAGE_KEY = re.compile(r'\.image\d*$')
ADV_PATH = re.compile(r'data/([^/]+)/advancements/(.+)\.json')
DEDICATED = re.compile(r'adv(?:ancements?)?(?:[._]|$)|achievement', re.I)
DIGITS = re.compile(r'\d+(?:[.,]\d+)?')
NAME_LIKE = re.compile(r'^(?:item|block|entity|fluid|biome|effect|enchantment|itemGroup|item_group|container|gui|key|'
                       r'structure|dimension|title|spell|action|subtitles|death|commands?)\.')


def gate(ru, en, names):
    """Accept a mod's own Russian translation only when it cannot hide a renamed game object."""
    if not isinstance(ru, str) or not CYR.search(ru) or ru == en:
        return None
    if tokens(ru) != tokens(en) or sorted(DIGITS.findall(ru)) != sorted(DIGITS.findall(en)):
        return None
    if names.mentions(en) or '$(item)' in en or '$(thing)' in en:
        return None
    # A Russian word wrapped in an object-name macro or colour code would hide a translated name.
    if re.search(r'[&§][0-9a-f][А-Яа-яЁё]', ru):
        return None
    return ru


def manual_overrides():
    """Hand-made translations inherited from the previous stage; they outrank the translation memory."""
    table = {}
    table.update(json.loads((ROOT / 'analysis/great_below.ru.json').read_text('utf-8')))
    for ns in ('dialog', 'ponderjs_generated'):
        table.update(json.loads((ROOT / 'analysis/manual' / f'{ns}.ru.json').read_text('utf-8')))
    return table


class Output:
    def __init__(self):
        self.lang = defaultdict(dict)      # namespace -> {key: ru}  (resource pack, assets/<ns>/lang/en_us.json)
        self.pack_files = {}               # resource pack path -> bytes
        self.overrides = {}                # instance-relative path -> bytes
        self.report = defaultdict(list)
        self.count = Counter()
        self.full = False                  # full variant: object names are translated too (see full.py)


def lang_class(key, value, sources):
    ns, label = sources.origin[key]
    if label == 'kubejs' and ns == 'modpack':
        if IMAGE_KEY.search(key) or value.lstrip().startswith('{image:') or not re.search('[A-Za-z]{2}', value):
            return None
        return 'quest'
    cls = classify(key, value)
    if not cls and key in sources.book_refs and not NAME_KEY.match(key):
        cls = 'book'
    if label == 'kubejs':
        if cls:
            return 'pack'
        if NAME_KEY.match(key) or not re.search('[A-Za-z]{2}', value):
            return None
        return 'pack' if PACK_TEXT.match(key) else None
    return cls


# Pack-authored keys outside the generic rules (reviewed by hand).
PACK_TEXT = re.compile(r'^(?:message|lore|page|description|tooltip|info|tip|tips|hint|story|note|mce2?|modpack|quest|ftbquests\.chapter)\b')


def lang(sources, names, tr, out):
    manual = manual_overrides()
    for key, value in sources.en.items():
        cls = lang_class(key, value, sources)
        if key in manual:                  # hand-made lines win even where the generic rules see no class
            cls = cls or 'story'
        if not cls:
            continue
        out.count['keys:' + cls] += 1
        if key in manual:
            ru = manual[key]
            out.count['manual'] += 1
        else:
            if names.is_name(value):
                out.count['name-only'] += 1
                continue
            native = gate(sources.ru.get(key), value, names)
            ref = sources.ru.get(key) if not native and cls in ('book', 'ponder') and CYR.search(sources.ru.get(key) or '') else None
            ru = tr(value, cls, key, native=native, ref=ref)
        if ru and ru != value:
            for ns in sources.ns[key]:
                out.lang[ns][key] = ru
            out.count['out:' + cls] += 1


def advancements(sources, names, tr, out):
    defs = dict(vanilla_advancements())
    for jar, nested, path, data in sources.blobs('data/%/advancements/%'):
        if b'"display"' not in data:
            continue
        try:
            obj = read_json(data)
        except (ValueError, UnicodeError):
            out.report['adv_parse_error'].append(f'{jar}!/{path}')
            continue
        if isinstance(obj, dict):
            defs[path] = obj
    for path, data in sources.files('kubejs', 'data/%/advancements/%'):
        obj = read_json(data)
        if isinstance(obj, dict):
            defs['data/' + path[5:] if path.startswith('data/') else path] = obj
    en = sources.en

    def convert(node, fieldpath, state):
        if isinstance(node, list):
            return [convert(v, f'{fieldpath}.{i}', state) for i, v in enumerate(node)]
        comp = {'text': node} if isinstance(node, str) else copy.deepcopy(node)
        if not isinstance(comp, dict):
            return node
        key = comp.get('translate')
        if key is not None and key not in en:
            raw = comp.get('fallback')
            if not isinstance(raw, str):
                if re.fullmatch(r'[A-Za-z_0-9:-]+(?:[./][A-Za-z_0-9/:-]+)+', key):
                    out.report['adv_unresolved_key'].append(key)
                    return node
                raw = key           # a literal sentence placed in "translate"
        elif key is not None:
            raw = en[key]
        else:
            raw = comp.get('text', '')
        for field in ('extra', 'with'):
            if isinstance(comp.get(field), list):
                comp[field] = convert(comp[field], f'{fieldpath}.{field}', state)
        if not isinstance(raw, str) or not re.search('[A-Za-z]{2}', raw) or (names.is_name(raw) and not out.full):
            return comp if state['changed'] else node
        out.count['adv_strings'] += 1
        if key in en and out.full:
            return comp if state['changed'] else node      # the full variant translates every language key itself
        if key in en and NAME_LIKE.match(key) and not DEDICATED.search(key):
            return comp if state['changed'] else node      # shared with an object name or the interface: leave English
        if key in en:
            native = gate(sources.ru.get(key), raw, names)
            ru = tr(raw, 'adv', key, native=native)
            if ru and ru != raw:
                for ns in sources.ns[key]:
                    out.lang[ns][key] = ru
            return comp if state['changed'] else node
        ru = tr(raw, 'adv', fieldpath)
        if ru and ru != raw:
            newkey = 'mce2_adv.' + fieldpath
            comp.pop('text', None)
            comp['translate'] = newkey
            comp['fallback'] = raw          # shown if the resource pack is switched off (supported since 1.19.4)
            out.lang['mce2_adv'][newkey] = ru
            state['changed'] = True
            return comp
        return comp if state['changed'] else node

    for path, obj in defs.items():
        display = obj.get('display')
        if not isinstance(display, dict):
            continue
        out.count['adv_displayed'] += 1
        ns, adv_id = ADV_PATH.fullmatch(path).groups()
        modified = copy.deepcopy(obj)
        changed = False
        for field in ('title', 'description'):
            if field in display:
                state = {'changed': False}
                new = convert(display[field], f'{ns}.{adv_id.replace("/", ".")}.{field}', state)
                if state['changed']:
                    modified['display'][field] = new
                    changed = True
        if changed:
            rest = lambda o: {k: v for k, v in o.items() if k != 'display'}
            assert rest(obj) == rest(modified)
            out.overrides['kubejs/' + path] = (json.dumps(modified, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
            out.count['adv_data_overrides'] += 1


QUOTED = r'''(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')'''
SNBT_FIELD = re.compile(r'(?m)^[ \t]*(title|subtitle|description|hover|text|lock_message):[ \t]*(?P<value>' + QUOTED +
                        r'|\[(?:[\s,]|' + QUOTED + r')*\])')
SNBT_STRING = re.compile(QUOTED)


def snbt_phrases(text):
    protected = list(re.finditer(r'(?ms)^([ \t]*)(?:tag|item): \{.*?^\1\}', text))
    for match in SNBT_FIELD.finditer(text):
        if any(block.start() <= match.start() < block.end() for block in protected):
            continue
        for literal in SNBT_STRING.finditer(match.group('value')):
            value = ast.literal_eval(literal.group())
            if value.lstrip().startswith(('{', '[')):
                continue
            if re.fullmatch(r'[A-Za-z0-9_]+(?:[.:/][\w/:-]+)+', value):      # lang key or resource id
                continue
            if re.search('[A-Za-z]{2}', value):
                start = match.start('value') + literal.start()
                yield start, start + len(literal.group()), value, match.group(1)


def quests_snbt(sources, names, tr, out):
    for path, data in sources.files('config/ftbquests', 'quests/%.snbt'):
        source = data.decode('utf-8')
        patched = source
        for start, end, value, field in reversed(list(snbt_phrases(source))):
            out.count['snbt_strings'] += 1
            if names.is_name(value) and not out.full:
                continue
            ru = tr(value, 'quest', f'snbt:{path}:{field}')
            if ru and ru != value:
                quoted = '"' + ru.replace('\\', '\\\\').replace('"', '\\"') + '"'
                patched = patched[:start] + quoted + patched[end:]
        if patched != source:
            out.overrides['config/ftbquests/' + path] = patched.encode('utf-8')
            out.count['snbt_files'] += 1


def title_flavor(sources, names, tr, out):
    """Pack-authored character titles: the title itself stays English, its literal flavour line is translated."""
    for path, data in sources.files('kubejs', 'data/%/titles/%.json'):
        obj = read_json(data)
        text = obj.get('flavorText')
        if not isinstance(text, str) or not re.search('[A-Za-z]{2}', text) or text in sources.en:
            continue
        ru = tr(text, 'skill', 'title flavour: ' + str(obj.get('defaultDisplay')))
        if ru and ru != text:
            raw = data.decode('utf-8-sig')
            old = json.dumps(text, ensure_ascii=False)
            assert raw.count(old) == 1, path
            out.overrides['kubejs/' + path] = raw.replace(old, json.dumps(ru, ensure_ascii=False)).encode('utf-8')
            out.count['title_flavor'] += 1


PUFFISH_BASE = ROOT / 'analysis/manual/puffish_skills/categories'
PUFFISH_DATA = 'data/puffish_skills/puffish_skills/categories/'


def puffish_titles(node, acc):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == 'title' and isinstance(v, str):
                acc.append(v)
            else:
                puffish_titles(v, acc)
    elif isinstance(node, list):
        for v in node:
            puffish_titles(v, acc)
    return acc


def puffish_pairs(sources):
    """English title -> hand-made Russian title of the skill trees (input for the full variant)."""
    pairs = {}
    for file in sorted(PUFFISH_BASE.rglob('*.json')):
        original = sources.file('kubejs', PUFFISH_DATA + file.relative_to(PUFFISH_BASE).as_posix())
        if original is not None:
            en, ru = puffish_titles(read_json(original), []), puffish_titles(read_json(file.read_bytes()), [])
            if len(en) == len(ru):
                pairs.update(zip(en, ru))
    return pairs


def puffish(sources, names, tr, out):
    """Skill trees were translated by hand; accept a file only if nothing but its titles differs from the source."""
    base = PUFFISH_BASE
    titles = puffish_titles

    def strip(node):
        if isinstance(node, dict):
            return {k: strip(v) for k, v in node.items() if k != 'title'}
        if isinstance(node, list):
            return [strip(v) for v in node]
        return node

    def swap(node):
        """Full variant: the file is rebuilt from the original, every title goes through the full translation."""
        if isinstance(node, dict):
            return {k: (tr(v, 'skill', 'skill tree') or v) if k == 'title' and isinstance(v, str) else swap(v)
                    for k, v in node.items()}
        if isinstance(node, list):
            return [swap(v) for v in node]
        return node

    for file in sorted(base.rglob('*.json')):
        rel = PUFFISH_DATA + file.relative_to(base).as_posix()
        original = sources.file('kubejs', rel)
        translated = file.read_bytes()
        if original is None or strip(read_json(original)) != strip(read_json(translated)):
            out.report['puffish_mismatch'].append(rel)
            continue
        en_titles, ru_titles = titles(read_json(original), []), titles(read_json(translated), [])
        assert len(en_titles) == len(ru_titles)
        out.count['puffish_titles'] += len(en_titles)
        out.count['puffish_titles_ru'] += sum(1 for t in ru_titles if CYR.search(t))
        for e, r in zip(en_titles, ru_titles):
            if sorted(DIGITS.findall(e)) != sorted(DIGITS.findall(r)):
                out.report['puffish_number_mismatch'].append(f'{rel}: {e!r} -> {r!r}')
        if out.full:
            translated = (json.dumps(swap(read_json(original)), ensure_ascii=False, indent=2) + '\n').encode('utf-8')
        out.overrides['kubejs/' + rel] = translated


def tips(sources, names, tr, out):
    """Loading-screen tips (Tips mod) whose text is written literally in assets/<ns>/tips/*.json.

    Tips that use a language key are translated by lang(); a literal tip is replaced by a copy of its file in the
    resource pack (same path, so it overrides the mod's or the modpack's file)."""
    found = {}
    for jar, nested, path, data in sources.blobs('assets/%/tips/%.json'):
        found[path] = data
    for path, data in sources.files('kubejs', 'assets/%/tips/%.json'):
        found[path] = data                 # KubeJS assets override the mods
    for path, data in sorted(found.items()):
        try:
            obj = read_json(data)
        except (ValueError, UnicodeError):
            continue
        tip = obj.get('tip') if isinstance(obj, dict) else None
        if not isinstance(tip, dict) or 'translate' in tip or not isinstance(tip.get('text'), str):
            continue
        text = tip['text']
        if not re.search('[A-Za-z]{2}', text):
            continue
        out.count['tips_literal'] += 1
        ru = tr(text, 'pack', path)
        if ru and ru != text:
            tip['text'] = ru
            out.pack_files[path] = (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
            out.count['tips_literal_ru'] += 1


def run_all(sources, tr, only=None, full=None):
    """full: the language processor of the full variant (full.lang_full); it replaces lang()."""
    import books as B
    names = N.Names(sources)
    out = Output()
    out.full = bool(full)
    sources.book_refs = B.collect_refs(sources)
    for fn in (full or lang, advancements, quests_snbt, title_flavor, puffish, tips, B.books):
        if only and fn.__name__ not in only:
            continue
        fn(sources, names, tr, out)
    return out, names
