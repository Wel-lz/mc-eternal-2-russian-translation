"""Checks shared by the translator-side chunk checker and the merge step."""
import re

from tm import tokens

CYR = re.compile('[А-Яа-яЁё]')
CODES = re.compile(r'&#[0-9A-Fa-f]{6}|&[0-9a-fk-or]|§[0-9a-fk-orx]|</?[A-Za-z][^<>\n]{0,120}>|\$\([^)]*\)|%(?:\d+\$)?[sdf]|\{[^{}\n]*\}|\]\([^)\n]*\)')
MIXED = re.compile(r"[A-Za-z]{2,}['’]?[А-Яа-яЁё]+|[А-Яа-яЁё]+[A-Za-z]{2,}")
DIGITS = re.compile(r'\d+(?:[.,]\d+)?')


LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z'’-]{2,}")


def check_full(unit, ru):
    """Extra checks of the full variant: glossary names must be Russian, only the names in keep stay English."""
    errors, warnings = [], []
    body = CODES.sub(' ', ru)
    for name in sorted(unit.get('keep', []), key=len, reverse=True):
        body = body.replace(name, ' ')
    for name, target in unit.get('gloss', {}).items():
        if re.search(r'(?<![A-Za-z])' + re.escape(name) + r'(?![A-Za-z])', body):
            errors.append(f'English name left: {name} (Russian name: {target})')
    left = LATIN_WORD.findall(body)
    if left and not errors:
        warnings.append(f'Latin text left: {left[:6]}')
    return errors, warnings


def check(unit, ru, full=False):
    """Return (errors, warnings) for one translated unit."""
    en = unit['en']
    errors, warnings = [], []
    if not isinstance(ru, str) or not ru.strip():
        return ['empty translation'], warnings
    if full:
        errors, warnings = check_full(unit, ru)
    te, tr = tokens(en), tokens(ru)
    if te != tr:
        missing = list(te)
        extra = []
        for t in tr:
            if t in missing:
                missing.remove(t)
            else:
                extra.append(t)
        errors.append(f'formatting tokens differ: missing {missing[:6]} extra {extra[:6]}')
    if en[:len(en) - len(en.lstrip(' '))] != ru[:len(ru) - len(ru.lstrip(' '))] or \
            en[len(en.rstrip(' ')):] != ru[len(ru.rstrip(' ')):]:
        errors.append('leading/trailing spaces differ from the source')
    if en.count('_') % 2 == 0 and en.count('_') >= 2 and ru.count('_') != en.count('_'):
        errors.append(f'underscore emphasis markers differ: {en.count("_")} in source, {ru.count("_")} in translation')
    plain = CODES.sub(' ', ru)
    mixed = MIXED.findall(plain)
    if mixed:
        errors.append(f'Russian letters glued to an English word: {mixed[:4]}')
    cjk = r'[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]'
    if re.search(cjk, ru) and not re.search(cjk, en):
        errors.append('unexpected CJK characters')
    words = re.findall(r"[a-z]{3,}", CODES.sub(' ', en))
    if not CYR.search(ru) and len(words) >= 4 and not full:
        warnings.append('no Russian text: fine only if the whole string is a name')
    for name in unit.get('keep', []):
        if name.casefold() not in ru.casefold():
            warnings.append(f'name not kept verbatim: {name}')
    norm = lambda t: sorted(d.replace(',', '.') for d in DIGITS.findall(CODES.sub(' ', t)))
    de, dr = norm(en), norm(ru)
    if de != dr:
        warnings.append(f'numbers differ: {de[:6]} vs {dr[:6]}')
    if len(en) > 40 and not (0.45 <= len(ru) / len(en) <= 2.6):
        warnings.append(f'length ratio {len(ru) / len(en):.2f}')
    run = re.findall(r"(?:\b[a-z]{2,}\b[ ,]+){4,}", plain)
    if run:
        warnings.append(f'possible untranslated fragment: {run[0][:50]!r}')
    return errors, warnings
