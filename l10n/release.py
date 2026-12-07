"""Pack the built localisation into one archive for manual installation (no Python needed by the player).

Usage: python l10n/release.py
Reads dist/manifest.json and writes dist/release/MC-Eternal-2-RU-full.zip: the archive mirrors the instance folder
(resourcepacks/, config/, kubejs/), so unpacking it into the instance with replacement installs everything.
"""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
NAME = 'MC-Eternal-2-RU-full.zip'
NOTE = 'MCE2-RU-Localization-README.txt'

NOTE_TEXT = '''Русификатор MC Eternal 2 (выборочный перевод)
https://github.com/Wel-lz/mc-eternal-2-russian-translation

Для сборки MC Eternal 2 версии 1.3.1 (Minecraft 1.20.1, Forge).

УСТАНОВКА
1. Закрой игру.
2. Открой папку экземпляра сборки (в приложении CurseForge: правой кнопкой по сборке -> Open Folder).
3. Сохрани копии папок config/ftbquests/quests и kubejs/data: они понадобятся, если захочешь
   вернуть английские тексты.
4. Распакуй этот архив в папку экземпляра с заменой файлов. Папки resourcepacks, config и kubejs
   из архива должны лечь поверх одноимённых папок сборки.
5. Запусти игру: Options -> Resource Packs, перенеси MCE2-RU-Localization.zip в правую колонку
   и подними на самый верх. Нажми Done.
6. Язык игры оставь English (US): перевод подменяет английские тексты, а названия предметов
   и интерфейс намеренно остаются английскими.

ЧТО ЗАМЕНЯЕТСЯ
- resourcepacks/MCE2-RU-Localization.zip - новый файл (ресурс-пак с переводом);
- config/ftbquests/quests - 9 файлов квестов;
- kubejs/data - 54 файла: достижения, дерево навыков Pufferfish Skills, пояснения титулов.
JAR-файлы модов, миры и прогресс не затрагиваются.

УДАЛЕНИЕ
Отключи ресурс-пак в Options -> Resource Packs. Чтобы вернуть английские тексты в квестах
и дереве навыков, верни на место сохранённые копии папок config/ftbquests/quests и kubejs/data.

При игре на сервере папки config и kubejs/data читает сервер: файлы из них нужно положить на сервер,
ресурс-пак - каждому игроку.
'''


def main():
    manifest = json.loads((DIST / 'manifest.json').read_text('utf-8'))
    pack = manifest['resource_pack']['file']
    target = DIST / 'release' / NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr(NOTE, NOTE_TEXT.replace('\n', '\r\n').encode('utf-8-sig'))
        data = (DIST / pack).read_bytes()
        assert hashlib.sha256(data).hexdigest() == manifest['resource_pack']['sha256'], 'resource pack does not match the manifest'
        z.writestr(zipfile.ZipInfo('resourcepacks/' + pack), data)      # already compressed: stored as is
        for rel, digest in sorted(manifest['overrides'].items()):
            data = (DIST / 'overrides' / rel).read_bytes()
            assert hashlib.sha256(data).hexdigest() == digest, f'{rel} does not match the manifest'
            z.writestr(rel, data)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        print(target, len(z.namelist()), 'entries,', target.stat().st_size, 'bytes, sha256',
              hashlib.sha256(target.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
