"""Deterministic KU projection; --check detects drift."""
import argparse,json
from kds_core import ROOT,cards,frontmatter
from atomic_io import transaction
def build(root=ROOT):
    units=[]
    for p in cards(root):
        _,fm=frontmatter(p)
        units.append({"ku_id":p.relative_to(root/"03-knowledge/units").as_posix()[:-3],**{k:fm.get(k,"") for k in ("type","title","name_en","sub_type","evidence_status","confidence")}})
    counts={}
    for u in units:counts[u["type"]]=counts.get(u["type"],0)+1
    return {"total":len(units),"by_type":dict(sorted(counts.items())),"units":units}
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    data=build();rel="03-knowledge/units/_index.json";path=ROOT/rel
    same=path.exists() and json.loads(path.read_text(encoding="utf8"))==data
    if a.check:print("知识元索引："+("一致" if same else "存在漂移"));return int(not same)
    transaction(ROOT,{rel:(json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode()})
    print(f"知识元索引：{data['total']} 条。");return 0
if __name__=="__main__":raise SystemExit(main())
