"""Translator-side check. Usage: python check_chunk.py [--full] <chunk.json> <out.json>

--full: the chunk belongs to the full variant (names are translated; see TRANSLATOR_FULL.md)."""
import json
import sys
from pathlib import Path

from validate import check


def main():
    args = [a for a in sys.argv[1:] if a != '--full']
    full = '--full' in sys.argv
    chunk = json.loads(Path(args[0]).read_text('utf-8'))
    try:
        out = json.loads(Path(args[1]).read_text('utf-8'))
    except ValueError as e:
        print('INVALID JSON:', e)
        return 1
    if not isinstance(out, dict):
        print('Output must be a JSON object {id: translation}')
        return 1
    problems = 0
    notes = 0
    for unit in chunk:
        if unit['id'] not in out:
            print(f"{unit['id']}: MISSING")
            problems += 1
            continue
        errors, warnings = check(unit, out[unit['id']], full)
        for e in errors:
            print(f"{unit['id']}: ERROR {e}")
            problems += 1
        for w in warnings:
            print(f"{unit['id']}: warning {w}")
            notes += 1
    if full and chunk and chunk[0]['id'].startswith('n'):
        seen = {}
        for unit in chunk:
            ru = out.get(unit['id'])
            if isinstance(ru, str):
                seen.setdefault(ru.casefold(), {})[unit['en'].casefold()] = unit['id']
        for ru, sources in seen.items():
            if len(sources) > 1:
                print(f"{', '.join(sources.values())}: warning different names got the same translation: {ru}")
                notes += 1
    extra = set(out) - {u['id'] for u in chunk}
    if extra:
        print('Unknown ids:', sorted(extra)[:10])
        problems += 1
    print(f'RESULT: {len(chunk)} units, {problems} errors, {notes} warnings')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
