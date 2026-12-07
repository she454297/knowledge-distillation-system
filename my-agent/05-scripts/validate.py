"""Validate complete metadata, types, dates, sources and local paths."""
from kds_core import ROOT,cards,validate_card
def main():
    errors=[]
    paths=cards()
    for p in paths:
        errors.extend(str(p.relative_to(ROOT))+": "+e for e in validate_card(p))
    print(f"校验 {len(paths)} 张卡：结构错误 {len(errors)} 处。")
    for e in errors: print("[错误] "+e)
    return bool(errors)
if __name__=="__main__":
    raise SystemExit(main())
