"""Shared mechanical contracts. Never creates semantic review decisions."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import re
from safe_data import load, unique

ROOT = Path(__file__).resolve().parents[1]
TYPES = dict(zip(
    "persons families institutions political-entities civilizations cultures places buildings works publications archives terms concepts events procedures".split(),
    "person family institution political-entity civilization culture place building work publication archive term concept event procedure".split()))
SCOPES = set("entity_identity_only basic_fact bibliographic_fact source_claim interpretive_claim term_existence event_identity_only bibliographic_hint domain_relevance historiographic_claim synthetic_claim evaluative_claim contested_claim".split())
REQUIRED = "title name_en type sources created updated confidence consensus source_count last_verified review_due version".split()
STATUSES = {"unverified", "source_backed", "partially_verified", "externally_verified", "model_supported"}

def digest(value):
    raw = value if isinstance(value, bytes) else json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()

def body_fingerprint(text):
    body=text.split("---",2)[-1]
    body=re.sub(r"(?m)^- evidence_status:.*$", "- evidence_status: <derived>",body)
    return digest(body.encode())

def frontmatter(path):
    text = path.read_text(encoding="utf-8-sig")
    m = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not m:
        raise ValueError(f"{path.name}: missing frontmatter")
    data = load(m[1])
    if not isinstance(data, dict):
        raise ValueError("Frontmatter must be a mapping")
    return text, data

def cards(root=ROOT):
    return sorted((root/"03-knowledge/units").glob("*/*.md"))

def date_ok(value):
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(value))) and dt.date.fromisoformat(str(value)) is not None
    except (ValueError, TypeError):
        return False

def inside(root, relative):
    p = (root/relative).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError("Path escapes project: " + str(relative))
    return p

def validate_card(path, root=ROOT):
    errors = []
    try:
        text, fm = frontmatter(path)
    except (ValueError, TypeError) as e:
        return [str(e)]
    for key in REQUIRED:
        if key not in fm or fm[key] is None:
            errors.append("missing " + key)
    if fm.get("type") != TYPES.get(path.parent.name):
        errors.append("type/directory mismatch")
    for key, allowed in [("confidence", {"low","medium","high"}), ("consensus", {"confirmed","disputed","tentative"}), ("evidence_status",STATUSES)]:
        if fm.get(key) not in allowed:
            errors.append("invalid " + key)
    for key in ("created","updated","last_verified","review_due"):
        if not date_ok(fm.get(key)):
            errors.append("invalid date " + key)
    if type(fm.get("version")) is not int or fm["version"] < 1:
        errors.append("version must be positive integer")
    sources = fm.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("sources must be a nonempty list")
    else:
        identities = []
        for s in sources:
            if not isinstance(s, dict) or not all(isinstance(s.get(k),str) and s[k].strip() for k in ("citation","location")):
                errors.append("source requires citation/location")
                continue
            ref=s.get("evidence_ref",{})
            if not isinstance(ref,dict):
                errors.append("evidence_ref must be a mapping")
                continue
            identity=s.get("doc_id") or ref.get("doc_id") or s.get("url") or s["citation"]
            identities.append(identity)
            if ref.get("source_file"):
                try:
                    if not inside(root, ref["source_file"]).is_file():
                        errors.append("source file missing: "+ref["source_file"])
                except ValueError as e:
                    errors.append(str(e))
        if type(fm.get("source_count")) is not int or fm["source_count"] != len(set(identities)):
            errors.append("source_count differs from unique sources")
    if fm.get("consensus") not in (None,"tentative") and not fm.get("verification_level"):
        errors.append("non-tentative consensus requires verification_level")
    return errors

def jsonl(path):
    rows=[]
    if path.exists():
        for no,line in enumerate(path.read_text(encoding="utf8").splitlines(),1):
            if line.strip():
                value=json.loads(line,object_pairs_hook=unique)
                if not isinstance(value,dict):
                    raise ValueError(f"{path.name}:{no}: expected object")
                rows.append(value)
    return rows

def table(path, prefix, width):
    rows=[]
    if not path.exists():
        raise ValueError("Missing table: "+str(path))
    for no,line in enumerate(path.read_text(encoding="utf8").splitlines(),1):
        if re.match(r"^\|\s*"+re.escape(prefix),line):
            cells=re.split(r"(?<!\\)\|",line.strip().strip("|"))
            cells=[c.strip().replace(r"\|","|") for c in cells]
            if len(cells)!=width:
                raise ValueError(f"{path.name}:{no}: expected {width} columns, got {len(cells)}")
            rows.append(cells)
    return rows

def evidence(root=ROOT):
    fields="evidence_id ku_id field source_id source_span original_quote claim_scope independence_group accessed_date".split()
    records={}
    for filename in ("evidence.md","evidence-full.md"):
        for cells in table(root/"03-knowledge"/filename,"evd-",9):
            row=dict(zip(fields,cells))
            eid=row["evidence_id"]
            if eid in records:
                raise ValueError("Duplicate evidence_id: "+eid)
            row["ku_id"]=row["ku_id"].removeprefix("units/").removesuffix(".md")
            if not all(row[k] for k in fields[:-1]) or row["claim_scope"] not in SCOPES:
                raise ValueError("Invalid evidence fields: "+eid)
            if not inside(root,"03-knowledge/units/"+row["ku_id"]+".md").is_file():
                raise ValueError("Unknown evidence KU: "+eid)
            if row["independence_group"]=="wikimedia" and not date_ok(row["accessed_date"]):
                raise ValueError("External evidence requires accessed_date: "+eid)
            records[eid]=row
    return records

def reviews(root=ROOT):
    raw=load((root/"03-knowledge/_review.yml").read_text(encoding="utf8"))
    if not isinstance(raw,dict):
        raise ValueError("review table must be mapping")
    result={k:v for k,v in raw.items() if k.startswith("evd-")}
    batch=raw.get("_batch_review",{})
    if batch:
        if not isinstance(batch,dict) or not isinstance(batch.get("evidence_ids"),list):
            raise ValueError("invalid batch review")
        for eid in batch["evidence_ids"]:
            if eid not in result:
                result[eid]={"reviewed":batch.get("reviewed"),
                    "stance":batch.get("default_stance"),
                    "support_review":batch.get("default_support_review"),
                    "review_method":batch.get("review_method"),
                    "legacy_batch":True}
    return result

def supports(review):
    return isinstance(review,dict) and review.get("reviewed") is True and review.get("stance") in ("supports","supported") and review.get("support_review")=="confirmed" and bool(review.get("review_method"))

def derive(root=ROOT):
    ev=evidence(root); rev=reviews(root)
    claims=jsonl(root/"03-knowledge/_claim_reviews.jsonl")
    seen=set()
    for c in claims:
        if not c.get("claim_id") or c["claim_id"] in seen:
            raise ValueError("missing/duplicate claim_id")
        seen.add(c["claim_id"])
    result={}
    for path in cards(root):
        text,fm=frontmatter(path)
        ku=path.relative_to(root/"03-knowledge/units").as_posix()[:-3]
        rows=[r for r in ev.values() if r["ku_id"]==ku]
        bound={s.get("doc_id") or s.get("evidence_ref",{}).get("doc_id") for s in fm["sources"]}
        cs=[c for c in claims if c.get("ku_id","").removeprefix("units/").removesuffix(".md")==ku]
        reasons=[]
        # A curated claim inventory is required; do not manufacture missing semantic work.
        if not cs:
            reasons.append("missing claim inventory/reviews")
        field_names={r["field"] for r in rows}
        for c in cs:
            matches=[r for r in rows if r["field"]==c.get("field") and r["source_id"] in bound]
            if c.get("outcome")!="supported" or not matches:
                reasons.append("claim unsupported/unbound: "+c["claim_id"])
            elif not any(supports(rev.get(r["evidence_id"])) for r in matches):
                reasons.append("claim evidence review incomplete: "+c["claim_id"])
        for row in rows:
            if row["source_id"] not in bound:
                reasons.append("unbound source: "+row["evidence_id"])
            if not supports(rev.get(row["evidence_id"])):
                reasons.append("evidence not confirmed: "+row["evidence_id"])
        if not rows:
            reasons.append("missing evidence")
        # Completeness is an Agent judgement, explicitly recorded and bound to card body.
        inventory_path=root/"03-knowledge/_claim_inventory.jsonl"
        inventories={x["ku_id"].removeprefix("units/"):x for x in jsonl(inventory_path)}
        inv=inventories.get(ku,{})
        body=text.split("---",2)[-1]
        if inv.get("complete") is not True or inv.get("body_sha256")!=body_fingerprint(text):
            reasons.append("full claim coverage not certified for current body")
        elif set(inv.get("claim_ids",[]))!={c["claim_id"] for c in cs}:
            reasons.append("claim inventory differs from claim reviews")
        if inv.get("claims_sha256")!=digest(cs):
            reasons.append("claim inventory/review fingerprint absent/stale")
        source_hashes={s["evidence_ref"]["source_file"]:digest(inside(root,s["evidence_ref"]["source_file"]).read_bytes()) for s in fm["sources"] if isinstance(s.get("evidence_ref"),dict) and s["evidence_ref"].get("source_file")}
        if inv.get("source_fingerprints")!=source_hashes:
            reasons.append("source snapshot absent/stale")
        # Claim reviews must be bound to current claim text and evidence snapshots.
        for c in cs:
            refs=c.get("evidence_ids",[])
            if not refs or any(e not in ev for e in refs):
                reasons.append("claim requires explicit evidence_ids: "+c["claim_id"])
                continue
            if any(ev[e]["ku_id"]!=ku or ev[e]["field"]!=c.get("field") or ev[e]["source_id"] not in bound for e in refs):
                reasons.append("claim evidence KU/field/source binding mismatch: "+c["claim_id"])
            if not all(supports(rev.get(e)) for e in refs):
                reasons.append("claim references unsupported evidence: "+c["claim_id"])
            if c.get("evidence_sha256")!=digest([ev[e] for e in refs]):
                reasons.append("claim evidence fingerprint stale: "+c["claim_id"])
        status,conf="unverified","low"
        if not reasons:
            status,conf="source_backed","medium"
            independent=True
            for c in cs:
                rr=[ev[e] for e in c["evidence_ids"] if supports(rev.get(e))]
                groups={r["independence_group"] for r in rr}
                if len(groups)<2 or c.get("independence_reviewed") is not True or not c.get("independence_reason"):
                    independent=False
            if independent:
                status,conf="partially_verified","high"
        result[ku]={"evidence_status":status,"confidence":conf,"pending":sorted(set(reasons))}
    return result

def relation_rows(root=ROOT):
    fields="relation_id subject predicate object source_span note".split()
    return [dict(zip(fields,r)) for r in table(root/"03-knowledge/relations.md","rel-",6)]

def approved_relations(root=ROOT):
    review_rows=jsonl(root/"03-knowledge/_relation_reviews.jsonl")
    rr={}
    for r in review_rows:
        if r.get("relation_id") in rr:
            raise ValueError("Duplicate relation review")
        rr[r.get("relation_id")]=r
    accepted=[];pending=[]
    schema=json.loads((root/"01-rules/predicates.json").read_text(encoding="utf8"),object_pairs_hook=unique)
    allowed=set(schema["predicates"])
    seen=set()
    for row in relation_rows(root):
        rid=row["relation_id"]; r=rr.get(rid,{})
        if rid in seen:
            raise ValueError("Duplicate relation_id: "+rid)
        seen.add(rid)
        reasons=[]
        if row["predicate"] not in allowed:
            reasons.append("uncontrolled predicate")
        for k in ("subject","object"):
            if not inside(root,"03-knowledge/units/"+row[k]+".md").is_file():
                reasons.append("missing "+k)
        constraints=schema["predicates"].get(row["predicate"])
        if constraints is None:
            reasons.append("predicate domain/range not specified")
        else:
            st=TYPES.get(row["subject"].split("/")[0])
            ot=TYPES.get(row["object"].split("/")[0])
            if st not in constraints["domain"] or ot not in constraints["range"]:
                reasons.append("predicate domain/range mismatch")
            if constraints.get("requires_person_endpoint") and "person" not in (st,ot):
                reasons.append("association requires person endpoint")
        if not row["source_span"]:
            reasons.append("missing source_span")
        if not (r.get("verdict")=="supported" and r.get("reviewed") is True and r.get("review_method") and r.get("evidence") and (r.get("reason") or r.get("note"))):
            reasons.append("review incomplete/unsupported")
        if any(r.get(k)!=row[k] for k in ("subject","predicate","object")):
            reasons.append("review triple changed")
        source_hashes={}
        for endpoint in ("subject","object"):
            path=inside(root,"03-knowledge/units/"+row[endpoint]+".md")
            if path.exists():
                _,fm=frontmatter(path)
                for source in fm.get("sources",[]):
                    ref=source.get("evidence_ref",{})
                    if ref.get("source_file"):
                        source_hashes[ref["source_file"]]=digest(inside(root,ref["source_file"]).read_bytes())
        if not source_hashes or r.get("source_fingerprints")!=source_hashes:
            reasons.append("source fingerprint absent/stale")
        if r.get("assertion_sha256")!=digest(row):
            reasons.append("review fingerprint absent/stale")
        if reasons:
            pending.append({"relation_id":rid,"reasons":reasons})
        else:
            accepted.append(row)
    return accepted,pending
