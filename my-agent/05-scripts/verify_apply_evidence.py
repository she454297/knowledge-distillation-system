"""Dry-run first; validated review write-back with rollback and crash recovery.
Only review existing evidence; new sources/evidence enter through intake.
"""
import argparse,json,shutil,tempfile
from pathlib import Path
from kds_core import ROOT,evidence,reviews,jsonl,digest,unique
from verify_collect import fingerprints
from atomic_io import transaction,recover
def merge(rows,updates,key):
    old={r[key]:r for r in rows};seen=set()
    if len(old)!=len(rows):raise ValueError("Duplicate existing "+key)
    for r in updates:
        if not isinstance(r,dict) or not r.get(key) or r[key] in seen:raise ValueError("Invalid/duplicate "+key)
        seen.add(r[key]);old[r[key]]=r
    return list(old.values())
def prepare(packet,root=ROOT):
    if packet.get("schema")!=1 or packet.get("approved") is not True or not packet.get("reviewer"):
        raise ValueError("schema=1, approved=true and reviewer required")
    expected=packet.get("base_fingerprints",{})
    if expected!=fingerprints(root):raise ValueError("Inputs changed/incomplete fingerprint scope; recollect")
    ev=evidence(root)
    if packet.get("evidence")!=list(ev.values()):raise ValueError("Evidence changed; intake then recollect")
    updates=packet.get("evidence_reviews",{})
    if not isinstance(updates,dict) or not set(updates)<=set(ev):raise ValueError("Unknown evidence review IDs")
    if not updates and not packet.get("claim_reviews") and not packet.get("claim_inventory"):raise ValueError("Empty packet")
    rr=reviews(root);rr.update(updates)
    for eid,r in updates.items():
        if not isinstance(r,dict) or r.get("reviewed") is not True or not r.get("review_method") or r.get("evidence_sha256")!=digest(ev[eid]):
            raise ValueError("Review must be complete and bind evidence fingerprint: "+eid)
    claims=merge(jsonl(root/"03-knowledge/_claim_reviews.jsonl"),packet.get("claim_reviews",[]),"claim_id")
    inventory=merge(jsonl(root/"03-knowledge/_claim_inventory.jsonl"),packet.get("claim_inventory",[]),"ku_id")
    for c in packet.get("claim_reviews",[]):
        if c.get("outcome") not in ("supported","partial","unsupported","unverifiable") or not c.get("claim") or not c.get("field"):
            raise ValueError("Malformed claim review")
        ids=c.get("evidence_ids",[])
        if not ids or any(e not in ev for e in ids) or c.get("evidence_sha256")!=digest([ev[e] for e in ids]):
            raise ValueError("Claim review evidence fingerprint mismatch")
    changes={"03-knowledge/_review.yml":(json.dumps(rr,ensure_ascii=False,indent=2)+"\n").encode(),
      "03-knowledge/_claim_reviews.jsonl":"".join(json.dumps(c,ensure_ascii=False)+"\n" for c in claims).encode(),
      "03-knowledge/_claim_inventory.jsonl":"".join(json.dumps(c,ensure_ascii=False)+"\n" for c in inventory).encode()}
    with tempfile.TemporaryDirectory(prefix="kds-preflight-") as folder:
        clone=Path(folder)/"project"
        shutil.copytree(root,clone,ignore=shutil.ignore_patterns("__pycache__","transactions"))
        for rel,data in changes.items():(clone/rel).write_bytes(data)
        from status import plan
        derived,_,states=plan(clone)
        for x in packet.get("claim_inventory",[]):
            ku=x["ku_id"].removeprefix("units/")
            if ku not in states or states[ku]["pending"]:raise ValueError("Claim inventory not accepted: "+ku)
        changes.update(derived)
        for rel,data in derived.items():(clone/rel).write_bytes(data)
        from index import build as ku_build
        from structure_build import build as st_build
        from graph import build as gr_build,page
        graph,pending=gr_build(clone)
        for rel,data in [("03-knowledge/units/_index.json",ku_build(clone)),("03-knowledge/structure/_index.json",st_build(clone)),("03-knowledge/relations.json",graph),("04-processing/relation-pending.json",pending)]:
            changes[rel]=(json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode()
        changes["03-knowledge/graph.html"]=page(graph,pending).encode()
    changes["04-processing/verification-last-apply.json"]=(json.dumps({"status":"completed","reviewer":packet["reviewer"],"packet_sha256":digest(packet),"paths":list(changes)},ensure_ascii=False,indent=2)+"\n").encode()
    return changes,expected
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--packet",type=Path);p.add_argument("--apply",action="store_true");p.add_argument("--recover",action="store_true");a=p.parse_args()
    try:
        if a.recover:recover(ROOT);print("Recovery completed.");return 0
        if not a.packet:p.error("--packet required")
        packet=json.loads(a.packet.read_text(encoding="utf8"),object_pairs_hook=unique)
        changes,expected=prepare(packet)
        print(f"Preflight passed: {len(changes)} paths; "+("applying" if a.apply else "dry-run only"))
        if a.apply:transaction(ROOT,changes,expected)
        return 0
    except (ValueError,TypeError,KeyError,OSError) as e:print("[blocked]",e);return 1
if __name__=="__main__":raise SystemExit(main())
