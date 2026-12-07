from playwright.sync_api import sync_playwright
import pathlib, json, sys

uri = pathlib.Path('graph/knowledge-graph.html').resolve().as_uri()
with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width':1600,'height':1000})
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    import time
    t0=time.time()
    pg.goto(uri); pg.wait_for_timeout(1500)
    print('load+settle ms', round((time.time()-t0)*1000))
    out = pg.evaluate("""() => {
      const G=window.__G, N=G.NODES;
      // 标签盒（力导：_bx..）
      const boxes = N.map(n=>({id:n.id, kind:n.kind, x:n._bx, y:n._by, w:n._bw, h:n._bh}));
      let ov=0, worst=null;
      for(let i=0;i<boxes.length;i++) for(let j=i+1;j<boxes.length;j++){
        const A=boxes[i],B=boxes[j];
        const ox=(A.w+B.w)/2 - Math.abs(A.x-B.x), oy=(A.h+B.h)/2 - Math.abs(A.y-B.y);
        if(ox>0&&oy>0){ ov++; const a=ox*oy; if(!worst||a>worst.a) worst={a, ids:[A.id,B.id], ox:Math.round(ox), oy:Math.round(oy)}; }
      }
      let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
      boxes.forEach(b=>{x0=Math.min(x0,b.x-b.w/2);x1=Math.max(x1,b.x+b.w/2);y0=Math.min(y0,b.y-b.h/2);y1=Math.max(y1,b.y+b.h/2);});
      const dists=[];
      for(let i=0;i<N.length;i++) for(let j=i+1;j<N.length;j++){
        dists.push(Math.hypot(N[i].x-N[j].x, N[i].y-N[j].y));
      }
      dists.sort((a,b)=>a-b);
      return {overlaps:ov, worst, bbox:[Math.round(x0),Math.round(y0),Math.round(x1),Math.round(y1)],
              size:[Math.round(x1-x0),Math.round(y1-y0)], k:G.cam().k,
              minD:Math.round(dists[0]), p1:Math.round(dists[Math.floor(dists.length*0.01)]),
              alpha:+G.alpha().toFixed(3), layout:G.layout(),
              topics:N.filter(n=>n.kind==='topic').map(t=>({l:t.label,x:Math.round(t.x),y:Math.round(t.y)})).slice(0,4)};
    }""")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    pg.screenshot(path='.workbench/f1.png')
    print('errs', errs)
    b.close()
