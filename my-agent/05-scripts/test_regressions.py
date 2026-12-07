"""Regression checks use disposable complete clones; original sources are untouched."""
import copy
import importlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
import kds_core as core
import safe_data
import atomic_io
from status import plan
from verify_collect import fingerprints
from verify_apply_evidence import prepare
from structure_build import build as structure_build
from graph import page

class Regression(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/"repo"
        shutil.copytree(core.ROOT,self.root,ignore=shutil.ignore_patterns("__pycache__","transactions"))
    def tearDown(self):self.temp.cleanup()
    def test_metadata_passes(self):
        for path in core.cards(self.root):self.assertEqual(core.validate_card(path,self.root),[])
    def test_invalid_sources_rejected(self):
        p=self.root/"03-knowledge/units/terms/design.md"
        text,_=core.frontmatter(p)
        import re
        text=re.sub(r"(?ms)^sources:\n.*?(?=^\w)", "sources: invalid_scalar\n",text)
        p.write_text(text,encoding="utf8")
        self.assertTrue(core.validate_card(p,self.root))
    def test_invalid_date_rejected(self):
        p=self.root/"03-knowledge/units/terms/design.md"
        p.write_text(p.read_text(encoding="utf8").replace("created: 2026-12-03","created: 2026-99-99"),encoding="utf8")
        self.assertTrue(core.validate_card(p,self.root))
    def test_missing_frontmatter(self):
        p=self.root/"03-knowledge/units/terms/design.md";p.write_text("# bad",encoding="utf8")
        self.assertTrue(core.validate_card(p,self.root))
    def test_yaml_duplicate(self):
        with self.assertRaises(ValueError):safe_data.load("type: term\ntype: work")
    def test_yaml_nested(self):
        x=safe_data.load('sources:\n  - citation: "a: b"\n    evidence_ref:\n      doc_id: book\nflag: false\nids: [one, two]')
        self.assertEqual(x["sources"][0]["evidence_ref"]["doc_id"],"book")
        self.assertIs(x["flag"],False)
    def test_yaml_unsupported_rejected(self):
        with self.assertRaises(ValueError):safe_data.load("x: &anchor book")
    def test_comment_not_review(self):
        p=self.root/"03-knowledge/_review.yml";p.write_text("# evd-design-001\n",encoding="utf8")
        self.assertNotIn("evd-design-001",core.reviews(self.root))
    def test_unreviewed_and_contradictory_not_support(self):
        self.assertFalse(core.supports({"reviewed":False,"stance":"supports","support_review":"confirmed","review_method":"test"}))
        self.assertFalse(core.supports({"reviewed":True,"stance":"contradicts","support_review":"confirmed","review_method":"test"}))
    def test_legacy_batch_is_explicit(self):
        self.assertTrue(core.supports(core.reviews(self.root)["evd-oldowan-001"]))
    def test_no_claim_inventory_no_upgrade(self):
        for state in core.derive(self.root).values():self.assertEqual(state["evidence_status"],"unverified")
    def test_evidence_nine_columns(self):
        p=self.root/"03-knowledge/evidence.md";p.write_text(p.read_text(encoding="utf8")+"\n| evd-bad | too | few |\n",encoding="utf8")
        with self.assertRaises(ValueError):core.evidence(self.root)
    def test_duplicate_evidence(self):
        p=self.root/"03-knowledge/evidence.md";s=p.read_text(encoding="utf8");row=next(x for x in s.splitlines() if x.startswith("| evd-"));p.write_text(s+"\n"+row,encoding="utf8")
        with self.assertRaises(ValueError):core.evidence(self.root)
    def test_path_escape(self):
        with self.assertRaises(ValueError):core.inside(self.root,"../outside")
    def test_structure_names(self):
        data=structure_build(self.root)
        self.assertEqual(data["total"],18)
        self.assertTrue(all(x["name"] for layer in ("domains","dimensions","themes","topics") for x in data[layer]))
    def test_relations_require_fingerprint(self):
        accepted,pending=core.approved_relations(self.root)
        self.assertEqual(len(accepted),0);self.assertEqual(len(pending),26)
    def test_html_escaped(self):
        s=page({"nodes":[],"edges":[{"subject":"<script>","predicate":"&","object":"x","source_span":"<x>"}]},[])
        self.assertNotIn("<script>",s);self.assertIn("&lt;script&gt;",s)
    def test_status_idempotent(self):
        changes,_,_=plan(self.root)
        for rel,data in changes.items():(self.root/rel).write_bytes(data)
        self.assertEqual(plan(self.root)[0],{})
    def test_windows_crlf_graph_projection(self):
        import graph
        import subprocess,sys
        data,pending=graph.build(self.root)
        files={"03-knowledge/relations.json":json.dumps(data,ensure_ascii=False,indent=2)+"\n",
               "03-knowledge/graph.html":graph.page(data,pending),
               "04-processing/relation-pending.json":json.dumps(pending,ensure_ascii=False,indent=2)+"\n"}
        for rel,text in files.items():
            (self.root/rel).write_bytes(text.replace("\n","\r\n").encode("utf8"))
        result=subprocess.run([sys.executable,"-X","utf8","-B",str(self.root/"05-scripts/graph.py"),"--check"],capture_output=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
    def test_transaction_rollback(self):
        p=self.root/"a";q=self.root/"b";p.write_bytes(b"old-a");q.write_bytes(b"old-b")
        real=atomic_io.replace;count=0
        def fail_once(path,data):
            nonlocal count
            count+=1
            if count==3:raise OSError("simulated failure")
            return real(path,data)
        with patch.object(atomic_io,"replace",side_effect=fail_once):
            with self.assertRaises(OSError):atomic_io.transaction(self.root,{"a":b"new-a","b":b"new-b"})
        self.assertEqual(p.read_bytes(),b"old-a");self.assertEqual(q.read_bytes(),b"old-b")
        self.assertFalse((self.root/"04-processing/transactions/pending.json").exists())
    def test_stale_input_blocked(self):
        p=self.root/"a";p.write_bytes(b"changed")
        with self.assertRaises(ValueError):atomic_io.transaction(self.root,{"b":b"new"},{"a":core.digest(b"old")})
        self.assertFalse((self.root/"b").exists())
    def test_crash_recovery(self):
        p=self.root/"a";p.write_bytes(b"after");folder=self.root/"04-processing/transactions";folder.mkdir(parents=True,exist_ok=True)
        (folder/"pending.json").write_text(json.dumps([{"path":"a","before":b"before".hex(),"after":b"after".hex()}]),encoding="utf8")
        atomic_io.recover(self.root);self.assertEqual(p.read_bytes(),b"before")
    def test_recovery_conflict(self):
        p=self.root/"a";p.write_bytes(b"user-edit");folder=self.root/"04-processing/transactions";folder.mkdir(parents=True,exist_ok=True)
        (folder/"pending.json").write_text(json.dumps([{"path":"a","before":b"before".hex(),"after":b"after".hex()}]),encoding="utf8")
        with self.assertRaises(ValueError):atomic_io.recover(self.root)
        self.assertEqual(p.read_bytes(),b"user-edit")
    def packet(self):
        return {"schema":1,"approved":True,"reviewer":"synthetic-test-only","base_fingerprints":fingerprints(self.root),"evidence":list(core.evidence(self.root).values()),"evidence_reviews":{},"claim_reviews":[],"claim_inventory":[]}
    def test_unapproved_packet(self):
        p=self.packet();p["approved"]=False
        with self.assertRaises(ValueError):prepare(p,self.root)
    def test_empty_packet(self):
        with self.assertRaises(ValueError):prepare(self.packet(),self.root)
    def test_stale_packet(self):
        p=self.packet();(self.root/"02-sources/design-history/01-史前时代.md").write_text("changed",encoding="utf8")
        with self.assertRaises(ValueError):prepare(p,self.root)
    def test_review_apply_preflight_and_commit(self):
        p=self.packet();ev=core.evidence(self.root)["evd-design-001"]
        p["evidence_reviews"]={"evd-design-001":{"reviewed":True,"stance":"supports","support_review":"confirmed","review_method":"synthetic","evidence_sha256":core.digest(ev)}}
        before=(self.root/"03-knowledge/_review.yml").read_bytes()
        changes,expected=prepare(p,self.root)
        self.assertEqual((self.root/"03-knowledge/_review.yml").read_bytes(),before)
        atomic_io.transaction(self.root,changes,expected)
        self.assertTrue(json.loads((self.root/"04-processing/verification-last-apply.json").read_text(encoding="utf8"))["status"]=="completed")
    def test_full_synthetic_claim_can_promote_and_stales(self):
        ev=core.evidence(self.root)["evd-design-001"]
        claim={"claim_id":"claim-design-001","ku_id":"units/terms/design","field":ev["field"],"claim":"Synthetic test only","outcome":"supported","evidence_ids":["evd-design-001"],"evidence_sha256":core.digest([ev])}
        path=self.root/"03-knowledge/_claim_reviews.jsonl";rows=[c for c in core.jsonl(path) if c["claim_id"]!=claim["claim_id"]]+[claim]
        path.write_text("".join(json.dumps(c,ensure_ascii=False)+"\n" for c in rows),encoding="utf8")
        card=self.root/"03-knowledge/units/terms/design.md";text,fm=core.frontmatter(card)
        inv={"ku_id":"terms/design","complete":True,"body_sha256":core.body_fingerprint(text),"claim_ids":[claim["claim_id"]],"claims_sha256":core.digest([claim]),"source_fingerprints":{s["evidence_ref"]["source_file"]:core.digest((self.root/s["evidence_ref"]["source_file"]).read_bytes()) for s in fm["sources"]}}
        (self.root/"03-knowledge/_claim_inventory.jsonl").write_text(json.dumps(inv,ensure_ascii=False)+"\n",encoding="utf8")
        self.assertEqual(core.derive(self.root)["terms/design"]["evidence_status"],"source_backed")
        card.write_text(text+"\nUnreviewed edit\n",encoding="utf8")
        self.assertEqual(core.derive(self.root)["terms/design"]["evidence_status"],"unverified")
if __name__=="__main__":unittest.main(verbosity=2)
