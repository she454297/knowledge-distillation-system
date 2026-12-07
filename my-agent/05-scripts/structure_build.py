"""Read frontmatter and historical bold metadata; reject empty names."""
import argparse,json,re
from kds_core import ROOT,frontmatter
from atomic_io import transaction
def build(root=ROOT):
    result={};total=0
    for layer in ("domains","dimensions","themes","topics"):
        nodes=[]
        for p in sorted((root/"03-knowledge/structure"/layer).glob("*.md")):
            if p.name.startswith("_") or p.name=="README.md":continue
            text=p.read_text(encoding="utf8")
            if text.startswith("---"):_,fm=frontmatter(p)
            else:fm={m[1].strip():m[2].strip() for m in re.finditer(r"(?m)^-\s+\*\*([^*]+)\*\*\s*[:：]\s*(.+)$",text)}
            name=fm.get("名称")
            if not name:
                m=re.search(r"(?m)^#\s+[^：:\n]+[：:]\s*(.+?)(?:（[^）]*）|\s+\([^)]*\))?\s*$",text)
                name=m[1] if m else ""
            if not name:raise ValueError("Missing structure name: "+str(p))
            nodes.append({"path":f"{layer}/{p.name}","slug":fm.get("slug",p.stem),"name":name,"node_type":fm.get("node_type",layer[:-1]),"status":fm.get("状态",fm.get("status","active"))})
        result[layer]=nodes;total+=len(nodes)
    return {"total":total,**result}
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    data=build();rel="03-knowledge/structure/_index.json";path=ROOT/rel
    same=path.exists() and json.loads(path.read_text(encoding="utf8"))==data
    if a.check:print("结构索引："+("一致" if same else "存在漂移"));return int(not same)
    transaction(ROOT,{rel:(json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode()})
    print(f"结构索引：{data['total']} 个节点。");return 0
if __name__=="__main__":raise SystemExit(main())
