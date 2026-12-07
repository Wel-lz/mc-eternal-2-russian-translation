"""Shared paths and helpers for the MC Eternal 2 selective localisation pipeline."""
import json
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTANCE = ROOT / 'instance'          # junction to the CurseForge instance (lives on the game PC)
WORK = ROOT / 'work'                  # durable intermediate data (units, translations, reports)
DIST = ROOT / 'dist'                  # build output


_CACHE = None


def cache_path():
    """Local (non-network) cache database: --cache PATH on the command line (remembered for the whole run)."""
    global _CACHE
    if _CACHE is None:
        if '--cache' not in sys.argv:
            raise SystemExit('pass --cache <path to the local cache.sqlite>')
        i = sys.argv.index('--cache')
        _CACHE = Path(sys.argv[i + 1])
        del sys.argv[i:i + 2]
    return _CACHE


def open_cache(path=None):
    db = sqlite3.connect(path or cache_path())
    db.execute('create table if not exists names (jar text, nested text, path text, size int)')
    db.execute('create table if not exists blobs (jar text, nested text, path text, data blob, primary key (jar, nested, path))')
    db.execute('create table if not exists files (root text, path text, data blob, primary key (root, path))')
    return db


def read_json(raw):
    """Lenient JSON reader: BOM, control characters, comments and trailing commas occur in mod files."""
    s = raw.decode('utf-8-sig') if isinstance(raw, (bytes, bytearray)) else raw
    try:
        return json.loads(s, strict=False)
    except ValueError:
        s = re.sub(r'(?m)^\s*//[^\n]*', '', s)
        s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
        s = re.sub(r',\s*([}\]])', r'\1', s)
        return json.loads(s, strict=False)


def dump_json(path, obj, indent=2):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=indent) + '\n', encoding='utf-8')
