"""Validate translator results and fold the accepted ones into the translation memory.

Usage: python l10n/merge.py
"""
import json
from collections import defaultdict

from common import WORK, dump_json
from validate import check


def main():
    summary = {}
    for cls_dir in sorted((WORK / 'chunks').iterdir()):
        if not cls_dir.is_dir():
            continue
        cls = cls_dir.name
        accepted, rejected, warned, pending = {}, [], [], []
        for chunk_path in sorted(cls_dir.glob('*.json')):
            out_path = WORK / 'out' / cls / chunk_path.name
            chunk = json.loads(chunk_path.read_text('utf-8'))
            if not out_path.exists():
                pending.append(chunk_path.name)
                continue
            try:
                out = json.loads(out_path.read_text('utf-8'))
            except ValueError as e:
                rejected.append({'chunk': chunk_path.name, 'error': f'invalid JSON: {e}'})
                pending.append(chunk_path.name)
                continue
            for unit in chunk:
                ru = out.get(unit['id'])
                if ru is None:
                    rejected.append({'id': unit['id'], 'chunk': chunk_path.name, 'en': unit['en'], 'error': ['missing']})
                    continue
                errors, warnings = check(unit, ru)
                if errors:
                    rejected.append({'id': unit['id'], 'chunk': chunk_path.name, 'en': unit['en'], 'ru': ru, 'error': errors,
                                     'keep': unit.get('keep', []), 'ctx': unit['ctx']})
                    continue
                accepted[unit['en']] = ru
                if warnings:
                    warned.append({'id': unit['id'], 'en': unit['en'], 'ru': ru, 'warn': warnings})
        if accepted:
            dump_json(WORK / f'tm/{"60" if cls == "fix" else "50"}_{cls}.json', accepted, indent=0)    # fixes outrank
        dump_json(WORK / f'reports/merge_{cls}.json', {'rejected': rejected, 'warned': warned, 'pending_chunks': pending})
        summary[cls] = dict(accepted=len(accepted), rejected=len(rejected), warned=len(warned), pending_chunks=len(pending))
        print(f'{cls:8} accepted={len(accepted):6} rejected={len(rejected):5} warned={len(warned):5} pending_chunks={len(pending)}')
    files_dir = WORK / 'chunks/files'
    if (files_dir / 'index.json').exists():
        import check_file
        index = json.loads((files_dir / 'index.json').read_text('utf-8'))
        accepted, rejected, pending = {}, [], 0
        for uid, info in index.items():
            name = uid + info['ext']
            if not (WORK / 'out/files' / name).exists():
                pending += 1
                continue
            errors, warnings = check_file.check_id(uid, index)
            if errors:
                rejected.append({'id': uid, 'path': info['path'], 'error': errors})
                continue
            en = (files_dir / name).read_bytes().decode('utf-8')
            accepted[en] = (WORK / 'out/files' / name).read_bytes().decode('utf-8-sig')
        if accepted:
            dump_json(WORK / 'tm/50_files.json', accepted, indent=0)
        dump_json(WORK / 'reports/merge_files.json', {'rejected': rejected})
        print(f'files    accepted={len(accepted):6} rejected={len(rejected):5} pending={pending}')
    return summary


if __name__ == '__main__':
    main()
