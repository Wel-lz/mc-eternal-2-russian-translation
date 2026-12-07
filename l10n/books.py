"""File-based guides: Patchouli and Mantle JSON pages, Citadel text pages, AE2 guide markdown.

Translated copies are placed in the resource pack under the original path, so the mod JARs stay untouched.
Books whose text lives in language keys (Botania, Hex Casting, Ars Nouveau, Occultism, ...) are handled by the
language processor; this module only records which keys they reference.
"""
import json
import re
from pathlib import Path

from common import read_json

BOOK_JSON = re.compile(r'assets/[^/]+/(?:patchouli_books/[^/]+/en_us/.+|books?/(?:[^/]+/)*en_us/.+)\.json$')
BOOK_TXT = re.compile(r'assets/(?:alexsmobs|alexscaves|cloudstorage|citadel)/books?/(?:[^/]+/)*en_us/.+\.txt$'
                      r'|assets/iceandfire/lang/bestiary/en_us_0/(?!example\.txt$)[^/]+\.txt$')
GUIDE_MD = re.compile(r'assets/[^/]+/ae2guide/.+\.md$')
TEXT_FIELD = re.compile(r'^(?:name|title|subtitle|description|landing_text|header|caption|link_text|tooltip|extraText|'
                        r'effects|text\d*|\w*_text\d*|note)$')
ID_LIKE = re.compile(r'^[#$@]?[A-Za-z0-9_.:/#\-\[\]=,]+$')
SKIP_BOOKS = re.compile(r'assets/(?:mantle/books/test|modonomicon|patchouli)/')
TITLES = json.loads((Path(__file__).with_name('book_titles.json')).read_text('utf-8'))


def book_files(sources):
    seen = {}
    for jar, nested, path, data in sources.blobs('assets/%'):
        if SKIP_BOOKS.match(path):
            continue
        if BOOK_JSON.match(path) or BOOK_TXT.match(path) or GUIDE_MD.match(path):
            seen[path] = data          # a later JAR wins, as in the game's resource stack
    return seen


def collect_refs(sources):
    """Language keys referenced from book JSON files; they are translated through the language tables."""
    refs = set()

    def walk(node, key=None):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, k)
        elif isinstance(node, list):
            for v in node:
                walk(v, key)
        elif isinstance(node, str) and key and TEXT_FIELD.match(key) and node in sources.en:
            refs.add(node)

    for path, data in book_files(sources).items():
        if path.endswith('.json'):
            try:
                walk(read_json(data))
            except (ValueError, UnicodeError):
                pass
    return refs


def books(sources, names, tr, out):
    for path, data in sorted(book_files(sources).items()):
        if path.endswith('.json'):
            try:
                obj = read_json(data)
            except (ValueError, UnicodeError):
                out.report['book_parse_error'].append(path)
                continue
            changed = [False]
            flat = path.endswith('/language.json')

            def value(text, where):
                if not re.search('[A-Za-z]{2}', text) or text in sources.en or names.is_name(text):
                    return text
                if ID_LIKE.match(text) and ' ' not in text:
                    # One-word strings are usually ids. Generic one-word page titles of Patchouli books are
                    # translated from a hand-made list; one-word object names are not in it and stay English.
                    if '/patchouli_books/' in path and where.rsplit('#', 1)[-1] in ('name', 'title') and text in TITLES:
                        out.count['book_titles'] += 1
                        changed[0] = True
                        return TITLES[text]
                    return text
                out.count['book_strings'] += 1
                ru = tr(text, 'bookf', where)
                if ru and ru != text:
                    changed[0] = True
                    return ru
                return text

            def walk(node, key=None):
                if isinstance(node, dict):
                    return {k: walk(v, k) for k, v in node.items()}
                if isinstance(node, list):
                    return [walk(v, key) for v in node]
                if isinstance(node, str) and key and (flat or TEXT_FIELD.match(key)):
                    return value(node, f'{path}#{key}')
                return node

            new = walk(obj)
            if changed[0]:
                out.pack_files[path] = (json.dumps(new, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
                out.count['book_files'] += 1
        else:
            try:
                text = data.decode('utf-8-sig')
            except UnicodeError:
                out.report['book_parse_error'].append(path)
                continue
            if not re.search('[A-Za-z]{3}', text):
                continue
            out.count['book_pages'] += 1
            ru = tr(text, 'guide' if path.endswith('.md') else 'booktxt', path)
            if ru and ru != text:
                ru = ru.replace('\r\n', '\n')
                if '\r\n' in text:                 # keep the line-ending style of the source page
                    ru = ru.replace('\n', '\r\n')
                out.pack_files[path] = ru.encode('utf-8')
                out.count['book_files'] += 1
