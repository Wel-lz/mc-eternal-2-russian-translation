"""Install the built localisation into the game instance, or roll an installation back.

Usage:
  python l10n/install.py                 install the selective variant from dist/ into ./instance (backup first)
  python l10n/install.py --variant full  install the full variant (game language becomes Russian)
  python l10n/install.py --dry-run       show what would change
  python l10n/install.py --rollback      undo the most recent installation
  python l10n/install.py --rollback <backup folder name>
  python l10n/install.py --instance <path> ...    use this instance folder instead of ./instance

Only these places are touched: resourcepacks/<pack zip>, the files listed in the manifest of the variant (quest SNBT
files, skill tree JSON, advancement JSON overrides under kubejs/data) and two lines of options.txt: resourcePacks and
lang. Installing one variant over the other swaps them; a rollback returns the previous one.
Mod JARs and saves are never modified.
"""
import ctypes
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTANCE = ROOT / 'instance'
DIST = ROOT / 'dist'
BACKUPS = ROOT / 'backup'
OPTION = 'resourcePacks:'
VARIANTS = {'selective': ('manifest.json', 'overrides'), 'full': ('manifest_full.json', 'overrides_full')}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def game_running():
    """The running client keeps logs/latest.log open; an exclusive open then fails with a sharing violation."""
    log = INSTANCE / 'logs/latest.log'
    if not log.exists():
        return False
    kernel = ctypes.windll.kernel32
    kernel.CreateFileW.restype = ctypes.c_void_p
    handle = kernel.CreateFileW(str(log), 0x80000000, 0, None, 3, 0, None)   # GENERIC_READ, no sharing, OPEN_EXISTING
    if handle in (None, ctypes.c_void_p(-1).value):
        return True         # no exclusive access: assume the game (or another tool) holds the log
    kernel.CloseHandle(ctypes.c_void_p(handle))
    return False


def read_packs(text):
    for line in text.splitlines():
        if line.startswith(OPTION):
            return json.loads(line[len(OPTION):])
    raise ValueError('resourcePacks line not found in options.txt')


def write_packs(text, packs):
    value = json.dumps(packs, ensure_ascii=True, separators=(',', ':')).replace("'", '\\u0027')
    return '\n'.join(OPTION + value + ('\r' if line.endswith('\r') else '') if line.startswith(OPTION) else line
                     for line in text.split('\n'))


def read_lang(text):
    for line in text.splitlines():
        if line.startswith('lang:'):
            return line[5:].strip()
    return None


def write_lang(text, lang):
    return '\n'.join('lang:' + lang + ('\r' if line.endswith('\r') else '') if line.startswith('lang:') else line
                     for line in text.split('\n'))


