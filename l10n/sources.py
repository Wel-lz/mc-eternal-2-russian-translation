"""Load English/Russian language tables and other sources from the local cache."""
import json
import re
import zipfile
from pathlib import Path

from common import open_cache, read_json

# Where the CurseForge app keeps the vanilla client (versions/ and assets/).
VANILLA_ROOTS = [Path.home() / 'curseforge/Install', Path.home() / 'curseforge/minecraft/Install']
LANG = re.compile(r'assets/([^/]+)/lang/(en_us|ru_ru)\.json')


def vanilla_root():
    for root in VANILLA_ROOTS:
        if (root / 'versions/1.20.1/1.20.1.jar').exists():
            return root
    raise FileNotFoundError('Minecraft 1.20.1 client jar not found')


def vanilla_lang():
    """Return (en, ru) vanilla tables for 1.20.1."""
    root = vanilla_root()
    with zipfile.ZipFile(root / 'versions/1.20.1/1.20.1.jar') as z:
        en = json.loads(z.read('assets/minecraft/lang/en_us.json'))
    meta = json.loads((root / 'versions/1.20.1/1.20.1.json').read_bytes())
    index = json.loads((root / 'assets/indexes' / (meta['assetIndex']['id'] + '.json')).read_bytes())
    h = index['objects']['minecraft/lang/ru_ru.json']['hash']
    ru = json.loads((root / 'assets/objects' / h[:2] / h).read_bytes())
    return en, ru


def vanilla_advancements():
    out = {}
    with zipfile.ZipFile(vanilla_root() / 'versions/1.20.1/1.20.1.jar') as z:
        for n in z.namelist():
            if re.fullmatch(r'data/[^/]+/advancements/.+\.json', n):
                out[n] = json.loads(z.read(n))
    return out


class Sources:
    def __init__(self, db=None):
        self.db = db or open_cache()
        self.en = {}        # key -> text (effective English, pack priority applied)
        self.origin = {}    # key -> (namespace, source label)
        self.ns = {}        # key -> set of namespaces whose en_us.json defines the key
        self.ru = {}        # key -> native Russian text
        self.base = {}      # key -> English text of the mod itself, before the modpack's own overrides
        self.kube_keys = set()
        self.bad = []
        ven, vru = vanilla_lang()
        for k, v in ven.items():
            self._put(k, v, 'minecraft', 'vanilla')
        self.ru.update({k: v for k, v in vru.items() if isinstance(v, str)})
        for jar, nested, path, data in self.db.execute(
                "select jar, nested, path, data from blobs where path like 'assets/%/lang/%' order by jar, nested"):
            m = LANG.fullmatch(path)
            if not m:
                continue
            try:
                table = read_json(data)
            except (ValueError, UnicodeError):
                self.bad.append((jar, nested, path))
                continue
            if not isinstance(table, dict):
                continue
            for k, v in table.items():
                if not isinstance(v, str):
                    continue
                if m[2] == 'en_us':
                    self._put(k, v, m[1], jar)
                else:
                    self.ru[k] = v
        for path, data in self.db.execute("select path, data from files where root='kubejs' and path like 'assets/%/lang/en_us.json'"):
            ns = path.split('/')[1]
            for k, v in read_json(data).items():
                if isinstance(v, str):
                    self._put(k, v, ns, 'kubejs')
                    self.kube_keys.add(k)
        options = self.file('', 'options.txt').decode('utf-8')
        active = json.loads(next(s for s in options.splitlines() if s.startswith('resourcePacks:'))[14:])
        self.active_packs = active
        for setting in active:
            if not setting.startswith('file/') or setting.startswith('file/MCE2-RU-'):
                continue                    # our own packs hold translations, not English sources
            for path, data in self.db.execute('select path, data from files where root=?', ('resourcepacks/' + setting[5:],)):
                m = LANG.fullmatch(path)
                if m and m[2] == 'en_us':
                    try:
                        table = read_json(data)
                    except (ValueError, UnicodeError):
                        self.bad.append(('resourcepack', setting, path))
                        continue
                    for k, v in table.items():
                        if isinstance(v, str):
                            self._put(k, v, m[1], setting)

    def native(self, key):
        """The mod's own Russian text of a key - unless the modpack replaced the English text it was made from
        (a renamed item, a rewritten tooltip): then the mod's Russian describes something the pack no longer says."""
        if key in self.base and self.base[key] != self.en.get(key):
            return None
        return self.ru.get(key)

    def _put(self, key, value, ns, label):
        if label != 'kubejs' and not label.startswith('file/'):
            self.base[key] = value
        self.en[key] = value
        self.origin[key] = (ns, label)
        self.ns.setdefault(key, set()).add(ns)

    def file(self, root, path):
        row = self.db.execute('select data from files where root=? and path=?', (root, path)).fetchone()
        return row[0] if row else None

    def files(self, root, like):
        return self.db.execute('select path, data from files where root=? and path like ?', (root, like)).fetchall()

    def blobs(self, like):
        return self.db.execute('select jar, nested, path, data from blobs where path like ? order by jar, nested, path', (like,)).fetchall()
