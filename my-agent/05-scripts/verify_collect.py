"""Collect materials/fingerprints. Output contains no new semantic decisions."""
import argparse,json
from kds_core import ROOT,cards,evidence,digest,derive
def fingerprints(root=ROOT):
    paths=set(cards(root))
    for folder in ("02-sources","01-rules"):
        paths.update((root/folder).rglob("*"))
    paths.update((root/"05-scripts").glob("*.py"))
    paths.update((root/"03-knowledge").glob("_*"))
    paths.update(root/"03-knowledge"/n for n in ("evidence.md","evidence-full.md","relations.md"))
    return {p.relative_to(root).as_posix():digest(p.read_bytes()) for p in sorted(paths) if p.is_file()}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",required=True);a=p.parse_args()
    result={"schema":1,"approved":False,"reviewer":"","base_fingerprints":fingerprints(),"evidence":list(evidence().values()),"pending_cards":derive(),"evidence_reviews":{},"claim_reviews":[],"claim_inventory":[]}
    target=ROOT/a.output
    if not target.resolve().is_relative_to((ROOT/"04-processing").resolve()):p.error("output must be inside 04-processing")
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("x",encoding="utf8") as f:json.dump(result,f,ensure_ascii=False,indent=2)
    print("Materials collected; approved=false. Semantic review must precede apply.")
if __name__=="__main__":main()
