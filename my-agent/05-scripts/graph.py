"""Only export reviewed unchanged assertions; HTML is escaped."""
import argparse,html,json
from kds_core import ROOT,approved_relations
from atomic_io import transaction
def build(root=ROOT):
    edges,pending=approved_relations(root);nodes=sorted({r[k] for r in edges for k in ("subject","object")})
    return {"nodes":[{"id":n,"type":n.split("/")[0],"slug":n.split("/")[-1]} for n in nodes],"edges":edges},pending
def page(data,pending):
    parts=["<!doctype html><html lang='zh-CN'><meta charset='utf-8'><title>知识关系</title>",f"<h1>已放行关系：{len(data['nodes'])} 节点 / {len(data['edges'])} 边</h1>",f"<p>待完善审阅：{len(pending)} 条。</p><ul>"]
    for e in data["edges"]:parts.append("<li>"+html.escape(e["subject"])+" → <b>"+html.escape(e["predicate"])+"</b> → "+html.escape(e["object"])+" ["+html.escape(e["source_span"])+"]</li>")
    return "\n".join(parts+["</ul></html>"])+"\n"
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    data,pending=build()
    changes={"03-knowledge/relations.json":(json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode(),"03-knowledge/graph.html":page(data,pending).encode(),"04-processing/relation-pending.json":(json.dumps(pending,ensure_ascii=False,indent=2)+"\n").encode()}
    if a.check:
        drift=[r for r,b in changes.items() if not (ROOT/r).exists() or (ROOT/r).read_text(encoding="utf8")!=b.decode("utf8")]
        print(f"关系投影漂移 {len(drift)} 个。");return int(bool(drift))
    transaction(ROOT,changes);print(f"已放行 {len(data['edges'])} 条；待完善 {len(pending)} 条。");return 0
if __name__=="__main__":raise SystemExit(main())
