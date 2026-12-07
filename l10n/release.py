"""Pack the built localisation into archives for manual installation (no Python needed by the player).

Usage: python l10n/release.py [selective|full]      (both variants when no argument is given)

Reads the manifest of the variant and writes dist/release/MC-Eternal-2-RU-Selective.zip or
dist/release/MC-Eternal-2-RU-Full.zip. An archive mirrors the instance folder (resourcepacks/, config/, kubejs/),
so unpacking it into the instance with replacement installs everything.
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
NOTE = 'MCE2-RU-README.txt'
SITE = 'https://github.com/Wel-lz/mc-eternal-2-russian-translation'

HEAD = '''Русификатор MC Eternal 2 ({title})
{site}

Для сборки MC Eternal 2 версии 1.3.1 (Minecraft 1.20.1, Forge).

УСТАНОВКА
1. Закрой игру.
2. Открой папку экземпляра сборки (в приложении CurseForge: правой кнопкой по сборке -> Open Folder).
3. Сохрани копии папок config/ftbquests/quests и kubejs/data: они понадобятся, если захочешь
   вернуть английские тексты.
4. Распакуй этот архив в папку экземпляра с заменой файлов. Папки resourcepacks, config и kubejs
   из архива должны лечь поверх одноимённых папок сборки.
'''

STEPS = {
    'selective': '''5. Запусти игру: Options -> Resource Packs, перенеси {pack} в правую колонку
   и подними на самый верх. Нажми Done.
6. Язык игры оставь English (US): перевод подменяет английские тексты, а названия предметов
   и интерфейс намеренно остаются английскими.
''',
    'full': '''5. Запусти игру: Options -> Resource Packs, перенеси {pack} в правую колонку
   и подними на самый верх. Если там стоит выборочный вариант (MCE2-RU-Localization.zip),
   убери его в левую колонку. Нажми Done.
6. Options -> Language: выбери «Русский (Россия)». Полный вариант работает только с русским
   языком игры.

Поиск в JEI в этом варианте идёт по русским названиям. Чтобы искать и по английским, можно
поставить необязательный мод Untranslated Items: он показывает оба названия в подсказке предмета.
''',
}

TAIL = '''
ЧТО ЗАМЕНЯЕТСЯ
- resourcepacks/{pack} - новый файл (ресурс-пак с переводом);
- config/ftbquests/quests - файлов квестов: {quests};
- kubejs/data - файлов: {data} (достижения, дерево навыков Pufferfish Skills, пояснения титулов).
JAR-файлы модов, миры и прогресс не затрагиваются.

УДАЛЕНИЕ
Отключи ресурс-пак в Options -> Resource Packs{language}. Чтобы вернуть английские тексты в квестах
и дереве навыков, верни на место сохранённые копии папок config/ftbquests/quests и kubejs/data.

При игре на сервере папки config и kubejs/data читает сервер: файлы из них нужно положить на сервер,
ресурс-пак - каждому игроку.

Файлы квестов, достижений и навыков у двух вариантов разные: не смешивай их.
'''

VARIANTS = {
    'selective': {'manifest': 'manifest.json', 'overrides': 'overrides', 'name': 'MC-Eternal-2-RU-Selective.zip',
                  'title': 'выборочный вариант: тексты русские, названия и интерфейс английские', 'language': ''},
    'full': {'manifest': 'manifest_full.json', 'overrides': 'overrides_full', 'name': 'MC-Eternal-2-RU-Full.zip',
             'title': 'полный вариант: язык игры русский', 'language': ' и верни язык English (US)'},
}


def pack(variant):
    spec = VARIANTS[variant]
    manifest = json.loads((DIST / spec['manifest']).read_text('utf-8'))
    name = manifest['resource_pack']['file']
    paths = sorted(manifest['overrides'])
    note = (HEAD + STEPS[variant] + TAIL).format(
        title=spec['title'], site=SITE, pack=name, language=spec['language'],
        quests=sum(p.startswith('config/ftbquests/') for p in paths), data=sum(p.startswith('kubejs/data/') for p in paths))
    target = DIST / 'release' / spec['name']
    target.parent.mkdir(parents=True, exist_ok=True)
    stamp = (2020, 1, 1, 0, 0, 0)           # fixed timestamps: the same content always gives the same archive
    with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        info = zipfile.ZipInfo(NOTE, date_time=stamp)
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, note.replace('\n', '\r\n').encode('utf-8-sig'))
        data = (DIST / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == manifest['resource_pack']['sha256'], 'resource pack does not match the manifest'
        z.writestr(zipfile.ZipInfo('resourcepacks/' + name, date_time=stamp), data)      # already compressed: stored as is
        for rel in paths:
            data = (DIST / spec['overrides'] / rel).read_bytes()
            assert hashlib.sha256(data).hexdigest() == manifest['overrides'][rel], f'{rel} does not match the manifest'
            info = zipfile.ZipInfo(rel, date_time=stamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        print(target, len(z.namelist()), 'entries,', target.stat().st_size, 'bytes, sha256',
              hashlib.sha256(target.read_bytes()).hexdigest())


if __name__ == '__main__':
    for variant in sys.argv[1:] or VARIANTS:
        pack(variant)
