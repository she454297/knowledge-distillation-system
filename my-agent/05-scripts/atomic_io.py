"""Serialized batch writes with durable journal, rollback and explicit recovery.
No filesystem provides atomic visibility across multiple paths: readers must respect
the lock. A failed/incomplete batch never leaves a completed success marker.
"""
import json
import os
from pathlib import Path
import uuid
from kds_core import digest, inside

def replace(path,data):
    temp=path.with_name(path.name+".tmp-"+uuid.uuid4().hex)
    try:
        with temp.open("wb") as handle:
            handle.write(data);handle.flush();os.fsync(handle.fileno())
        os.replace(temp,path)
    finally:
        temp.unlink(missing_ok=True)

def transaction(root,changes,expected=None):
    folder=root/"04-processing/transactions"
    folder.mkdir(parents=True,exist_ok=True)
    lock=folder/"write.lock"
    journal=folder/"pending.json"
    with lock.open("x") as handle:
        handle.write(str(os.getpid()))
    try:
        if journal.exists():
            raise ValueError("Unfinished transaction: run verify_apply_evidence.py --recover")
        for rel,sha in (expected or {}).items():
            path=inside(root,rel)
            if not path.is_file() or digest(path.read_bytes())!=sha:
                raise ValueError("Input changed under lock: "+rel)
        rows=[]
        for rel,data in changes.items():
            path=inside(root,rel)
            before=path.read_bytes() if path.exists() else None
            if expected and rel in expected and digest(before or b"")!=expected[rel]:
                raise ValueError("Input changed: "+rel)
            rows.append({"path":rel,"before":before.hex() if before is not None else None,
                         "after":data.hex()})
        replace(journal,json.dumps(rows,ensure_ascii=False).encode())
        try:
            for row in rows:
                path=inside(root,row["path"]);path.parent.mkdir(parents=True,exist_ok=True)
                replace(path,bytes.fromhex(row["after"]))
        except BaseException:
            rollback(root,rows)
            journal.unlink()
            raise
        journal.unlink()
    finally:
        lock.unlink(missing_ok=True)

def rollback(root,rows):
    for row in reversed(rows):
        path=inside(root,row["path"])
        if row["before"] is None:
            path.unlink(missing_ok=True)
        else:
            replace(path,bytes.fromhex(row["before"]))

def recover(root):
    folder=root/"04-processing/transactions"
    journal=folder/"pending.json";lock=folder/"write.lock"
    if lock.exists():
        try:
            os.kill(int(lock.read_text()),0)
        except (OSError,ValueError):
            pass
        else:
            raise ValueError("Writer is still active; recovery refused")
    if journal.exists():
        rows=json.loads(journal.read_text(encoding="utf8"))
        # Do not overwrite post-crash user changes.
        for row in rows:
            path=inside(root,row["path"])
            current=path.read_bytes().hex() if path.exists() else None
            if current not in (row["before"],row["after"]):
                raise ValueError("Recovery conflict: "+row["path"])
        rollback(root,rows);journal.unlink()
    lock.unlink(missing_ok=True)
