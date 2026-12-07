"""Step 1: index every entry name of every mod JAR (including nested jarjar JARs) and copy instance text files.

Usage: python l10n/cache_index.py --cache <local sqlite path>
"""
import io
import time
import zipfile

from common import INSTANCE, open_cache

TEXT_ROOTS = ['kubejs', 'config/ftbquests', 'patchouli_books', 'defaultconfigs']
TEXT_EXT = ('.json', '.js', '.snbt', '.txt', '.md', '.toml', '.mcmeta', '.lang', '.xml', '.properties')


def main():
    db = open_cache()
    db.execute('delete from names')
    t = time.time()
    jars = sorted((INSTANCE / 'mods').glob('*.jar'))
    rows = 0
    for n, jar in enumerate(jars):
        try:
            with zipfile.ZipFile(jar) as z:
                batch = [(jar.name, '', i.filename, i.file_size) for i in z.infolist() if not i.is_dir()]
                for i in z.infolist():
                    if i.filename.startswith('META-INF/jarjar/') and i.filename.endswith('.jar'):
                        try:
                            with zipfile.ZipFile(io.BytesIO(z.read(i))) as inner:
                                batch += [(jar.name, i.filename, j.filename, j.file_size) for j in inner.infolist() if not j.is_dir()]
                        except zipfile.BadZipFile:
                            print('bad nested', jar.name, i.filename)
        except zipfile.BadZipFile:
            print('bad jar', jar.name)
            continue
        db.executemany('insert into names values (?,?,?,?)', batch)
        rows += len(batch)
        if n % 100 == 0:
            print(n, jar.name, rows, round(time.time() - t), 's', flush=True)
    db.commit()
    print('indexed', len(jars), 'jars', rows, 'entries in', round(time.time() - t), 's', flush=True)

    db.execute('delete from files')
    count = 0
    for root in TEXT_ROOTS:
        base = INSTANCE / root
        if not base.exists():
            continue
        for p in base.rglob('*'):
            if p.is_file() and p.suffix.lower() in TEXT_EXT and p.stat().st_size < 20_000_000:
                db.execute('insert or replace into files values (?,?,?)', (root, p.relative_to(base).as_posix(), p.read_bytes()))
                count += 1
    for name in ('options.txt', 'manifest.json'):
        db.execute('insert or replace into files values (?,?,?)', ('', name, (INSTANCE / name).read_bytes()))
    for p in (INSTANCE / 'resourcepacks').glob('*.zip'):
        try:
            with zipfile.ZipFile(p) as z:
                for i in z.infolist():
                    if i.filename.endswith(('lang/en_us.json', 'lang/ru_ru.json', 'pack.mcmeta')):
                        db.execute('insert or replace into files values (?,?,?)', ('resourcepacks/' + p.name, i.filename, z.read(i)))
        except zipfile.BadZipFile:
            print('bad pack', p.name)
    db.commit()
    print('copied', count, 'instance text files in', round(time.time() - t), 's')


if __name__ == '__main__':
    main()
