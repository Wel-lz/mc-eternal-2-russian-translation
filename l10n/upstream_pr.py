"""Russian language files for the modpack's own repository (adam9899/MC-Eternal-2).

The modpack keeps its texts in overrides/kubejs/assets/<namespace>/lang/en_us.json and already ships pt_br.json next
to them. This tool writes ru_ru.json for every such file from the full variant:

    python l10n/upstream_pr.py --cache <sqlite> --repo <clone of the modpack repository>

Every key of en_us.json is written, in the same order and with the same indentation, line endings and final newline
(the files are read back and checked; the tool fails when a check does not pass):
  * our translation of the key (dist/pack_full/assets/<namespace>/lang/ru_ru.json), or
  * the mod's own Russian text when the pack did not change the English one, or
  * the English text for what the full variant leaves English on purpose (character titles, technical values).
Texts are taken by key; a key whose English text differs from the installed version is looked up by its text.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import full as F
import processors as P
import tm
from common import DIST, WORK, dump_json
from sources import Sources

CYR = re.compile('[А-Яа-яЁё]')


def dump(table, indent, newline, final):
    lines = [f'{indent}{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in table.items()]
    return ('{\n' + ',\n'.join(lines) + '\n}' + ('\n' if final else '')).replace('\n', newline)


def main(argv):
    repo = Path(argv[argv.index('--repo') + 1])
    sources = Sources()
    tr = F.FullTr(sources)
    manual = F.TM_DIR / '70_manual.json'    # hand-made lines: placeholders such as <None> look like tags to the checker
    manual = set(json.loads(manual.read_text('utf-8'))) if manual.exists() else set()
    stat, report, problems = Counter(), {}, []
    for en_path in sorted(repo.glob('overrides/kubejs/assets/*/lang/en_us.json')):
        ns = en_path.parts[-3]
        raw = en_path.read_bytes().decode('utf-8-sig')
        en = json.loads(raw)
        ours_path = DIST / 'pack_full/assets' / ns / 'lang/ru_ru.json'
        ours = json.loads(ours_path.read_text('utf-8')) if ours_path.exists() else {}
        m = re.search(r'\n([ \t]+)"', raw)
        indent = m.group(1) if m else '    '
        newline = '\r\n' if '\r\n' in raw else '\n'
        out, left = {}, []
        for key, value in en.items():
            if not isinstance(value, str):
                out[key] = value
                continue
            same = sources.en.get(key) == value
            ru = ours.get(key) if same else None
            origin = 'ours'
            if ru is None and not same:
                ru, origin = tr.lookup(value)[0], 'ours_by_text'
            if ru is None and same:
                native = sources.native(key)
                if F.native_ok(value, native):
                    ru, origin = native, 'mod'
            if ru is None or ru == value:
                ru, origin = value, 'english'
                if re.search('[A-Za-z]{2}', value):
                    left.append(key)
            stat[origin] += 1
            out[key] = ru
        (en_path.parent / 'ru_ru.json').write_bytes(dump(out, indent, newline, raw.endswith('\n')).encode('utf-8'))
        problems += check(en_path, raw, ns, manual)
        report[ns] = {'keys': len(en), 'russian': sum(1 for v in out.values() if isinstance(v, str) and CYR.search(v)),
                      'english': left}
        print(f'{ns:28} keys={len(en):5} russian={report[ns]["russian"]:5} english={len(left):4}')
    print(dict(stat))
    print('problems', len(problems), problems[:20])
    dump_json(WORK / 'reports/upstream_pr.json', {'stat': stat, 'problems': problems, 'files': report})
    if problems:
        raise SystemExit(1)


def check(en_path, raw, ns, manual):
    """The written file read back: same keys in the same order, same layout, same formatting codes and placeholders."""
    text = (en_path.parent / 'ru_ru.json').read_bytes().decode('utf-8')
    en, ru = json.loads(raw), json.loads(text)
    bad = []
    if list(en) != list(ru):
        bad.append(f'{ns}: keys or their order differ')
    if ('\r\n' in raw) != ('\r\n' in text) or re.findall(r'\n([ \t]+)"', raw)[:1] != re.findall(r'\n([ \t]+)"', text)[:1]:
        bad.append(f'{ns}: line endings or indentation differ')
    if raw.endswith('\n') != text.endswith('\n'):
        bad.append(f'{ns}: final newline differs')
    for key, value in en.items():
        other = ru.get(key)
        if not isinstance(value, str) or other == value:
            continue
        if not isinstance(other, str) or not other.strip():
            bad.append(f'{ns}: empty value {key}')
        elif F.fmt(value) != F.fmt(other) or (tm.tokens(value) != tm.tokens(other) and value not in manual):
            bad.append(f'{ns}: formatting codes or placeholders differ: {key}')
        elif P.IMAGE_KEY.search(key) or value.lstrip().startswith('{image:'):
            bad.append(f'{ns}: image line changed: {key}')
    return bad


if __name__ == '__main__':
    main(sys.argv[1:])
