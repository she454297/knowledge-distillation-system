"""Fetch Wikipedia summaries, not full text. Network errors return nonzero."""
import datetime,json,sys,urllib.parse,urllib.request
def fetch_summary(title):
    url="https://en.wikipedia.org/api/rest_v1/page/summary/"+urllib.parse.quote(title.replace(" ","_"))
    req=urllib.request.Request(url,headers={"User-Agent":"KnowledgeDistillation/0.2 (local research tool)"})
    with urllib.request.urlopen(req,timeout=20) as response:return json.load(response)
def main():
    if len(sys.argv)<2:print("Usage: fetch_wiki_full.py TITLE [TITLE ...]");return 2
    failed=False
    for title in sys.argv[1:]:
        try:
            data=fetch_summary(title)
            print(json.dumps({"title":data.get("title"),"url":data.get("content_urls",{}).get("desktop",{}).get("page"),"summary":data.get("extract"),"content_kind":"summary","accessed":datetime.datetime.now().astimezone().date().isoformat()},ensure_ascii=False))
        except Exception as e:
            failed=True;print(json.dumps({"title":title,"error":str(e)},ensure_ascii=False))
    return int(failed)
if __name__=="__main__":raise SystemExit(main())
