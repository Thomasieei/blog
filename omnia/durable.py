import sqlite3, hashlib, os
from pathlib import Path

def snapshot(source,destination):
    source,destination=Path(source),Path(destination)
    if not source.is_file(): raise FileNotFoundError(source)
    if source.resolve()==destination.resolve(): raise ValueError("same path")
    destination.parent.mkdir(parents=True,exist_ok=True)
    tmp=destination.with_suffix(".tmp")
    with sqlite3.connect(source) as src, sqlite3.connect(tmp) as dst:
        src.backup(dst)
        if dst.execute("PRAGMA integrity_check").fetchone()[0]!="ok": raise ValueError("invalid database")
    os.replace(tmp,destination)
    return hashlib.sha256(destination.read_bytes()).hexdigest()

def restore(source,destination,digest):
    source=Path(source)
    if hashlib.sha256(source.read_bytes()).hexdigest()!=digest: raise ValueError("checksum mismatch")
    return snapshot(source,destination)
