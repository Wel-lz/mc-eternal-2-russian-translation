"""Translation memory: source English string -> Russian, layered from work/tm/*.json (later files win)."""
import json
import re

from common import WORK, dump_json

TOKEN = re.compile(
    r'&#[0-9A-Fa-f]{6}|&[0-9a-fk-or]|§[0-9a-fk-orx]|</?[A-Za-z][^<>\n]{0,120}>|%(?:\d+\$)?[sdf]|%%|\$\([^)]*\)|'
    r'\{[^{}\n]*\}|\]\([^)\n]*\)|\\n|\n|\[#\]|#\[[^\]]*\]|/\$')


def tokens(text):
    return sorted(TOKEN.findall(text))


def load():
    table = {}
    for path in sorted((WORK / 'tm').glob('*.json')):
        table.update(json.loads(path.read_text('utf-8')))
    return table


class Recorder:
    """Collects strings that need translation; behaves as tr() returning the TM hit or None."""

    def __init__(self, table=None):
        self.table = table if table is not None else load()
        self.units = {}     # (cls, src) -> dict
        self.hits = 0
        self.misses = 0

    def __call__(self, src, cls, ctx='', native=None, ref=None):
        ru = self.table.get(src)
        if ru is not None:
            self.hits += 1
            return ru
        self.misses += 1
        unit = self.units.setdefault(src, {'cls': cls, 'src': src, 'ctx': ctx, 'n': 0})
        unit['n'] += 1
        if native and 'native' not in unit:
            unit['native'] = native
        if ref and 'ref' not in unit:
            unit['ref'] = ref
        return None
