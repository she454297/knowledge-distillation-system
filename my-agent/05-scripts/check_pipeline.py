"""Unified read-only gate. --allow-pending is maintenance, never release acceptance."""
import argparse
import json
from pathlib import Path
from kds_core import ROOT,cards,validate_card,evidence,approved_relations
from semantic_review import inspect
from status import plan

def check(root=ROOT,allow_pending=False):
    errors=[]
    if not cards(root):errors.append("No knowledge cards found")
    for p in cards(root):
        errors.extend(str(p.relative_to(root))+": "+e for e in validate_card(p,root))
    pending={}
    try:
        evidence(root)
        changes,_,_=plan(root)
        if changes:errors.append(f"Status/body drift: {len(changes)} cards")
        review=inspect(root)
        accepted,relations_pending=approved_relations(root)
        pending={"cards":review["pending_cards"],"relations":relations_pending}
        if review["unreviewed"]:errors.append(f"Unreviewed evidence: {len(review['unreviewed'])}")
        if not allow_pending and (review["pending_cards"] or relations_pending or review["unsupported"]):
            errors.append("Semantic acceptance incomplete; see pending records")
        from index import build as unit_build
        from structure_build import build as structure_build
        from graph import build as graph_build
        for rel,value in [("units/_index.json",unit_build(root)),("structure/_index.json",structure_build(root)),("relations.json",graph_build(root)[0])]:
            path=root/"03-knowledge"/rel
            if path.exists() and json.loads(path.read_text(encoding="utf8"))!=value:
                errors.append("Generated index drift: "+rel)
        graph_path=root/"03-knowledge/graph.html"
        from graph import page
        gd,gp=graph_build(root)
        if not graph_path.exists() or graph_path.read_text(encoding="utf8")!=page(gd,gp):
            errors.append("Generated graph HTML drift")
        if (root/"04-processing/transactions/write.lock").exists() or (root/"04-processing/transactions/pending.json").exists():
            errors.append("Unfinished/in-progress transaction")
        for rel in ("units/_index.json","structure/_index.json"):
            path=root/"03-knowledge"/rel
            if not path.exists():errors.append("Missing generated index: "+rel)
    except (ValueError,TypeError,KeyError,OSError) as e:
        errors.append(str(e))
    return {"mode":"maintenance" if allow_pending else "release","errors":errors,"pending":pending,"passed":not errors}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--allow-pending",action="store_true")
    p.add_argument("--json",action="store_true")
    a=p.parse_args();result=check(allow_pending=a.allow_pending)
    if a.json:print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print(f"门禁模式：{result['mode']}；错误 {len(result['errors'])}；待完善卡 {len(result['pending'].get('cards',{}))}；待审关系 {len(result['pending'].get('relations',[]))}。")
        for e in result["errors"]:print("[错误]",e)
    return int(not result["passed"])
if __name__=="__main__":raise SystemExit(main())
