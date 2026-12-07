"""Derive conservative status from bound, reviewed evidence and claim coverage."""
import argparse
import json
import re
from kds_core import ROOT,derive,frontmatter,digest
from atomic_io import transaction
def plan(root=ROOT):
    states=derive(root);changes={};expected={}
    for ku,state in states.items():
        rel="03-knowledge/units/"+ku+".md";path=root/rel
        text,fm=frontmatter(path)
        new=text
        head_end=re.search(r"\n---[ \t]*(?:\n|$)",text[4:])
        if head_end is None:raise ValueError("Missing frontmatter end")
        end=4+head_end.end()
        head=text[:end]
        for key in ("evidence_status","confidence"):
            if re.search(r"(?m)^"+key+r":",head):
                head=re.sub(r"(?m)^"+key+r":.*$",key+": "+state[key],head)
            else:
                marker=head.rfind("\n---")
                head=head[:marker]+"\n"+key+": "+state[key]+head[marker:]
        body=text[end:]
        body=re.sub(r"(?m)^- evidence_status:.*$", "- evidence_status: "+state["evidence_status"],body)
        new=head+body
        if new!=text:
            changes[rel]=new.encode("utf8");expected[rel]=digest(path.read_bytes())
    if changes:
        # Recheck every semantic input under the transaction lock, not only cards.
        from verify_collect import fingerprints
        expected.update(fingerprints(root))
    return changes,expected,states
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fix",action="store_true")
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--json",action="store_true")
    args=parser.parse_args()
    try:
        changes,expected,states=plan()
        if args.fix and changes:
            changes["04-processing/status-last-apply.json"]=(json.dumps({"status":"completed","changed":list(changes)},ensure_ascii=False,indent=2)+"\n").encode()
            transaction(ROOT,changes,expected)
        if args.json:print(json.dumps(states,ensure_ascii=False,indent=2))
        else:print(f"检查 {len(states)} 张卡；状态/正文差异 {len(expected)} 张；待语义完善 {sum(bool(s['pending']) for s in states.values())} 张。"+(" 已事务写回。" if args.fix else ""))
        return int(bool(expected) and args.check and not args.fix)
    except (ValueError,TypeError,KeyError,OSError) as e:
        print("[错误]",e);return 2
if __name__=="__main__":raise SystemExit(main())