def install(dry, variant='selective'):
    manifest_name, overrides = VARIANTS[variant]
    manifest = json.loads((DIST / manifest_name).read_text('utf-8'))
    pack = manifest['resource_pack']['file']
    language = manifest.get('language', 'en_us')
    others = ['file/' + json.loads((DIST / name).read_text('utf-8'))['resource_pack']['file']
              for key, (name, _) in VARIANTS.items() if key != variant and (DIST / name).exists()]
    assert sha(DIST / pack) == manifest['resource_pack']['sha256'], 'resource pack does not match the manifest'
    if game_running():
        raise SystemExit('The game appears to be running (logs/latest.log is locked). Close it and retry.')
    stamp = time.strftime('%Y%m%d-%H%M%S')
    backup, n = BACKUPS / stamp, 1
    while backup.exists():                  # never reuse a folder: it holds the record of another installation
        n += 1
        backup = BACKUPS / f'{stamp}-{n}'
    stamp = backup.name
    record = {'created': stamp, 'variant': variant, 'pack': pack, 'restored_files': [], 'created_files': [],
              'options_entry': 'file/' + pack}
    plan = [('resourcepacks/' + pack, DIST / pack)]
    for rel, digest in manifest['overrides'].items():
        src = DIST / overrides / rel
        assert sha(src) == digest, f'{rel} does not match the manifest'
        plan.append((rel, src))
    changed = 0
    for rel, src in plan:
        target = INSTANCE / rel
        if target.exists():
            if sha(target) == sha(src):
                continue
            record['restored_files'].append({'path': rel, 'sha256': sha(target)})
            if not dry:
                keep = backup / 'files' / rel
                keep.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, keep)
        else:
            record['created_files'].append(rel)
        changed += 1
        if not dry:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)
            assert sha(target) == sha(src), f'copy verification failed: {rel}'
    options = INSTANCE / 'options.txt'
    text = options.read_bytes().decode('utf-8')
    packs = read_packs(text)
    entry = 'file/' + pack
    wanted = [p for p in packs if p not in others]
    if entry not in wanted:                 # take the place of the other variant, otherwise go last
        place = next((i for i, p in enumerate(packs) if p in others), len(wanted))
        wanted.insert(min(place, len(wanted)), entry)
    lang = read_lang(text)
    record['options_changed'] = wanted != packs or lang != language
    record['options'] = {'packs_before': packs, 'packs_after': wanted, 'lang_before': lang, 'lang_after': language}
    if record['options_changed'] and not dry:
        backup.mkdir(parents=True, exist_ok=True)
        shutil.copy2(options, backup / 'options.txt')
        options.write_bytes(write_lang(write_packs(text, wanted), language).encode('utf-8'))
        check = options.read_bytes().decode('utf-8')
        assert read_packs(check) == wanted and read_lang(check) == language
    print(f'{"would change" if dry else "changed"}: {changed} files '
          f'({len(record["restored_files"])} replaced, {len(record["created_files"])} new), '
          f'options.txt {"updated" if record["options_changed"] else "already set"}'
          f' (resource pack {entry}, language {lang} -> {language})')
    if not dry and (changed or record['options_changed']):
        backup.mkdir(parents=True, exist_ok=True)
        (backup / 'install.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), 'utf-8')
        print('backup:', backup)
    elif not dry:
        print('nothing to do: the instance already matches dist/')


def rollback(name):
    """Without a name every installation that is still active is undone, newest first: the instance returns to the
    state it had before the first of them."""
    if game_running():
        raise SystemExit('The game appears to be running (logs/latest.log is locked). Close it and retry.')
    if name is None:
        candidates = sorted(p for p in BACKUPS.iterdir() if (p / 'install.json').exists() and not (p / 'rolled_back').exists())
        if not candidates:
            raise SystemExit('nothing to roll back')
        for backup in reversed(candidates):
            rollback_one(backup)
    else:
        rollback_one(BACKUPS / name)


def rollback_one(backup):
    record = json.loads((backup / 'install.json').read_text('utf-8'))
    for item in record['restored_files']:
        shutil.copyfile(backup / 'files' / item['path'], INSTANCE / item['path'])
        assert sha(INSTANCE / item['path']) == item['sha256'], item['path']
    for rel in record['created_files']:
        target = INSTANCE / rel
        if target.exists():
            target.unlink()
        parent = target.parent
        while parent != INSTANCE and parent.exists() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent
    if record.get('options_changed'):
        options = INSTANCE / 'options.txt'
        text = options.read_bytes().decode('utf-8')
        packs, entry, before = read_packs(text), record['options_entry'], record.get('options')
        if before:                          # put back the pack list and the language this installation replaced
            place = packs.index(entry) if entry in packs else len(packs)
            gone = [p for p in before['packs_before'] if p not in before['packs_after'] and p not in packs]
            if entry not in before['packs_before']:
                packs = [p for p in packs if p != entry]
            packs[place:place] = gone
            if before['lang_before'] and read_lang(text) == before['lang_after']:
                text = write_lang(text, before['lang_before'])
        else:
            packs = [p for p in packs if p != entry]
        options.write_bytes(write_packs(text, packs).encode('utf-8'))
    (backup / 'rolled_back').write_text(time.strftime('%Y%m%d-%H%M%S'), 'utf-8')
    print(f'rolled back {backup.name}: {len(record["restored_files"])} files restored, '
          f'{len(record["created_files"])} removed, options.txt entry removed: {record.get("options_changed")}')


if __name__ == '__main__':
    if '--instance' in sys.argv:
        i = sys.argv.index('--instance')
        INSTANCE = Path(sys.argv[i + 1]).resolve()
        del sys.argv[i:i + 2]
        if not (INSTANCE / 'options.txt').exists():
            raise SystemExit(f'{INSTANCE} does not look like a game instance: options.txt not found')
    if '--rollback' in sys.argv:
        i = sys.argv.index('--rollback')
        rollback(sys.argv[i + 1] if len(sys.argv) > i + 1 else None)
    else:
        variant = sys.argv[sys.argv.index('--variant') + 1] if '--variant' in sys.argv else 'selective'
        if variant not in VARIANTS:
            raise SystemExit(f'unknown variant {variant}: use selective or full')
        install('--dry-run' in sys.argv, variant)
