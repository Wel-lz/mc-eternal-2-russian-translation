"""Step 2: copy the text sources needed for localisation from the mod JARs into the local cache.

Usage: python l10n/cache_pull.py --cache <local sqlite path>
"""
import io
import re
import time
import zipfile
from collections import defaultdict

from common import INSTANCE, open_cache

OTHER_LOCALE = re.compile(r'/(?!en_us|ru_ru)[a-z]{2,3}_[a-z]{2}(?:_\d+)?/')
WANT = re.compile(r'''(?x)
    META-INF/mods\.toml
  | assets/[^/]+/lang/(?:en_us|ru_ru)\.json
  | data/[^/]+/advancements/.+\.json
  | (?:assets|data)/[^/]+/patchouli_books/.+\.json
  | assets/[^/]+/books?/.+\.(?:json|txt|md)
  | assets/[^/]+/ae2guide/.+\.md
  | data/[^/]+/modonomicon/.+\.json
  | data/[^/]+/info/.+\.xml
  | assets/[^/]+/lang/bestiary/(?:en_us|ru_ru)_\d+/.+\.txt
  | assets/[^/]+/tips/.+\.json
  | data/[^/]+/colony/quests/.+\.json
  | data/[^/]+/titles/.+\.json
  | assets/[^/]+/(?:guide|guides|manual|docs)/.+\.(?:json|txt|md)
  | dev/latvian/mods/kubejs/.*(?:Pack|Resource).*\.class
''')


def main():
    db = open_cache()
    wanted = defaultdict(list)
    for jar, nested, path in db.execute('select jar, nested, path from names'):
        if WANT.fullmatch(path) and not OTHER_LOCALE.search(path):
            wanted[(jar, nested)].append(path)
    have = {(j, n, p) for j, n, p in db.execute('select jar, nested, path from blobs')}
    t = time.time()
    count = 0
    byjar = defaultdict(dict)
    for (jar, nested), paths in wanted.items():
        byjar[jar][nested] = paths
    for n, (jar, groups) in enumerate(sorted(byjar.items())):
        with zipfile.ZipFile(INSTANCE / 'mods' / jar) as z:
            for nested, paths in groups.items():
                src = zipfile.ZipFile(io.BytesIO(z.read(nested))) if nested else z
                for p in paths:
                    if (jar, nested, p) in have:
                        continue
                    db.execute('insert or replace into blobs values (?,?,?,?)', (jar, nested, p, src.read(p)))
                    count += 1
        if n % 50 == 0:
            db.commit()
            print(n, len(byjar), jar, count, round(time.time() - t), 's', flush=True)
    db.commit()
    print('pulled', count, 'entries in', round(time.time() - t), 's')


if __name__ == '__main__':
    main()
