"""Report actual evidence review and claim coverage; never infer decisions."""
import argparse
import json
from kds_core import ROOT,evidence,reviews,supports,derive
def inspect(root=ROOT):
    ev=evidence(root);rr=reviews(root);states=derive(root)
    missing=[eid for eid in ev if not isinstance(rr.get(eid),dict) or rr[eid].get("reviewed") is not True or not rr[eid].get("review_method")]
    unsupported=[eid for eid in ev if not supports(rr.get(eid))]
    pending={ku:s["pending"] for ku,s in states.items() if s["pending"]}
    return {"evidence_count":len(ev),"unreviewed":missing,"unsupported":unsupported,"pending_cards":pending}
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report-only",action="store_true")
    parser.add_argument("--json",action="store_true")
    args=parser.parse_args()
    try: result=inspect()
    except (ValueError,KeyError,TypeError,OSError) as e:
        print("[错误]",e);return 2
    if args.json: print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        print(f"证据 {result['evidence_count']}；未完成审阅 {len(result['unreviewed'])}；未确认支持 {len(result['unsupported'])}。")
        print(f"陈述覆盖/来源绑定/指纹待完善：{len(result['pending_cards'])} 张卡。")
    return 0 if args.report_only else int(bool(result["unreviewed"] or result["unsupported"] or result["pending_cards"]))
if __name__=="__main__":raise SystemExit(main())
