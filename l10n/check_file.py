"""Check translated guide/book pages that are handled as whole files.

Usage: python check_file.py <id> [<id> ...]     (ids from work/chunks/files/index.json)
The source is work/chunks/files/<id>.<ext>, the translation work/out/files/<id>.<ext>.

       python check_file.py --full <id> ...     full variant: work/full/chunks/files and work/full/out/files;
The names listed in <id>.gloss.json must then be Russian in the result (see TRANSLATOR_FULL.md).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'work/chunks/files'
OUT = ROOT / 'work/out/files'
FULL = False


def configure(full):
    global SRC, OUT, FULL
    FULL = full
    SRC = ROOT / ('work/full/chunks/files' if full else 'work/chunks/files')
    OUT = ROOT / ('work/full/out/files' if full else 'work/out/files')


def check_names(ru, kind, gloss):
    """Full variant: the object names of the glossary must not stay English outside tags, links and code."""
    body = TAG.sub(' ', LINK.sub(' ', ru))
    if kind == 'md':
        body = re.sub(r'(?s)^---.*?---', ' ', body)
        body = re.sub(r'`[^`\n]*`', ' ', body)
    for name in sorted(gloss.get('keep', []), key=len, reverse=True):
        body = body.replace(name, ' ')
    left = [f'{name} ({target})' for name, target in gloss.get('gloss', {}).items()
            if re.search(r'(?<![A-Za-z])' + re.escape(name) + r'(?![A-Za-z])', body)]
    return [f'English names left (Russian name in brackets): {left[:12]}'] if left else []
CYR = re.compile('[А-Яа-яЁё]')
TAG = re.compile(r'<[^<>\n]+>')
LINK = re.compile(r'\]\([^)\n]*\)')
CODE = re.compile('§.')
MIXED = re.compile(r"[A-Za-z]{2,}['’]?[А-Яа-яЁё]+|[А-Яа-яЁё]+[A-Za-z]{2,}")


def frontmatter(text):
    m = re.match(r'---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if not m:
        return None
    return [re.sub(r'^(\s*title:).*$', r'\1', line) for line in m[1].splitlines()]


def diff(a, b):
    ca, cb = Counter(a), Counter(b)
    return list((ca - cb).elements())[:5], list((cb - ca).elements())[:5]


def check_text(en, ru, kind):
    errors, warnings = [], []
    if not ru.strip():
        return ['empty translation'], warnings
    if not CYR.search(ru):
        errors.append('no Russian text')
    for label, pattern in (('tags', TAG), ('link targets', LINK), ('format codes', CODE)):
        missing, extra = diff(pattern.findall(en), pattern.findall(ru))
        if missing or extra:
            errors.append(f'{label} differ: missing {missing} extra {extra}')
    if kind == 'md':
        if frontmatter(en) != frontmatter(ru):
            errors.append('the YAML header between the --- lines must be identical except for the value of title:')
        head = re.match(r'---\r?\n(.*?)\r?\n---\r?\n', ru, re.S)
        for line in (head[1].splitlines() if head else []):
            m = re.match(r'\s*title:\s*(.*)$', line)
            if m and re.search(r':(\s|$)| #', m[1]) and not re.fullmatch(r'"[^"]*"|\'[^\']*\'', m[1].strip()):
                errors.append(f'title contains a colon or " #": wrap the value in double quotes ({m[1].strip()[:50]})')
        if en.count('`') != ru.count('`'):
            errors.append(f'backtick count differs: {en.count("`")} vs {ru.count("`")}')
        he, hr = len(re.findall(r'(?m)^#+ ', en)), len(re.findall(r'(?m)^#+ ', ru))
        if he != hr:
            errors.append(f'heading count differs: {he} vs {hr}')
    else:
        lead = lambda t: len(t) - len(t.lstrip('\r\n \t'))
        if en[:lead(en)].count('\n') != ru[:lead(ru)].count('\n'):
            errors.append('the number of blank lines at the top of the file must be preserved')
        le, lr = len(en.splitlines()), len(ru.splitlines())
        if le != lr:
            errors.append(f'line count differs: {le} in source, {lr} in translation (keep one output line per source line)')
        else:
            indent = lambda line: line[:len(line) - len(line.lstrip(' 	'))]
            bad = [i + 1 for i, (x, y) in enumerate(zip(en.splitlines(), ru.splitlines())) if indent(x) != indent(y)]
            if bad:
                errors.append(f'indentation at the start of the line differs from the source in lines {bad[:8]}')
    body = TAG.sub(' ', LINK.sub(' ', ru))
    body = re.sub(r'(?s)^---.*?---', ' ', body) if kind == 'md' else body
    mixed = MIXED.findall(body)
    if mixed:
        errors.append(f'Russian letters glued to an English word: {mixed[:4]}')
    de = sorted(re.findall(r'\d+(?:\.\d+)?', TAG.sub(' ', en)))
    dr = sorted(re.findall(r'\d+(?:\.\d+)?', TAG.sub(' ', ru)))
    if de != dr:
        warnings.append('numbers differ')
    if not (0.5 <= len(ru) / max(1, len(en)) <= 2.2):
        warnings.append(f'length ratio {len(ru) / len(en):.2f}')
    return errors, warnings


BESTIARY_WIDTH = 35     # the longest line of the mod's own Russian pages; the game does not wrap these lines


def check_bestiary(ru, ref):
    """Ice and Fire bestiary: the page is drawn line by line (20 lines per side, no wrapping) and pictures are placed
    by the <...> lines, so the translation must keep the line grid of the reference page <id>.ref.txt."""
    errors, warnings = [], []
    if not CYR.search(ru):
        return ['no Russian text'], warnings
    a = ref.replace('\r\n', '\n').rstrip('\n').split('\n')
    b = ru.replace('\r\n', '\n').rstrip('\n').split('\n')
    if len(b) > len(a):
        return [f'too many lines: {len(a)} in the reference page, {len(b)} in the result (keep the same line grid)'], warnings
    b += [''] * (len(a) - len(b))           # a shorter last paragraph is fine; anything else shows up as a grid error
    if len(''.join(b)) < 0.6 * len(''.join(a)):
        warnings.append('the result is much shorter than the reference page: is a paragraph missing?')
    for i, (x, y) in enumerate(zip(a, b), 1):
        if '<' in x or '>' in x:
            if x.rstrip() != y.rstrip():
                errors.append(f'line {i}: a <...> line must be copied from the reference page unchanged')
            continue
        if '<' in y or '>' in y:
            errors.append(f'line {i}: unexpected <...> line')
        elif not x.strip():
            if y.strip():
                errors.append(f'line {i}: must stay empty (space reserved for a picture or a paragraph break)')
        else:
            if len(y.rstrip()) > BESTIARY_WIDTH:
                errors.append(f'line {i}: {len(y.rstrip())} characters, the limit is {BESTIARY_WIDTH}: {y.rstrip()}')
            if y.strip() and len(x) - len(x.lstrip(' ')) != len(y) - len(y.lstrip(' ')):
                errors.append(f'line {i}: keep the spaces at the start of the line as in the reference page')
            if re.search(r'\b[a-z]{2,} [a-z]{2,} [a-z]{2,}\b', y):
                warnings.append(f'line {i} looks untranslated: {y.strip()}')
    mixed = MIXED.findall(' '.join(l for l in b if '<' not in l))
    if mixed:
        errors.append(f'Russian letters glued to an English word: {mixed[:4]}')
    if re.search(r'(?i)(?<![а-яё])(?:вы|вас|вам|вами|ваш\w*)(?![а-яё])', ' '.join(b)):
        warnings.append('formal address (вы/ваш) found: the project uses «ты» or impersonal wording')
    return errors[:12], warnings[:8]


def check_id(uid, index):
    info = index[uid]
    name = uid + info['ext']
    en = (SRC / name).read_bytes().decode('utf-8-sig')
    out = OUT / name
    if not out.exists():
        return ['MISSING: translation file not written'], []
    try:
        ru = out.read_bytes().decode('utf-8-sig')
    except UnicodeError:
        return ['translation is not valid UTF-8'], []
    if info.get('layout') == 'bestiary':
        return check_bestiary(ru, (SRC / (uid + '.ref.txt')).read_bytes().decode('utf-8-sig'))
    kind = 'md' if info['ext'] == '.md' else 'txt'
    errors, warnings = check_text(en, ru, kind)
    if FULL and (SRC / (uid + '.gloss.json')).exists():
        errors += check_names(ru, kind, json.loads((SRC / (uid + '.gloss.json')).read_text('utf-8')))
    return errors, warnings


def main():
    configure('--full' in sys.argv)
    ids = [a for a in sys.argv[1:] if a != '--full']
    index = json.loads((SRC / 'index.json').read_text('utf-8'))
    bad = 0
    for uid in ids:
        if uid not in index:
            print(f'{uid}: unknown id')
            bad += 1
            continue
        errors, warnings = check_id(uid, index)
        for e in errors:
            print(f'{uid}: ERROR {e}')
        for w in warnings:
            print(f'{uid}: warning {w}')
        bad += bool(errors)
    print(f'RESULT: {len(ids)} files, {bad} with errors')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
