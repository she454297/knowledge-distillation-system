<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>知识图谱 · 研究主题</title>
<style>
  :root{
    --bg:#f7f9fc; --panel:#ffffff; --ink:#22384c; --muted:#6b7c8f; --line:#e2e9f1;
    --navy:#17334f; --topic:#2f5d8c; --primary:#a9bdd3; --aux:#b9c9d9;
    --division:#c98a3c; --cocite:#d3dbe4; --formal:#3a4a5a;
    --font:-apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei","PingFang SC",sans-serif;
  }
  *{box-sizing:border-box}
  html,body{height:100%;margin:0}
  body{background:var(--bg);color:var(--ink);font-family:var(--font);overflow:hidden}
  .app{height:100%;display:flex;flex-direction:column}

  header{height:58px;flex:0 0 58px;display:flex;align-items:center;justify-content:space-between;
    padding:0 20px;background:#fff;border-bottom:1px solid var(--line)}
  header h1{font-size:16px;margin:0;letter-spacing:.5px;font-weight:600}
  .stats{font-size:11.5px;color:var(--muted);margin-top:4px;letter-spacing:.2px}
  .stamp{font-size:11px;color:#9aabbb;font-variant-numeric:tabular-nums}

  .toolbar{height:50px;flex:0 0 50px;display:flex;align-items:center;gap:14px;padding:0 20px;
    background:#fff;border-bottom:1px solid var(--line);overflow-x:auto;overflow-y:hidden}
  .search{position:relative;flex:0 0 250px}
  .search svg{position:absolute;left:9px;top:7px;opacity:.45}
  .search input{width:100%;height:30px;border:1px solid #d6e0ea;border-radius:5px;background:#fbfcfe;
    padding:0 8px 0 28px;font-size:12px;font-family:var(--font);color:var(--ink);outline:none}
  .search input:focus{border-color:#8fb0cf;background:#fff}
  .chk{display:flex;align-items:center;gap:5px;font-size:12px;color:#40566b;white-space:nowrap;cursor:pointer;user-select:none}
  .chk input{width:13px;height:13px;accent-color:#2f5d8c;margin:0;cursor:pointer}
  .sep{width:1px;height:16px;background:var(--line)}
  .btn{height:28px;border:1px solid #d6e0ea;background:#fff;border-radius:5px;font-size:12px;
    color:#40566b;padding:0 11px;cursor:pointer;font-family:var(--font);white-space:nowrap}
  .btn:hover{border-color:#8fb0cf;color:#2f5d8c}
  .seg{display:flex;border:1px solid #d6e0ea;border-radius:5px;overflow:hidden;flex:0 0 auto}
  .seg button{height:28px;border:0;background:#fff;font-size:12px;color:#5b7086;padding:0 10px;
    cursor:pointer;font-family:var(--font);white-space:nowrap;border-right:1px solid #e6edf4}
  .seg button:last-child{border-right:0}
  .seg button.on{background:#2f5d8c;color:#fff}
  .seg button:not(.on):hover{background:#f4f8fc;color:#2f5d8c}
  .hint{font-size:11px;color:#9aabbb;margin-left:auto;white-space:nowrap}
  .hit{font-size:11px;color:#2f5d8c;background:#eef4fa;border:1px solid #dae6f1;border-radius:10px;
    padding:2px 8px;display:none}

  main{flex:1;display:flex;min-height:0}
  .canvas-wrap{position:relative;flex:1;min-width:0;overflow:hidden;background:#fff}
  canvas{display:block;width:100%;height:100%;cursor:grab}
  canvas.dragging{cursor:grabbing}

  .legend{position:absolute;left:14px;bottom:78px;background:rgba(255,255,255,.94);border:1px solid var(--line);
    border-radius:7px;padding:9px 11px;font-size:11px;color:#4b5f72;box-shadow:0 2px 10px rgba(30,60,90,.05)}
  .legend div{display:flex;align-items:center;gap:7px;height:17px}
  .legend i{display:inline-block;width:26px;height:0;border-top-width:1.5px;border-top-style:solid}
  .legend .muted{color:#9aabbb;margin-top:3px;font-size:10.5px}

  .zoombox{position:absolute;right:14px;bottom:78px;display:flex;flex-direction:column;gap:6px}
  .zoombox button{width:30px;height:30px;border:1px solid var(--line);background:rgba(255,255,255,.95);
    border-radius:6px;color:#40566b;font-size:15px;cursor:pointer;line-height:1}
  .zoombox button:hover{border-color:#8fb0cf;color:#2f5d8c}

  .tip{position:absolute;pointer-events:none;background:rgba(23,51,79,.94);color:#fff;font-size:11px;
    line-height:1.5;padding:5px 8px;border-radius:5px;max-width:260px;opacity:0;transition:opacity .12s;z-index:3}
  .tip.on{opacity:1}
  .tip i{font-style:normal;color:#a9c6de;font-size:10px;margin-left:6px}
  .unm{position:absolute;left:0;right:0;bottom:0;height:64px;background:rgba(255,255,255,.95);
    border-top:1px solid var(--line);display:flex;align-items:center;gap:8px;padding:0 16px;overflow-x:auto}
  .unm .ttl{font-size:11px;color:#7d8fa2;white-space:nowrap;flex:0 0 auto}
  .unm .chip{display:flex;align-items:center;gap:6px;font-size:11px;color:#40566b;white-space:nowrap;
    background:#f4f7fb;border:1px solid #e4ebf3;border-radius:12px;padding:3px 9px;cursor:pointer}
  .unm .chip:hover{border-color:#b6cde1;background:#eef4fa}
  .unm .dot{width:6px;height:6px;border-radius:50%}
  .unm .empty{font-size:11px;color:#9aabbb}

  aside{flex:0 0 336px;background:var(--panel);border-left:1px solid var(--line);overflow-y:auto;padding:18px 18px 40px}
  aside h2{font-size:13px;margin:0 0 10px;font-weight:600;letter-spacing:.3px}
  aside .lead{font-size:12px;line-height:1.75;color:#5a6d80;margin:0 0 14px}
  .rule{font-size:11.5px;line-height:1.7;color:#6b7c8f;border-left:2px solid #dfe8f1;padding-left:9px;margin:0 0 12px}
  .rule b{color:#3d5470;font-weight:600}
  .chips{display:flex;flex-wrap:wrap;gap:5px;margin:2px 0 12px}
  .chip2{font-size:10.5px;padding:2px 7px;border-radius:10px;background:#eef4fa;color:#3d6285;border:1px solid #dbe7f2}
  .kv{width:100%;border-collapse:collapse;font-size:11.5px;margin:4px 0 14px}
  .kv td{padding:4px 0;vertical-align:top;border-bottom:1px solid #f0f4f8;line-height:1.6}
  .kv td:first-child{color:#8c9cad;width:76px;white-space:nowrap}
  .kv td:last-child{color:#3b4f63}
  .mono{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:10.5px;color:#5a7590;word-break:break-all}
  .sect{margin:16px 0 6px;font-size:11px;color:#8c9cad;letter-spacing:.6px}
  .desc{font-size:12px;line-height:1.8;color:#465a6e;background:#f8fafd;border:1px solid #eef3f8;
    border-radius:6px;padding:10px 11px;margin:8px 0 4px}
  .lnk{display:flex;gap:7px;align-items:flex-start;font-size:11.5px;line-height:1.6;color:#465a6e;
    padding:5px 0;border-bottom:1px dashed #edf2f7;cursor:pointer}
  .lnk:hover{color:#1f4e79}
  .lnk .tag{flex:0 0 auto;font-size:9.5px;padding:1px 5px;border-radius:8px;background:#f0f5fa;
    color:#6d87a0;border:1px solid #e3ebf3;margin-top:1px}
  .lnk .txt{min-width:0}
  .bars{margin:6px 0 12px}
  .bar{display:flex;align-items:center;gap:7px;font-size:11px;color:#5a6d80;height:19px}
  .bar .n{width:34px;text-align:right;color:#9aabbb;font-variant-numeric:tabular-nums}
  .bar .k{width:38px}
  .bar .track{flex:1;height:6px;background:#f0f5fa;border-radius:3px;overflow:hidden}
  .bar .fill{height:100%;border-radius:3px}
  .note{font-size:10.5px;line-height:1.7;color:#9aabbb;margin-top:14px;border-top:1px solid #f0f4f8;padding-top:10px}
  .pill{display:inline-block;font-size:10px;padding:1px 7px;border-radius:9px;background:#e8f1f9;color:#2f5d8c;border:1px solid #cfe0ef;margin-left:8px;vertical-align:1px}
  .backlink{font-size:11px;color:#2f5d8c;cursor:pointer;margin-bottom:10px;display:inline-block}
  .backlink:hover{text-decoration:underline}
  ::-webkit-scrollbar{width:8px;height:8px}
  ::-webkit-scrollbar-thumb{background:#dbe4ed;border-radius:4px}

  @media (max-width:900px){
    aside{position:absolute;right:0;top:0;bottom:0;width:82%;flex:none;box-shadow:-6px 0 24px rgba(20,50,80,.12);z-index:5}
    .legend{display:none}
    .hint{display:none}
  }
</style>
</head>
<body>
<div class="app">
  <header>
    <div>
      <h1>知识图谱 · 研究主题</h1>
      <div class="stats" id="stats">载入中…</div>
    </div>
    <div class="stamp" id="stamp"></div>
  </header>

  <div class="toolbar">
    <div class="search">
      <svg width="13" height="13" viewBox="0 0 16 16" fill="none"><circle cx="7" cy="7" r="4.6" stroke="#5b7f9e" stroke-width="1.4"/><path d="M10.6 10.6L14 14" stroke="#5b7f9e" stroke-width="1.4" stroke-linecap="round"/></svg>
      <input id="q" placeholder="搜索卡片标题、别名、类型或 id">
    </div>
    <label class="chk"><input type="checkbox" data-layer="formal" checked><span>正式关系</span></label>
    <label class="chk"><input type="checkbox" data-layer="primary" checked><span>主归属</span></label>
    <label class="chk"><input type="checkbox" data-layer="aux" checked><span>辅助归属</span></label>
    <label class="chk"><input type="checkbox" data-layer="book" checked><span>书·章</span></label>
    <label class="chk"><input type="checkbox" data-layer="chapter" checked><span>章·主题</span></label>
    <span class="sep"></span>
    <label class="chk"><input type="checkbox" data-layer="division" checked><span>派生·分工</span></label>
    <label class="chk"><input type="checkbox" data-layer="cocite" checked><span>派生·共引</span></label>
    <span class="hit" id="hit"></span>
    <span class="sep"></span>
    <div class="seg" id="layoutseg">
      <button data-layout="nebula" class="on">专题星云</button>
      <button data-layout="force">力导向</button>
      <button data-layout="group">分组网格</button>
    </div>
    <button class="btn" id="reset">重置视图</button>
    <div class="hint">拖动平移，滚轮缩放，拖节点可钉住；点击查看详情</div>
  </div>

  <main>
    <div class="canvas-wrap" id="wrap">
      <canvas id="cv"></canvas>
      <div class="tip" id="tip"></div>
      <div class="legend">
        <div><i style="border-top-color:#3a4a5a"></i>正式关系（<span id="lg-formal">0</span>）</div>
        <div><i style="border-top-color:#a9bdd3"></i>主归属</div>
        <div><i style="border-top-color:#b9c9d9;border-top-style:dashed"></i>辅助归属</div>
        <div><i style="border-top-color:#17334f"></i>书 → 章</div>
        <div><i style="border-top-color:#6f8aa6"></i>章 → 主题</div>
        <div><i style="border-top-color:#c98a3c;border-top-style:dashed"></i>派生·分工</div>
        <div><i style="border-top-color:#d3dbe4;border-top-style:dotted;border-top-width:2px"></i>派生·共引</div>
        <div class="muted">虚线层为派生，不计入正式关系</div>
        <div class="muted" id="lg-layout">力导向：位置只表邻近，不表章节</div>
        <div class="muted">卡片标题在放大到 70% 以上才显示</div>
      </div>
      <div class="zoombox">
        <button id="zin" title="放大">+</button>
        <button id="zout" title="缩小">−</button>
        <button id="zfit" title="适应窗口">⤢</button>
      </div>
      <div class="unm" id="unm"></div>
    </div>
    <aside id="panel"></aside>
  </main>
</div>

<script>const DATA = __GRAPH_DATA__;</script>
<script>
(function(){
  "use strict";
  const NODES = DATA.nodes, LINKS = DATA.links, META = DATA.meta, RULES = DATA.rules;
  const TYPE_ZH = {term:"术语",idea:"观念",culture:"文化",work:"作品",procedure:"工序",person:"人物",
                   publication:"出版物",institution:"机构",event:"事件",place:"地点",building:"建筑",archive:"档案"};
  const TYPE_COLOR = {term:"#3f8fc0",idea:"#8b6cc4",culture:"#d08f3c",work:"#e06a6e",
                      procedure:"#43a072",person:"#c0789c",publication:"#6b88b0",institution:"#7f93a8",
                      event:"#4fa8a8",place:"#9b8fc4",building:"#c47f5c",archive:"#8896a8",family:"#a8a0c0"};
  const byId = {};
  NODES.forEach(n=>{ byId[n.id]=n; n.r = n.kind==="ku"?6.2:(n.kind==="topic"?0:0); });

  const kus = NODES.filter(n=>n.kind==="ku");
  const FF = ()=>getComputedStyle(document.body).fontFamily;
  let layout = "nebula";

  // 标签盒：力导向的碰撞按实际字宽算，字才不会叠在一起
  function measureLabels(){
    NODES.forEach(n=>{
      if(n.kind==="ku"){
        ctx.font='11px '+FF();
        const w = ctx.measureText(n.label).width;
        n._lw = Math.min(98, Math.ceil(w)+8);
        n._lh = w>84 ? 26 : 16;
      } else if(n.kind==="chapter"){
        ctx.font='600 11px '+FF();
        n._lw = Math.max(50, Math.ceil(ctx.measureText(n.label).width)+16);
        n._lh = 26;
      } else if(n.kind==="topic"){
        ctx.font='600 13px '+FF();
        n._lw = Math.min(236, Math.ceil(ctx.measureText(n.label).width)+26);
        n._lh = 32;
      } else {
        n._lw = 208; n._lh = 46;
      }
    });
  }

  // ── 布局 A：分组网格（纲领在上，两章各一行主题，卡片按主题分列） ──
  const COL_W = 98, ROW_H = 64, HEAD = 86, MAX_COLS = 12;
  const rows = [];
  function computeGrid(){
    rows.length = 0;
    // 章节顺序取 meta.chapters（来自 registry/books.yaml），前端不猜也不写死
    const seen = new Set(NODES.filter(n=>n.kind==="topic").map(t=>t.chapter));
    const order = META.chapters.map(c=>c.code).filter(c=>seen.has(c));
    seen.forEach(c=>{ if(!order.includes(c)) order.push(c); });   // 未声明的不丢，排最后
    const byRow = {};
    order.forEach(c=>byRow[c]=[]);
    NODES.filter(n=>n.kind==="topic").forEach(t=>{ (byRow[t.chapter]||(byRow[t.chapter]=[])).push(t); });
    order.forEach(ch=>{
      const list = byRow[ch];
      if(!list.length) return;
      const total = list.reduce((s,t)=>s+t.primary_count,0);
      const leafRows = Math.max(2, Math.min(8, Math.ceil(total/MAX_COLS)));
      const items = list.map(t=>{
        const cols = Math.max(1, Math.min(10, Math.ceil(t.primary_count/leafRows)));
        return {t, cols, w: cols*COL_W + 26};
      });
      rows.push({ch, chapter_name:list[0].chapter_name, items,
                 width:items.reduce((s,i)=>s+i.w,0), height:HEAD + leafRows*ROW_H + 10});
    });
    let yTop = 112;
    rows.forEach(r=>{
      r.y = yTop;
      let x = -r.width/2;
      r.items.forEach(it=>{
        it.t.x = x + it.w/2;
        it.t.y = r.y;
        it.t._gw = it.w - 12;
        x += it.w;
      });
      yTop += r.height + 70;
    });
    rows.forEach(r=>{
      r.items.forEach(it=>{
        const members = NODES.filter(n=>n.kind==="ku" && n.primary===it.t.id);
        members.sort((a,b)=> (a.blocks[0]||"").localeCompare(b.blocks[0]||"") || a.id.localeCompare(b.id));
        members.forEach((n,i)=>{
          const c = i % it.cols, rr = Math.floor(i/it.cols);
          n.x = it.t.x + (c-(it.cols-1)/2)*COL_W;
          n.y = it.t.y + HEAD + rr*ROW_H;
        });
        it.t._cols = it.cols;
        it.t._memberCount = members.length;
      });
    });
    const unm = NODES.filter(n=>n.kind==="ku" && !n.mounted);
    const lastBottom = rows.length ? rows[rows.length-1].y + rows[rows.length-1].height : 300;
    // 章：有主题的章立在各自章带左侧；还没产出卡片的章排在末尾一行，不许在网格布局里消失
    rows.forEach(r=>{
      const cn = byId[r.ch];
      // 章节点放在本带上沿左端（章名文字的位置），不放到带外左侧：
      // 放带外会把「书→章」的线拉成横穿全图的长斜线，网格就不像网格了
      if(cn){ cn.x = -r.width/2 + 46; cn.y = r.y - 82; }
    });
    const noRow = NODES.filter(n=>n.kind==="chapter" && !rows.some(r=>r.ch===n.id))
      .sort((a,b)=>a.no-b.no);
    noRow.forEach((n,i)=>{
      n.x = (i-(noRow.length-1)/2)*104;
      n.y = lastBottom + 44;
    });
    unm.forEach((n,i)=>{
      n.x = (i-(unm.length-1)/2)*COL_W;
      n.y = lastBottom + (noRow.length?118:44);
    });
    const program = NODES.find(n=>n.kind==="program");
    program.x = 0; program.y = -84;
  }

  // ── 布局 A2：专题星云（每个专题是一团星云的核，卡片绕核聚成云盘） ──
  // 与力导向的区别：力导向是「书—章—主题—卡」四层放射，章节撑起骨架；
  // 星云把专题放到第一视觉层——每团就是一个专题，卡片是绕着它的星点，
  // 云团之间靠斥力散开、不重叠，章只作为专题核外的一圈淡标注。
  // 一切从 hash(id) 与成员序号推出，无随机数：同一份卡片每次画出同一片星云。
  const GOLDEN = 2.399963229728653;   // 黄金角，孙氏螺旋排布，天然均匀不叠
  const nebulaR = {};
  function computeNebula(){
    const topics = NODES.filter(n=>n.kind==="topic");
    const byTopic = {};
    topics.forEach(t=>byTopic[t.id]=[]);
    NODES.filter(n=>n.kind==="ku" && n.primary).forEach(n=>{
      if(byTopic[n.primary]) byTopic[n.primary].push(n);
    });
    // 云盘半径随成员数开方增长：题大则云大，但不会压垮相邻的题。
    topics.forEach((t,i)=>{
      const m = byTopic[t.id].length;
      nebulaR[t.id] = 34 + Math.sqrt(m)*24;
      // 云色按章渐变、章内用 id 微扰：同章相近、跨章有序，不再是 615 团随机撞色。
      t._nebHue = 196 + ((t.chapter_no||1)-1)*2.35 + ((hash(t.id)%13)-6)*0.9;
      const a = i*GOLDEN + (hash(t.id)%360)*Math.PI/180;   // 相位按 id 定，重排不跳
      const r = 40*Math.sqrt(i+1);
      t.x = Math.cos(a)*r; t.y = Math.sin(a)*r;
    });
    // 云团中心斥力松弛：只推专题核，不推卡片。三层力度——
    // ① 硬碰撞：云盘保底间距（半径和 + 呼吸量），保证不互相盖住；
    // ② 软斥力：近邻之间还有一圈温和推力，让云团铺得开、中心不堆；
    // ③ 降温收敛：步子由大变小，大云团让位少、小云团让位多，布局稳定不振荡。
    const NEB_STEPS = 220;
    for(let step=0; step<NEB_STEPS; step++){
      const cool = 1 - step/(NEB_STEPS+1);
      const gain = 0.34*cool;
      const dxs=new Float64Array(topics.length), dys=new Float64Array(topics.length);
      for(let i=0;i<topics.length;i++){
        for(let j=i+1;j<topics.length;j++){
          const A=topics[i], B=topics[j];
          let dx=A.x-B.x, dy=A.y-B.y, d2=dx*dx+dy*dy;
          if(d2<0.01){ dx=(hash(A.id)%17-8)*0.3+0.1; dy=(hash(B.id)%17-8)*0.3+0.1; d2=dx*dx+dy*dy; }
          const d=Math.sqrt(d2);
          const need=(nebulaR[A.id]+nebulaR[B.id])*1.05 + 48;
          let push=0;
          if(d < need) push=(need-d)/d*0.5;                       // ① 硬碰撞
          const soft=need*1.5;
          if(d < soft) push += (soft-d)/soft*0.022*cool;          // ② 软斥力，随降温退场
          if(push){ dxs[i]+=dx*push; dys[i]+=dy*push; dxs[j]-=dx*push; dys[j]-=dy*push; }
        }
      }
      for(let i=0;i<topics.length;i++){
        const t=topics[i];
        const w = 1/(1+nebulaR[t.id]/90);   // ③ 大云稳、小云让位
        t.x += dxs[i]*gain*w; t.y += dys[i]*gain*w;
      }
    }
    // 成员落位：黄金角螺旋铺成「环带」——中心留白给核，卡片围成一圈同心点环。
    // 角度按卡片 id 定相位，同一份卡片每次画出同一组环。
    topics.forEach(t=>{
      const ms=byTopic[t.id];
      const R=nebulaR[t.id];
      ms.forEach((n,i)=>{
        const a=i*GOLDEN + (hash(t.id)%97)*0.1;
        // 环带内沿 0.58R、外沿 R，按面积均匀铺点，中心空出放浅色核。
        const f=(i+0.5)/Math.max(1,ms.length);
        const rr=R*(0.58 + 0.42*Math.sqrt(f));
        n.x=t.x+Math.cos(a)*rr; n.y=t.y+Math.sin(a)*rr;
      });
    });
    // 章：立在本章所有专题核的质心外一圈，只作淡标注，不进云盘。
    NODES.filter(n=>n.kind==="chapter").forEach(ch=>{
      const ts=topics.filter(t=>t.chapter===ch.id);
      if(ts.length){
        let cx=0,cy=0; ts.forEach(t=>{cx+=t.x;cy+=t.y;}); cx/=ts.length; cy/=ts.length;
        const a=Math.atan2(cy,cx)||0, ext=90;
        ch.x=cx+Math.cos(a)*ext; ch.y=cy+Math.sin(a)*ext;
      }
    });
    // 未挂载：不进任何云团，散在最外圈。
    const unm=NODES.filter(n=>n.kind==="ku" && !n.mounted);
    let maxR=0; topics.forEach(t=>{const d=Math.hypot(t.x,t.y)+nebulaR[t.id]; if(d>maxR)maxR=d;});
    unm.forEach((n,i)=>{
      const a=i*GOLDEN, rr=maxR+70+18*Math.sqrt(i+1);
      n.x=Math.cos(a)*rr; n.y=Math.sin(a)*rr;
    });
    const program=NODES.find(n=>n.kind==="program");
    if(program){ program.x=0; program.y=0; }
  }

  // ── 布局 B：力导向（弹簧 + 平方反比斥力 + 标签碰撞 + 降温） ──
  // 弹簧长度按边的语义分档：纲领→主题最长，主归属最短；斥力按节点体量分档。
  // 位置只表达连接强弱，不表达章节顺序——章节由颜色与右侧详情交代。
  const L_LEN = {book:300, chapter:132, primary:74, aux:116, division:92, cocite:132, formal:96};
  const L_K   = {book:0.010, chapter:0.055, primary:0.090, aux:0.030, division:0.070, cocite:0.012, formal:0.06};
  const CHARGE = {ku:5400, topic:46000, chapter:30000, program:400000};
  // 章固定在一条环上：书在中心，36 章沿环散开，主题与卡片再往外——这才是「从书往外发散」，
  // 而不是一堆主题围着中心乱挤。R_CH 随章数自适应，章多则环大。
  let R_CH = 520;
  const GRAV = 0.0072;
  let alpha = 1;
  // 迭代步数随节点数反比收缩：斥力是 O(N²)，2600 个节点还按 460 步跑，首屏要等很久
  const SIM_STEPS = NODES.length > 2400 ? 32 : (NODES.length > 1600 ? 200 : 420);
  const pinned = {};

  function refreshBox(n){
    if(n.kind==="ku"){ n._bx=n.x; n._by=n.y+8+n._lh/2; n._bw=n._lw; n._bh=n._lh; }
    else if(n.kind==="chapter"){ n._bx=n.x; n._by=n.y+7; n._bw=n._lw||58; n._bh=44; }
    else if(n.kind==="topic"){ n._bx=n.x; n._by=n.y+8; n._bw=n._lw||120; n._bh=50; }  // 含下方「N 张 · 第 x 章」
    else { n._bx=n.x; n._by=n.y; n._bw=208; n._bh=46; }
  }

  function physics(){
    const N = NODES.length;
    const dxs = new Float64Array(N), dys = new Float64Array(N);
    NODES.forEach(refreshBox);
    const ix = {};
    for(let i=0;i<N;i++) ix[NODES[i].id] = i;

    // 弹簧
    for(let li=0; li<LINKS.length; li++){
      const l = LINKS[li], i = ix[l.source], j = ix[l.target];
      if(i===undefined || j===undefined) continue;
      const A = NODES[i], B = NODES[j];
      let dx = B.x-A.x, dy = B.y-A.y;
      let d = Math.sqrt(dx*dx+dy*dy) || 0.001;
      const L = L_LEN[l.kind]||110, k = L_K[l.kind]||0.02;
      const f = (d-L)*k/d;
      dxs[i]+=dx*f; dys[i]+=dy*f; dxs[j]-=dx*f; dys[j]-=dy*f;
    }

    // 斥力 + 标签碰撞：只查邻桶。
    // 2600 个知识元两两算是每步三百多万对，力导向首屏要等几十秒；
    // 按 180px 分桶后每个节点只看周围 9 桶，结果几乎一样，步数是原来的十几分之一。
    const BIN = 100;
    const grid = new Map();
    for(let i=0;i<N;i++){
      const nd = NODES[i];
      const key = Math.floor(nd.x/BIN)+","+Math.floor(nd.y/BIN);
      const arr = grid.get(key);
      if(arr) arr.push(i); else grid.set(key, [i]);
    }
    for(let i=0;i<N;i++){
      const A = NODES[i], ca = CHARGE[A.kind]||7000;
      const gx = Math.floor(A.x/BIN), gy = Math.floor(A.y/BIN);
      for(let ox=-1; ox<=1; ox++){
        for(let oy=-1; oy<=1; oy++){
          const arr = grid.get((gx+ox)+","+(gy+oy));
          if(!arr) continue;
          for(let t=0; t<arr.length; t++){
            const j = arr[t];
            if(j<=i) continue;
            const B = NODES[j];
            let dx = A.x-B.x, dy = A.y-B.y;
            let d2 = dx*dx+dy*dy;
            if(d2 < 0.01){
              dx = ((hash(A.id)%9)-4)*0.7+0.3;
              dy = ((hash(B.id)%9)-4)*0.7+0.3;
              d2 = dx*dx+dy*dy;
            }
            if(d2 < 313600){                              // 560 外截断，省算力
              const d = Math.sqrt(d2);
              const f = (ca + (CHARGE[B.kind]||7000)) * 0.5 / d2;
              dxs[i]+=dx/d*f; dys[i]+=dy/d*f;
              dxs[j]-=dx/d*f; dys[j]-=dy/d*f;
            }
            const cx = (A._bw+B._bw)/2 + 10 - Math.abs(A._bx-B._bx);
            const cy = (A._bh+B._bh)/2 + 9  - Math.abs(A._by-B._by);
            if(cx>0 && cy>0){
              // 碰撞是硬约束：直接落位，不参与降温，否则最后仍会留几个压字
              const pa = !!pinned[A.id] || A.kind==="chapter" || A.kind==="program";
              const pb = !!pinned[B.id] || B.kind==="chapter" || B.kind==="program";
              if(!(pa&&pb)){
                const ka = pa?0:(pb?1:0.5), kb = pb?0:(pa?1:0.5);
                if(cx<cy){
                  const t2=(A._bx>=B._bx?1:-1)*cx*0.55;
                  A.x+=t2*ka; B.x-=t2*kb; A._bx+=t2*ka; B._bx-=t2*kb;
                } else {
                  const t2=(A._by>=B._by?1:-1)*cy*0.55;
                  A.y+=t2*ka; B.y-=t2*kb; A._by+=t2*ka; B._by-=t2*kb;
                }
              }
            }
          }
        }
      }
    }

    // 向心 + 降温积分
    const T = 1.4 + 32*alpha;
    for(let i=0;i<N;i++){
      const n = NODES[i];
      // 书与章是骨架，不是被力推着跑的节点：书钉在中心、章钉在环上的固定角度，
      // 这样任何迭代次数下图形都是「书在中心、36 章等角散开」，不会缩成偏心一团。
      if(n.kind==="program"){ n.x=0; n.y=0; continue; }
      if(n.kind==="chapter"){
        const a = (n._ang===undefined ? 0 : n._ang);
        n.x = Math.cos(a)*R_CH; n.y = Math.sin(a)*R_CH; continue;
      }
      if(pinned[n.id]){ n.x = pinned[n.id][0]; n.y = pinned[n.id][1]; continue; }
      const g = n.kind==="program" ? GRAV*0.12 : (n.kind==="chapter" ? GRAV*0.4
                : (n.kind==="topic" ? GRAV*2.4 : GRAV*(n.mounted?1:0.0)));
      let mx = dxs[i] - n.x*g, my = dys[i] - n.y*g;
      if(n.kind==="chapter"){
        const d = Math.hypot(n.x,n.y)||1, kk = 0.030;
        mx += -(n.x/d)*(d-R_CH)*kk;
        my += -(n.y/d)*(d-R_CH)*kk;
      }
      if(n.kind==="ku" && n.mounted===false){
        // 未挂载的卡没有弹簧约束，只给一个到中心的半径约束：停在主题环外，不飞走
        const d = Math.hypot(n.x,n.y)||1, target = R_CH + 340, kk = 0.034;
        mx += -(n.x/d)*(d-target)*kk;
        my += -(n.y/d)*(d-target)*kk;
      }
      const m = Math.sqrt(mx*mx+my*my);
      if(m > T){ mx = mx/m*T; my = my/m*T; }
      n.x += mx; n.y += my;
    }
    alpha *= 0.9865;
    if(alpha < 0.02) alpha = 0.02;
  }

  // 收尾：只做碰撞，把力平衡后残留的几处压字解干净。
  // 同样按桶查邻居——原来这里是 N²，2600 节点跑一轮就 340 万对，是首屏卡顿的主因。
  function deoverlap(rounds){
    const BIN = 100;
    for(let it=0; it<rounds; it++){
      NODES.forEach(refreshBox);
      const grid = new Map();
      for(let i=0;i<NODES.length;i++){
        const n = NODES[i];
        const key = Math.floor(n._bx/BIN)+","+Math.floor(n._by/BIN);
        const arr = grid.get(key);
        if(arr) arr.push(i); else grid.set(key,[i]);
      }
      let moved = 0;
      for(let i=0;i<NODES.length;i++){
        const A=NODES[i];
        const pa = !!pinned[A.id] || A.kind==="chapter" || A.kind==="program";
        const gx = Math.floor(A._bx/BIN), gy = Math.floor(A._by/BIN);
        for(let ox=-1; ox<=1; ox++){
          for(let oy=-1; oy<=1; oy++){
            const arr = grid.get((gx+ox)+","+(gy+oy));
            if(!arr) continue;
            for(let t=0;t<arr.length;t++){
              const j = arr[t];
              if(j<=i) continue;
              const B = NODES[j];
              const pb = !!pinned[B.id] || B.kind==="chapter" || B.kind==="program";
              if(pa&&pb) continue;
              const cx=(A._bw+B._bw)/2+10-Math.abs(A._bx-B._bx);
              const cy=(A._bh+B._bh)/2+9 -Math.abs(A._by-B._by);
              if(cx<=0||cy<=0) continue;
              const ka=pa?0:(pb?1:0.5), kb=pb?0:(pa?1:0.5);
              if(cx<cy){
                const d=(A._bx>=B._bx?1:-1)*cx*0.55;
                A.x+=d*ka; B.x-=d*kb; A._bx+=d*ka; B._bx-=d*kb;
              } else {
                const d=(A._by>=B._by?1:-1)*cy*0.55;
                A.y+=d*ka; B.y-=d*kb; A._by+=d*ka; B._by-=d*kb;
              }
              moved++;
            }
          }
        }
      }
      if(!moved) break;
    }
  }

  // 初始落位：先按「书—章—主题—卡」摆好，再由力导向微调。
  // 全从原点起步的话，36 章要先互相推开才成形，收敛慢且容易挤成一团。
  function seed(){
    const book = NODES.find(n=>n.kind==="program");
    if(book){ book.x=0; book.y=0; }
    const chs = NODES.filter(n=>n.kind==="chapter").sort((a,b)=>a.no-b.no);
    R_CH = Math.max(360, 300 + chs.length*11);   // 章多则环大：37 章要 700 才不挤
    const byCh = {};
    // 角度按章的分量分配（卡片数 + 常数底），不是平均分：
    // 平均分的话，第 13、17 章各三百多张卡挤在同一小段弧上，图就长成一个偏心的瘤；
    // 加权后每章占的弧长与它要装的内容成比例，整张图才是均匀的放射结构。
    const w = chs.map(n=>Math.max(1, n.cards) + 40);
    const wsum = w.reduce((a,b)=>a+b, 0) || 1;
    let acc = 0;
    chs.forEach((n,i)=>{
      const span = w[i]/wsum*2*Math.PI;
      const a = -Math.PI/2 + acc + span/2;
      acc += span;
      n.x = Math.cos(a)*R_CH; n.y = Math.sin(a)*R_CH; n._ang = a;
      n._span = span;
      byCh[n.id] = n;
    });
    NODES.filter(n=>n.kind==="topic").forEach(t=>{
      const p = byCh[t.chapter];
      const a = p ? Math.atan2(p.y,p.x) : 0;
      t.x = (p?p.x:0) + Math.cos(a)*150 + ((hash(t.id)%60)-30);
      t.y = (p?p.y:0) + Math.sin(a)*150 + ((hash(t.id)%60)-30);
    });
    const mounted = NODES.filter(n=>n.kind==="ku" && n.primary);
    mounted.forEach((n,i)=>{
      const t = byId[n.primary];
      const a = i*2.399963, r = 26 + (i%11)*7;
      n.x = (t?t.x:0) + Math.cos(a)*r;
      n.y = (t?t.y:0) + Math.sin(a)*r;
    });
    NODES.filter(n=>n.kind==="ku" && !n.mounted).forEach((n,i)=>{
      const a = i*2.399963;
      n.x = Math.cos(a)*(R_CH+320); n.y = Math.sin(a)*(R_CH+320);
    });
  }

  let simRaf = 0;
  function settle(steps){ for(let i=0;i<steps;i++) physics(); deoverlap(NODES.length>2400?5:30); }
  function runSim(steps, done){
    cancelAnimationFrame(simRaf);
    let left = steps;
    (function tick(){
      const n = Math.min(8, left);
      for(let i=0;i<n;i++) physics();
      left -= n;
      draw();
      if(left>0){ simRaf = requestAnimationFrame(tick); }
      else { deoverlap(12); draw(); if(done) done(); }
    })();
  }
  function tweenTo(to, done){
    const from = NODES.map(n=>[n.x,n.y]);
    const t0 = performance.now(), dur = 520;
    // 说明：from 必须在调用方改坐标之前取。setLayout 已保证先备份再 compute。
    cancelAnimationFrame(simRaf);
    (function step(now){
      const p = Math.min(1,(now-t0)/dur);
      const e = p<0.5 ? 2*p*p : 1-Math.pow(-2*p+2,2)/2;
      NODES.forEach((n,i)=>{ n.x = from[i][0]+(to[i][0]-from[i][0])*e; n.y = from[i][1]+(to[i][1]-from[i][1])*e; });
      draw();
      if(p<1) simRaf = requestAnimationFrame(step); else if(done) done();
    })(t0);
  }

  function setLayout(mode, animate){
    layout = mode;
    document.querySelectorAll("[data-layout]").forEach(b=>b.classList.toggle("on", b.getAttribute("data-layout")===mode));
    for(const k in pinned) delete pinned[k];
    document.getElementById("lg-layout").textContent =
      mode==="nebula" ? "专题星云：每个专题是一团云核，位置只表归属不表章节"
      : (mode==="group" ? "分组网格：按章分带、带内按主题分列"
      : "力导向：位置只表邻近，不表章节");
    if(mode==="nebula"){
      const from=NODES.map(n=>[n.x,n.y]);
      computeNebula();
      const to=NODES.map(n=>[n.x,n.y]);
      if(animate){
        NODES.forEach((n,i)=>{ n.x=from[i][0]; n.y=from[i][1]; });
        tweenTo(to, ()=>fit(true));
      } else fit(false);
    } else if(mode==="group"){
      const from = NODES.map(n=>[n.x,n.y]);          // 先备份当前位置
      computeGrid();                                  // 再把目标写进 n.x/n.y
      const to = NODES.map(n=>[n.x,n.y]);
      if(animate){
        NODES.forEach((n,i)=>{ n.x=from[i][0]; n.y=from[i][1]; });  // 回到备份
        tweenTo(to, ()=>fit(true));                   // tweenTo 里取到的 from 就是备份
      } else fit(true);
    } else {
      seed();
      alpha = 0.95;
      if(animate) runSim(SIM_STEPS, ()=>fit(true));
      else { settle(SIM_STEPS-80); fit(false); }
    }
  }

  // ── 相机 ──
  const cv = document.getElementById("cv"), ctx = cv.getContext("2d");
  const wrap = document.getElementById("wrap");
  let cam = {x:0, y:0, k:0.6}, W=0, H=0, dpr=1;
  function resize(){
    dpr = window.devicePixelRatio || 1;
    W = wrap.clientWidth; H = wrap.clientHeight;
    cv.width = Math.round(W*dpr); cv.height = Math.round(H*dpr);
    cv.style.width = W+"px"; cv.style.height = H+"px";
  }
  function apply(){ ctx.setTransform(dpr*cam.k,0,0,dpr*cam.k, dpr*(W/2 - cam.x*cam.k), dpr*(H/2 - cam.y*cam.k)); }
  function toScreen(x,y){ return [ (x-cam.x)*cam.k + W/2, (y-cam.y)*cam.k + H/2 ]; }
  function toWorld(sx,sy){ return [ (sx-W/2)/cam.k + cam.x, (sy-H/2)/cam.k + cam.y ]; }

  function bounds(){
    let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    NODES.forEach(n=>{
      const w = n.kind==="program" ? 208 : (n.kind==="topic" ? (n._lw||120) : n._lw);
      const top = n.kind==="ku" ? n.y-14 : n.y-(n._lh||32)/2-16;
      const bot = n.kind==="ku" ? n.y+(n._lh||16)+14 : n.y+(n._lh||32)/2+20;
      x0=Math.min(x0,n.x-w/2-6); x1=Math.max(x1,n.x+w/2+6);
      y0=Math.min(y0,top); y1=Math.max(y1,bot);
    });
    return {x0,y0,x1,y1};
  }
  function fit(animate){
    const b = bounds();
    const padX = 40, padTop = 30, padBottom = 92;
    const k = Math.min((W-padX*2)/(b.x1-b.x0), (H-padTop-padBottom)/(b.y1-b.y0), 1.12);
    const target = {k:Math.max(k,0.18), x:(b.x0+b.x1)/2, y:(b.y0+b.y1)/2 - 8};
    if(animate) animateTo(target); else { cam = target; draw(); }
  }

  let anim = null;
  function animateTo(t){
    const from = {...cam}, t0 = performance.now(), dur = 460;
    cancelAnimationFrame(anim);
    (function step(now){
      const p = Math.min(1,(now-t0)/dur), e = 1-Math.pow(1-p,3);
      cam.k = from.k + (t.k-from.k)*e;
      cam.x = from.x + (t.x-from.x)*e;
      cam.y = from.y + (t.y-from.y)*e;
      draw();
      if(p<1) anim = requestAnimationFrame(step);
    })(t0);
  }
  function fitNodes(list){
    let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
    list.forEach(n=>{
      const w = n.kind==="program" ? 208 : (n._lw||120);
      x0=Math.min(x0,n.x-w/2); x1=Math.max(x1,n.x+w/2);
      y0=Math.min(y0,n.y-14); y1=Math.max(y1,n.y+(n._lh||16)+14);
    });
    const padX=64, padY=64;
    const k = Math.max(0.34, Math.min(1.4, Math.min((W-padX*2)/Math.max(1,x1-x0), (H-padY*2)/Math.max(1,y1-y0))));
    animateTo({k, x:(x0+x1)/2, y:(y0+y1)/2});
  }
  function focusNode(n, k){
    const kk = k || Math.max(cam.k, 0.85);
    animateTo({x:n.x, y:n.y + (n.kind==="topic"?60:0), k:kk});
  }

  // ── 交互状态 ──
  const layers = {formal:true, primary:true, aux:true, book:true, chapter:true, division:true, cocite:true};
  let selected = null, hovered = null, query = "", matches = null;
  const neigh = {};
  LINKS.forEach(l=>{
    (neigh[l.source] = neigh[l.source] || new Set()).add(l.target);
    (neigh[l.target] = neigh[l.target] || new Set()).add(l.source);
  });

  function visible(l){ return layers[l.kind] !== false; }
  function nodeDim(n){
    // 搜索优先：命中一律亮着，其余压暗——否则选中一张卡会把别的命中一起拖暗
    if(query && matches) return matches.has(n.id) ? 1 : 0.22;
    if(selected){
      if(n.id===selected) return 1;
      const near = neigh[selected];
      return (near && near.has(n.id)) ? 0.95 : 0.26;
    }
    return 1;
  }

  function draw(){
    apply();
    ctx.clearRect(0,0,1e9,1e9);
    // 底纹
    ctx.save();
    ctx.setTransform(dpr,0,0,dpr,0,0);
    ctx.clearRect(0,0,W,H);
    ctx.restore();

    // 章节带（仅分组网格；力导向与星云下坐标不表达章节先后）
    ctx.save();
    if(layout==="group") rows.forEach(r=>{
      let x0=1e9,x1=-1e9;
      r.items.forEach(it=>{ x0=Math.min(x0,it.t.x-it.t._w/2-90); x1=Math.max(x1,it.t.x+it.t._w/2+90); });
      const y0=r.y-54, y1=r.y+r.height-24; 
      ctx.fillStyle="rgba(47,93,140,0.045)";
      ctx.strokeStyle="rgba(47,93,140,0.18)";
      ctx.setLineDash([5,6]); ctx.lineWidth=1/cam.k;
      roundRect(x0,y0,x1-x0,y1-y0,10); ctx.fill(); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle="rgba(47,93,140,0.62)";
      ctx.font='500 11px '+getComputedStyle(document.body).fontFamily;
      ctx.textAlign="left"; ctx.textBaseline="alphabetic";
      ctx.fillText(r.chapter_name, x0+10, y0-8);
    });
    ctx.restore();

    // 边
    LINKS.forEach(l=>{
      if(!visible(l)) return;
      // 星云下章与纲领不画节点，连到它们的骨架边也就成了纯放射线，一并隐去。
      if(layout==="nebula" && (l.kind==="chapter"||l.kind==="book")) return;
      const a=byId[l.source], b=byId[l.target];
      if(!a||!b) return;
      const dim = selected ? (l.source===selected||l.target===selected?1:0.12) : (query?0.35:1);
      let color, width, dash=[];
      if(l.kind==="book"){ color="#17334f"; width=1.5; }
      else if(l.kind==="chapter"){ color="#6f8aa6"; width=1.2; }
      else if(l.kind==="program"){ color="#8fa9c2"; width=1.1; }
      else if(l.kind==="primary"){ color="#a9bdd3"; width=1; }
      else if(l.kind==="aux"){ color="#b9c9d9"; width=1; dash=[3,3]; }
      else if(l.kind==="division"){ color="#c98a3c"; width=1.4; dash=[5,3]; }
      else if(l.kind==="cocite"){ color="#d3dbe4"; width=0.9; dash=[1,3]; }
      else { color="#3a4a5a"; width=1.5; }
      ctx.save();
      // 星云里主/辅归属线收敛成云内细丝，避免云盘被线糊住；书章骨架线也压淡。
      const nebFade = layout==="nebula"
        ? (l.kind==="primary"?0.14:(l.kind==="book"||l.kind==="chapter"?0.18:(l.kind==="cocite"||l.kind==="division"?0.28:0.5)))
        : 1;
      ctx.globalAlpha = dim * (l.kind==="cocite"?0.8:0.9) * nebFade;
      ctx.strokeStyle=color; ctx.lineWidth=width/cam.k; ctx.setLineDash(dash.map(d=>d/cam.k));
      ctx.beginPath();
      ctx.moveTo(a.x,a.y);
      const mx=(a.x+b.x)/2, my=(a.y+b.y)/2;
      const dx=b.x-a.x, dy=b.y-a.y;
      const h = (hash(l.source+l.target)%2?1:-1) * (l.kind==="cocite"?14:9);
      const len=Math.hypot(dx,dy)||1;
      ctx.quadraticCurveTo(mx - dy/len*h, my + dx/len*h, b.x, b.y);
      ctx.stroke();
      ctx.restore();
    });

    // 节点
    const showLeafLabel = cam.k >= 0.70;
    NODES.forEach(n=>{
      const dim = nodeDim(n);
      ctx.save();
      ctx.globalAlpha = dim;
      if(n.kind==="program"){
        if(layout==="nebula"){
          // 纲领退到背景：一个小圆点即可，中心让给云团。
          ctx.beginPath(); ctx.arc(n.x,n.y,Math.min(22,Math.max(6,16/cam.k)),0,7);
          ctx.fillStyle="rgba(23,51,79,.22)"; ctx.fill();
          ctx.beginPath(); ctx.arc(n.x,n.y,Math.min(9,Math.max(3,7/cam.k)),0,7);
          ctx.fillStyle="#17334f"; ctx.fill();
          return;
        }
        const w=208,h=46;
        ctx.fillStyle="#17334f"; roundRect(n.x-w/2,n.y-h/2,w,h,9); ctx.fill();
        if(selected===n.id){ ctx.strokeStyle="rgba(47,93,140,.85)"; ctx.lineWidth=2/cam.k; ctx.stroke(); }
        ctx.fillStyle="#fff"; ctx.font='600 15px '+getComputedStyle(document.body).fontFamily;
        ctx.textAlign="center"; ctx.textBaseline="middle";
        ctx.fillText(n.label,n.x,n.y-6);
        ctx.fillStyle="#a6bccf"; ctx.font='9.5px '+getComputedStyle(document.body).fontFamily;
        ctx.fillText(clip(n.sub_label, 190, ctx), n.x, n.y+13);
      } else if(n.kind==="chapter"){
        if(layout==="nebula"){
          // 星云以专题为核心：章退到背景，不画节点，章名在放大后的专题副标题与右侧列表里。
          return;
        }
        const w=Math.max(58, n._lw||58), h=24;
        const st=n.status;                                  // distilled / ingested / missing
        ctx.beginPath(); roundRect(n.x-w/2,n.y-h/2,w,h,12);
        if(st==="distilled"){
          ctx.fillStyle="#24425f"; ctx.fill();
        } else {
          ctx.fillStyle="rgba(255,255,255,.92)"; ctx.fill();
          ctx.setLineDash(st==="ingested"?[4/cam.k,3/cam.k]:[2/cam.k,3/cam.k]);
          ctx.lineWidth=(st==="ingested"?1.4:1.1)/cam.k;
          ctx.strokeStyle=st==="ingested"?"rgba(36,66,95,.55)":"rgba(120,140,160,.6)";
          ctx.stroke(); ctx.setLineDash([]);
        }
        if(selected===n.id||hovered===n.id){
          ctx.setLineDash([]); ctx.lineWidth=1.8/cam.k;
          ctx.strokeStyle="rgba(36,66,95,.85)";
          roundRect(n.x-w/2-2,n.y-h/2-2,w+4,h+4,13); ctx.stroke();
        }
        ctx.fillStyle = st==="distilled" ? "#fff" : "#3d5266";
        ctx.font='600 12px '+getComputedStyle(document.body).fontFamily;
        ctx.textAlign="center"; ctx.textBaseline="middle";
        ctx.fillText(n.label, n.x, n.y);
        ctx.fillStyle = st==="distilled" ? "rgba(200,216,230,.85)" : "rgba(90,110,130,.85)";
        ctx.font='10px '+getComputedStyle(document.body).fontFamily;
        ctx.textBaseline="top";
        const sub = st==="distilled" ? (n.cards+" 张 · "+n.topics+" 题")
                  : (st==="ingested" ? "待蒸馏" : "缺正文");
        ctx.fillText(sub, n.x, n.y+h/2+5);
      } else if(n.kind==="topic"){
        if(layout==="nebula"){
          // 专题核：外圈亮环 + 实心核 + 辉光，像星云中心的那颗亮星。
          const kids=n.primary_count||0;
          const hue=n._nebHue ?? (198+(hash(n.id)%76));
          const nr=5.5+Math.min(6,Math.sqrt(kids)*0.7);   // 浅色小核，嵌在环心
          const hot=selected===n.id||hovered===n.id;
          // 参考图式核：淡灰白圆盘 + 一圈描边 + 中心小点，不用彩色辉光。
          ctx.beginPath(); ctx.arc(n.x,n.y,nr,0,7);
          ctx.fillStyle=hot?"rgba(226,236,246,.98)":"rgba(238,243,249,.95)"; ctx.fill();
          ctx.lineWidth=1.2/cam.k; ctx.strokeStyle=hot?"rgba(47,93,140,.85)":"rgba(150,172,196,.7)"; ctx.stroke();
          ctx.beginPath(); ctx.arc(n.x,n.y,Math.max(1.4/cam.k,nr*0.22),0,7);
          ctx.fillStyle=`hsla(${hue},48%,58%,.9)`; ctx.fill();
          // 参考图式深蓝黑标签，压在环心上方；615 题全显会糊，故分层：全图显大专题、放大显全部。
          const showLabel = hot || cam.k>=0.42 || (cam.k<0.42 && kids>=36);
          if(showLabel){
            // 世界坐标下用字号 fs/cam.k，屏幕上恒为 fs 像素——全图是清晰小字，放大也不变大。
            const fs=12, wfs=fs/cam.k;
            ctx.fillStyle=hot?"#12283f":"#1d3550";
            ctx.font=(hot?'600 ':'500 ')+wfs+'px '+getComputedStyle(document.body).fontFamily;
            ctx.textAlign="center"; ctx.textBaseline="bottom";
            ctx.fillText(clip(n.label, 170/cam.k, ctx), n.x, n.y-nr-6/cam.k);
            if(cam.k>=0.5 || hot){
              ctx.fillStyle="rgba(45,80,115,.72)"; ctx.font=(10/cam.k)+'px '+getComputedStyle(document.body).fontFamily;
              ctx.textBaseline="top";
              ctx.fillText(kids+" 张 · "+(n.chapter_no?("第 "+n.chapter_no+" 章"):n.chapter_name), n.x, n.y+nr+6/cam.k);
            }
          }
          return;
        }
        const w=Math.max(96, layout==="group" ? (n._gw||120) : (n._lw||120)), h=32;
        if(selected===n.id){
          ctx.save(); ctx.shadowColor="rgba(47,93,140,.45)"; ctx.shadowBlur=16;
          ctx.fillStyle="#2f5d8c"; roundRect(n.x-w/2,n.y-h/2,w,h,7); ctx.fill(); ctx.restore();
        } else {
          ctx.fillStyle="#2f5d8c"; roundRect(n.x-w/2,n.y-h/2,w,h,7); ctx.fill();
        }
        ctx.strokeStyle="rgba(255,255,255,.92)"; ctx.lineWidth=2/cam.k; ctx.stroke();
        if(selected===n.id || hovered===n.id){ ctx.strokeStyle="rgba(23,51,79,.6)"; ctx.lineWidth=1.6/cam.k; ctx.stroke(); }
        ctx.fillStyle="#fff"; ctx.font='600 13px '+getComputedStyle(document.body).fontFamily;
        ctx.textAlign="center"; ctx.textBaseline="middle";
        ctx.fillText(clip(n.label, w-14, ctx), n.x, n.y);
        ctx.fillStyle="rgba(47,93,140,.72)"; ctx.font='10px '+getComputedStyle(document.body).fontFamily;
        ctx.fillText(n.primary_count+" 张 · "+(n.chapter_no?("第 "+n.chapter_no+" 章"):n.chapter_name), n.x, n.y+h/2+12);
      } else {
        const c = TYPE_COLOR[n.type] || "#6b7b8c";
        if(layout==="nebula"){
          // 云点：无白描边、半透明，靠密集与着色成云；命中时再单独点亮。
          const hot=selected===n.id||hovered===n.id;
          const hitQ=query&&matches&&matches.has(n.id)&&selected!==n.id;
          if(hot){
            ctx.beginPath(); ctx.arc(n.x,n.y,n.r*2.2,0,7); ctx.fillStyle=c; ctx.globalAlpha=dim*0.22; ctx.fill(); ctx.globalAlpha=dim;
          }
          if(hitQ){
            ctx.beginPath(); ctx.arc(n.x,n.y,n.r+3,0,7);
            ctx.lineWidth=1.8/cam.k; ctx.strokeStyle="rgba(47,93,140,.6)"; ctx.stroke();
          }
          // 点半径按屏幕像素兜底：全图 k≈0.18 时也看得清是一颗颗彩点，不糊成雾。
          const pr=Math.max(n.r*0.9, Math.min(6/cam.k, 3.2/cam.k));
          ctx.beginPath(); ctx.arc(n.x,n.y,hot?pr*1.3:pr,0,7);
          ctx.fillStyle=c; ctx.globalAlpha=dim*(hot?1:0.95); ctx.fill();
          ctx.globalAlpha=dim;
          if(n.mounted===false){
            ctx.beginPath(); ctx.arc(n.x,n.y,n.r+2.6,0,7);
            ctx.setLineDash([2/cam.k,2/cam.k]); ctx.lineWidth=1/cam.k;
            ctx.strokeStyle="rgba(120,140,160,.8)"; ctx.stroke(); ctx.setLineDash([]);
          }
          if(hot || hitQ){
            ctx.fillStyle="#17334f"; ctx.font=(hot?'600 ':'')+'11px '+getComputedStyle(document.body).fontFamily;
            ctx.textAlign="center"; ctx.textBaseline="top";
            wrapText(n.label,92,ctx,2).forEach((ln,i)=>ctx.fillText(ln,n.x,n.y+8+i*12));
          }
          return;
        }
        if(selected===n.id || hovered===n.id){
          ctx.beginPath(); ctx.arc(n.x,n.y,9,0,7); ctx.fillStyle=c; ctx.globalAlpha=dim*0.18; ctx.fill(); ctx.globalAlpha=dim;
        }
        if(query && matches && matches.has(n.id) && selected!==n.id){
          ctx.beginPath(); ctx.arc(n.x,n.y,n.r+4.2,0,7);
          ctx.lineWidth=1.6/cam.k; ctx.strokeStyle="rgba(47,93,140,.55)"; ctx.stroke();
        }
        ctx.beginPath(); ctx.arc(n.x,n.y,n.r,0,7); ctx.fillStyle=c; ctx.fill();
        ctx.lineWidth=1.1/cam.k; ctx.strokeStyle="rgba(255,255,255,.85)"; ctx.stroke();
        if(n.mounted===false){
          ctx.beginPath(); ctx.arc(n.x,n.y,n.r+3.2,0,7);
          ctx.setLineDash([2.2/cam.k,2.2/cam.k]); ctx.lineWidth=1/cam.k;
          ctx.strokeStyle="rgba(120,140,160,.75)"; ctx.stroke(); ctx.setLineDash([]);
        }
        if(showLeafLabel || selected===n.id || hovered===n.id || (query&&matches&&matches.has(n.id))){
          ctx.fillStyle = (selected===n.id)?"#17334f":"#4b6075";
          ctx.font=(selected===n.id?'600 ':'')+'11px '+getComputedStyle(document.body).fontFamily;
          ctx.textAlign="center"; ctx.textBaseline="top";
          const lines = wrapText(n.label, 92, ctx, 2);
          lines.forEach((ln,i)=>ctx.fillText(ln, n.x, n.y+8+i*12));
        }
      }
      ctx.restore();
    });
  }

  function roundRect(x,y,w,h,r){
    ctx.beginPath();
    ctx.moveTo(x+r,y); ctx.arcTo(x+w,y,x+w,y+h,r); ctx.arcTo(x+w,y+h,x,y+h,r);
    ctx.arcTo(x,y+h,x,y,r); ctx.arcTo(x,y,x+w,y,r); ctx.closePath();
  }
  function hash(s){ let h=0; for(let i=0;i<s.length;i++){ h=(h*31+s.charCodeAt(i))|0; } return Math.abs(h); }
  function clip(s,w,ctx){ if(ctx.measureText(s).width<=w) return s; let t=s; while(t.length>1 && ctx.measureText(t+"…").width>w) t=t.slice(0,-1); return t+"…"; }
  function wrapText(s,maxW,ctx,maxLines){
    const TAIL="）)》】、，。；：!?！？,.;:";
    const out=[]; let line="";
    for(let i=0;i<s.length;i++){
      let ch=s[i];
      if(line && ctx.measureText(line+ch).width>maxW){
        if(TAIL.includes(ch)){
          // 收尾标点：连同前面的英文词整体下移到下一行，避免「）」「。」孤行
          const m = line.match(/[A-Za-z][A-Za-z\-]*$/);
          if(m && m[0].length>1){
            line = line.slice(0, line.length-m[0].length);
            ch = m[0]+ch;
          } else {
            line += ch; out.push(line); line="";          // 纯中文：标点粘本行再断
            if(out.length===maxLines-1){ line=s.slice(i+1); break; }
            continue;
          }
        } else if(/[A-Za-z\-]/.test(ch)){
          const m = line.match(/[A-Za-z\-]+$/);           // 英文词不劈开
          if(m && m[0].length>1){ line=line.slice(0,line.length-m[0].length); ch=m[0]+ch; }
        }
        if(!line){ line=ch; continue; }                    // 整行就是一个长词，硬放
        out.push(line);
        line = (ch===" ") ? "" : ch;
        if(out.length===maxLines-1){ line += s.slice(i+1); break; }
      } else line+=ch;
    }
    if(line) out.push(line);
    if(out.length>maxLines) out.length=maxLines;
    if(out.length) out[out.length-1]=clip(out[out.length-1],maxW,ctx);
    return out;
  }

  // ── 命中 ──
  function hit(sx,sy){
    let best=null, bd=1e9;
    NODES.forEach(n=>{
      const p = toScreen(n.x,n.y);
      const tw = layout==="group" ? (n._gw||120) : (n._lw||120);
      if(layout==="nebula" && n.kind==="chapter") return;   // 星云里章不绘制也不命中
      const nebTopic = layout==="nebula" && n.kind==="topic";
      let r = n.kind==="ku" ? Math.max(9, 7*cam.k)
            : (n.kind==="program"?58 : (n.kind==="chapter"?Math.max(16,(n._lw||58)*cam.k/2):Math.max(20,tw*cam.k/2)));
      let d;
      if(n.kind==="ku" || nebTopic) d = Math.hypot(p[0]-sx,p[1]-sy);
      else {
        const h = n.kind==="program"?24:(n.kind==="chapter"?14:18);
        d = (Math.abs(p[0]-sx)<r && Math.abs(p[1]-sy)<h*cam.k+8) ? Math.hypot(p[0]-sx,p[1]-sy) : 1e9;
      }
      if(nebTopic){
        const kids=n.primary_count||0;
        const nr=6+Math.min(9,Math.sqrt(kids)*0.9);
        r=Math.max(16, nr*cam.k+8);
      }
      if(d<r && d<bd){ bd=d; best=n; }
    });
    return best;
  }

  const tip = document.getElementById("tip");
  function showTip(n, sx, sy){
    if(!n){ tip.classList.remove("on"); return; }
    const extra = n.kind==="ku" ? `<i>${TYPE_ZH[n.type]||n.type}</i>`
      : (n.kind==="topic" ? `<i>${n.primary_count} 张 · ${n.range}</i>`
      : (n.kind==="chapter" ? `<i>${n.cards} 张 · ${n.topics} 题${n.status==="distilled"?"":" · 尚未产出卡片"}</i>` : ""));
    tip.innerHTML = esc(n.label) + extra;
    tip.style.left = Math.min(sx+14, W-220)+"px";
    tip.style.top = (sy+16)+"px";
    tip.classList.add("on");
  }

  // ── 面板 ──
  const panel = document.getElementById("panel");
  function esc(s){ return String(s==null?"":s).replace(/[&<>"]/g, c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }
  function showDefault(){
    const t = META.types, total = META.cards;
    const bars = Object.keys(t).sort((a,b)=>t[b]-t[a]).map(k=>{
      const pct = Math.round(t[k]/total*100);
      return `<div class="bar"><span class="k">${TYPE_ZH[k]||k}</span><span class="n">${t[k]}</span>
        <span class="track"><span class="fill" style="width:${pct}%;background:${TYPE_COLOR[k]||'#8aa'}"></span></span></div>`;
    }).join("");
    panel.innerHTML = `
      <h2>选择一个节点</h2>
      <p class="lead">${layout==="nebula"
        ? `专题星云：${META.topics} 个研究主题各是一团云核，${META.cards} 个知识元按主归属绕着各自的核聚成云盘；云团大小随题量增长，位置只表归属、不表章节先后。点亮的核就是专题，点它可看这一云团的全部卡片。滚轮缩放、拖空白处平移。`
        : (layout==="force"
        ? `这张图是《${esc(META.book.title)}》的骨架：书在中心，${META.book.chapters} 章沿环散开（深色＝已蒸馏，虚线圈＝待蒸馏，空心＝缺正文），${META.topics} 个主题挂在各自的章上，${META.cards} 个知识元再挂在主题上。距离只表示连接强弱，不表示章节先后。可拖节点钉住、滚轮缩放。`
        : `分组网格：书在上，${META.book.chapters} 章各自成带，带内按研究主题分列。`)}虚线层是派生关系，与正式关系分开计。</p>
      <div class="sect">本图口径</div>
      <p class="rule"><b>主题</b>＝原书小节：${RULES.topic}</p>
      <p class="rule"><b>主归属</b>＝${RULES.primary}</p>
      <p class="rule"><b>辅助归属</b>＝${RULES.aux}</p>
      <p class="rule"><b>正式关系</b>＝${RULES.formal}</p>
      <p class="rule"><b>派生·分工</b>＝${RULES.division}</p>
      <p class="rule"><b>派生·共引</b>＝${RULES.cocite}</p>
      <div class="sect">章（${META.chapters.length}）</div>
      <table class="kv">
        ${META.chapters.map(c=>`<tr><td>第 ${c.no} 章</td><td>${esc((c.title||"（缺正文）"))} · ${c.status==="distilled"?`${c.cards} 张 / ${c.topics} 题`:(c.status==="ingested"?"待蒸馏":"缺正文")}</td></tr>`).join("")}
      </table>
      <div class="sect">知识元类型（${total}）</div>
      <div class="bars">${bars}</div>
      <div class="sect">本图不能证明</div>
      <p class="rule">归属按证据落点算，不等于编者认定的主题归属；共引只说明两块证据重叠，不说明两张卡有语义关系；${META.formal===0?"正式关系为 0 是因为卡片关系表未填，不是因为没有关系。":"正式关系只统计卡片关系表里写明的行。"}</p>
      <div class="note">数据：${esc(META.generated)} 由 tools/graph.py 从 cards/ 与 blocks.jsonl 生成，未引入卡外知识。</div>`;
  }

  function showNode(n){
    if(n.kind==="program"){
      panel.innerHTML = `
        <h2>${esc(n.label)}</h2>
        <p class="lead">${esc(n.sub_label)}。本卷已蒸馏 ${META.cards} 个知识元，分属 ${META.topics} 个研究主题；${META.unmounted} 个知识元所引证据落在书目或综述小节，未挂主题。</p>
        <table class="kv">
          <tr><td>知识元</td><td>${META.cards}</td></tr>
          <tr><td>研究主题</td><td>${META.topics}</td></tr>
          <tr><td>主归属</td><td>${META.primary} 条</td></tr>
          <tr><td>辅助归属</td><td>${META.aux} 条</td></tr>
          <tr><td>正式关系</td><td>${META.formal} 条</td></tr>
          <tr><td>派生·分工</td><td>${META.division} 条</td></tr>
          <tr><td>派生·共引</td><td>${META.cocite} 条</td></tr>
          <tr><td>未挂载</td><td>${META.unmounted}</td></tr>
        </table>
        <div class="sect">章（${META.chapters.length}）</div>
        <table class="kv">
          ${META.chapters.map(c=>`<tr><td>第 ${c.no} 章</td><td>${esc((c.title||"（缺正文）"))} · ${c.status==="distilled"?`${c.cards} 张 / ${c.topics} 题`:(c.status==="ingested"?"待蒸馏":"缺正文")}</td></tr>`).join("")}
        </table>
        <p class="note">正式关系只认 relation-types.yaml 登记的谓词，且只从卡片「关系」表读；${META.formal===0?`这 ${META.cards} 张卡该表全空，故不计一条。`:`本卷已登记 ${META.formal} 条。`}</p>`;
      return;
    }
    if(n.kind==="chapter"){
      const topics = NODES.filter(t=>t.kind==="topic" && t.chapter===n.id);
      const kus = NODES.filter(m=>m.kind==="ku" && m.chapter===n.id);
      const types = {};
      kus.forEach(m=>types[m.type]=(types[m.type]||0)+1);
      const bars = Object.keys(types).sort((a,b)=>types[b]-types[a]).map(k=>{
        const pct = Math.round(types[k]/Math.max(1,kus.length)*100);
        return `<div class="bar"><span class="k">${TYPE_ZH[k]||k}</span><span class="n">${types[k]}</span>
          <span class="track"><span class="fill" style="width:${pct}%;background:${TYPE_COLOR[k]||'#8aa'}"></span></span></div>`;
      }).join("");
      const stTxt = n.status==="distilled" ? "已蒸馏" : (n.status==="ingested" ? "正文已入库，尚未产出卡片" : "缺正文");
      panel.innerHTML = `
        <h2>${esc(n.label)}${n.name?` ${esc(n.name)}`:""}<span class="pill">${esc(stTxt)}</span></h2>
        <p class="lead">${n.status==="distilled"
          ? `本章已蒸馏 ${n.cards} 个知识元，落在 ${n.topics} 个研究主题上。`
          : `本章${n.status==="ingested"?"正文已入库但还没有卡片——不是没有内容，是还没做。":"正文尚未入库，图上只占一个章位。"}`}</p>
        <table class="kv">
          <tr><td>所属卷</td><td>${n.vol?`第 ${n.vol} 卷${n.vol_suffix?" · "+esc(n.vol_suffix):""}`:"未标注"}</td></tr>
          <tr><td>知识元</td><td>${n.cards}</td></tr>
          <tr><td>研究主题</td><td>${n.topics}</td></tr>
          <tr><td>来源</td><td>${esc(n.doc||"—")}</td></tr>
        </table>
        ${topics.length?`<div class="sect">主题（${topics.length}）</div>
        <table class="kv">
          ${topics.sort((a,b)=>a.range.localeCompare(b.range)).map(t=>`<tr><td>${esc(t.label)}</td><td>${t.primary_count} 张</td></tr>`).join("")}
        </table>`:""}
        ${kus.length?`<div class="sect">知识元类型</div><div class="bars">${bars}</div>`:""}
        <p class="note">章的划分只来自 registry/books.yaml，不由前端的卡片数推定；0 张卡的章照样画出来。</p>`;
      return;
    }
    if(n.kind==="topic"){
      const members = NODES.filter(m=>m.kind==="ku" && m.primary===n.id)
        .sort((a,b)=>(a.blocks[0]||"").localeCompare(b.blocks[0]||""));
      const aux = NODES.filter(m=>m.kind==="ku" && (m.aux||[]).includes(n.id));
      const types = {};
      members.forEach(m=>types[m.type]=(types[m.type]||0)+1);
      const bars = Object.keys(types).sort((a,b)=>types[b]-types[a]).map(k=>{
        const pct = Math.round(types[k]/members.length*100);
        return `<div class="bar"><span class="k">${TYPE_ZH[k]||k}</span><span class="n">${types[k]}</span>
          <span class="track"><span class="fill" style="width:${pct}%;background:${TYPE_COLOR[k]}"></span></span></div>`;
      }).join("");
      panel.innerHTML = `
        <div class="backlink" id="back">← 返回总览</div>
        <h2>${esc(n.label)}${n.chapter_no?`<span class="pill">第 ${n.chapter_no} 章</span>`:""}</h2>
        <table class="kv">
          <tr><td>所属</td><td>${esc(n.chapter_name)}</td></tr>
          <tr><td>证据块</td><td>${esc(n.range)}</td></tr>
          <tr><td>主归属</td><td>${members.length} 张</td></tr>
          <tr><td>辅助归属</td><td>${aux.length} 张</td></tr>
        </table>
        <div class="sect">类型构成</div><div class="bars">${bars}</div>
        <div class="sect">挂在此主题下的知识元</div>
        ${members.map(m=>`<div class="lnk" data-go="${esc(m.id)}"><span class="tag">${TYPE_ZH[m.type]||m.type}</span><span class="txt">${esc(m.label)}</span></div>`).join("")}
        ${aux.length?`<div class="sect">辅助归属</div>`+aux.map(m=>`<div class="lnk" data-go="${esc(m.id)}"><span class="tag">辅</span><span class="txt">${esc(m.label)}</span></div>`).join(""):""}
        <p class="note">主题取自原书小节标题，卡片归属按所引块落点计，不是编者重新划类。</p>`;
      document.getElementById("back").onclick = ()=>{ selected=null; draw(); showDefault(); fit(true); };
      return;
    }
    // 卡片
    const outs = LINKS.filter(l=>l.kind!=="primary" && l.kind!=="aux" && l.kind!=="program" && (l.source===n.id||l.target===n.id));
    const divs = outs.filter(l=>l.kind==="division");
    const coc = outs.filter(l=>l.kind==="cocite").sort((a,b)=>b.weight-a.weight);
    const formal = LINKS.filter(l=>l.kind==="formal" && (l.source===n.id||l.target===n.id));
    const secs = Object.keys(n.section_counts||{}).sort((a,b)=>n.section_counts[b]-n.section_counts[a]);
    panel.innerHTML = `
      <div class="backlink" id="back">← 返回总览</div>
      <h2>${esc(n.label)}</h2>
      <div class="chips">
        <span class="chip2" style="border-color:${TYPE_COLOR[n.type]}55;color:${TYPE_COLOR[n.type]}">${esc(n.type_zh)}${n.sub_type?" · "+esc(n.sub_type):""}</span>
        <span class="chip2">${esc(n.chapter_name)}</span>
        <span class="chip2">${esc(n.evidence_status||"—")}</span>
      </div>
      <div class="mono">${esc(n.id)}</div>
      <p class="desc">${esc(n.desc||"（卡内无描述段）")}</p>
      <table class="kv">
        <tr><td>置信度</td><td>${esc(n.confidence||"—")}</td></tr>
        <tr><td>字段数</td><td>${n.fields||0}</td></tr>
        <tr><td>引用块</td><td>${(n.blocks||[]).join("、")||"—"}</td></tr>
        <tr><td>卡文件</td><td class="mono">${esc(n.path)}</td></tr>
        ${n.aliases&&n.aliases.length?`<tr><td>别名</td><td>${n.aliases.map(esc).join("、")}</td></tr>`:""}
      </table>
      <div class="sect">归属（按证据落点）</div>
      <table class="kv">
        <tr><td>主归属</td><td>${n.primary?`<span class="lnk" style="display:inline;padding:0;border:0" data-go="${esc(n.primary)}">${esc(n.primary_label)}</span>`:"—（未挂载）"}</td></tr>
        ${(n.aux_labels||[]).length?`<tr><td>辅助归属</td><td>${n.aux_labels.map(esc).join("、")}</td></tr>`:""}
        <tr><td>块分布</td><td>${secs.map(s=>esc(s)+" "+n.section_counts[s]).join("；")||"—"}</td></tr>
      </table>
      <div class="sect">正式关系（卡片关系表）</div>
      ${formal.length?formal.map(f=>`<div class="lnk" data-go="${esc(f.target)}"><span class="tag">${esc(f.predicate)}</span><span class="txt">${esc(f.target)}</span></div>`).join(""):`<p class="rule">本卡关系表为空，未计正式关系。</p>`}
      ${divs.length?`<div class="sect">派生·分工（卡内明示）</div>`+divs.map(l=>{
        const o = l.source===n.id?l.target:l.source;
        return `<div class="lnk" data-go="${esc(o)}"><span class="tag">分工</span><span class="txt">${esc((byId[o]||{}).label||o)}<br><span style="color:#8c9cad">${esc(l.note||"")}</span></span></div>`;
      }).join(""):""}
      ${coc.length?`<div class="sect">派生·共引（同章共引 ≥2 块）</div>`+coc.map(l=>{
        const o = l.source===n.id?l.target:l.source;
        return `<div class="lnk" data-go="${esc(o)}"><span class="tag">共 ${l.weight} 块</span><span class="txt">${esc((byId[o]||{}).label||o)}</span></div>`;
      }).join(""):""}
      <p class="note">共引只表示两张卡引了同一块证据，不表示二者有语义关系；正式关系须由卡片关系表登记谓词。</p>`;
    document.getElementById("back").onclick = ()=>{ selected=null; draw(); showDefault(); fit(true); };
  }

  panel.addEventListener("click", e=>{
    const el = e.target.closest("[data-go]");
    if(!el) return;
    const n = byId[el.getAttribute("data-go")];
    if(!n) return;
    selected = n.id; showNode(n); draw();
    if(n.kind!=="ku") focusNode(n, 0.8); else focusNode(n, Math.max(cam.k,0.95));
  });

  // ── 事件 ──
  let drag=null;
  cv.addEventListener("mousedown", e=>{
    const r = cv.getBoundingClientRect(), sx=e.clientX-r.left, sy=e.clientY-r.top;
    const n = hit(sx,sy);
    if(n){ drag={mode:"node", n, sx, sy, nx:n.x, ny:n.y}; }
    else { drag={mode:"pan", sx, sy, cx:cam.x, cy:cam.y}; cv.classList.add("dragging"); }
  });
  window.addEventListener("mousemove", e=>{
    const r = cv.getBoundingClientRect(), sx=e.clientX-r.left, sy=e.clientY-r.top;
    if(drag){
      if(drag.mode==="pan"){
        cam.x = drag.cx - (sx-drag.sx)/cam.k;
        cam.y = drag.cy - (sy-drag.sy)/cam.k;
      } else {
        drag.n.x = drag.nx + (sx-drag.sx)/cam.k;
        drag.n.y = drag.ny + (sy-drag.sy)/cam.k;
        if(layout==="force") pinned[drag.n.id] = [drag.n.x, drag.n.y];
      }
      showTip(null);
      draw();
      return;
    }
    const n = hit(sx,sy);
    if((n&&n.id)!==(hovered||null)){
      const changed = (n?n.id:null)!==hovered;
      hovered = n?n.id:null;
      cv.style.cursor = n?"pointer":"grab";
      showTip(n, sx, sy);
      if(changed) draw();
    }
  });
  window.addEventListener("mouseup", ()=>{
    const moved = drag && drag.mode==="node" && layout==="force";
    drag=null; cv.classList.remove("dragging");
    if(moved){ alpha = Math.max(alpha, 0.55); runSim(90); }
  });
  cv.addEventListener("wheel", e=>{
    e.preventDefault();
    const r = cv.getBoundingClientRect(), sx=e.clientX-r.left, sy=e.clientY-r.top;
    const [wx,wy] = toWorld(sx,sy);
    const k2 = Math.min(2.4, Math.max(0.16, cam.k * Math.exp(-e.deltaY*0.0014)));
    cam.k = k2; cam.x = wx - (sx-W/2)/k2; cam.y = wy - (sy-H/2)/k2;
    draw();
  }, {passive:false});

  cv.addEventListener("click", e=>{
    const r = cv.getBoundingClientRect(), sx=e.clientX-r.left, sy=e.clientY-r.top;
    const n = hit(sx,sy);
    if(n){
      selected = n.id; showNode(n); showTip(null); draw();
      if(n.kind==="topic") focusNode(n, Math.max(cam.k, 0.95));
      if(n.kind==="program") fit(true);
    } else if(selected){ selected=null; showDefault(); draw(); }
  });

  document.querySelectorAll("[data-layer]").forEach(cb=>{
    cb.addEventListener("change", ()=>{ layers[cb.getAttribute("data-layer")] = cb.checked; draw(); });
  });
  document.getElementById("reset").onclick = ()=>{
    Object.keys(layers).forEach(k=>layers[k]=true);
    document.querySelectorAll("[data-layer]").forEach(cb=>cb.checked=true);
    selected=null; hovered=null; query=""; matches=null;
    document.getElementById("q").value="";
    document.getElementById("hit").style.display="none";
    showDefault();
    for(const k in pinned) delete pinned[k];
    if(layout==="nebula"){ computeNebula(); fit(true); }
    else if(layout==="force"){ alpha = 0.9; runSim(460, ()=>fit(true)); }
    else fit(true);
  };
  document.querySelectorAll("[data-layout]").forEach(b=>{
    b.addEventListener("click", ()=>{
      const m = b.getAttribute("data-layout");
      if(m===layout) return;
      selected=null; hovered=null;
      setLayout(m, true);
      showDefault();
    });
  });
  document.getElementById("zin").onclick = ()=>animateTo({...cam, k:Math.min(2.4,cam.k*1.25)});
  document.getElementById("zout").onclick = ()=>animateTo({...cam, k:Math.max(0.16,cam.k/1.25)});
  document.getElementById("zfit").onclick = ()=>fit(true);

  const q = document.getElementById("q"), hitEl = document.getElementById("hit");
  q.addEventListener("input", ()=>{
    query = q.value.trim().toLowerCase();
    if(!query){ matches=null; hitEl.style.display="none"; draw(); return; }
    matches = new Set(NODES.filter(n=>{
      const hay = [n.label,n.id,n.type_zh,n.type,n.sub_type,(n.aliases||[]).join(" ")].join(" ").toLowerCase();
      return hay.includes(query);
    }).map(n=>n.id));
    hitEl.textContent = "命中 "+matches.size+" 个节点";
    hitEl.style.display = matches.size?"inline-block":"none";
    draw();
  });
  q.addEventListener("keydown", e=>{
    if(e.key==="Enter" && matches && matches.size){
      const hits = NODES.filter(n=>matches.has(n.id));
      if(hits.length===1){
        selected=hits[0].id; showNode(hits[0]); focusNode(hits[0], Math.max(cam.k,0.95));
      } else {
        selected=null; showDefault(); fitNodes(hits);
      }
      draw();
    }
    if(e.key==="Escape"){ q.value=""; query=""; matches=null; hitEl.style.display="none"; draw(); }
  });

  // 未挂载条
  const unm = document.getElementById("unm");
  const list = NODES.filter(n=>n.kind==="ku" && !n.mounted);
  unm.innerHTML = `<span class="ttl">未挂载的知识元（${list.length}）</span>` +
    (list.length ? list.map(n=>`<span class="chip" data-go="${esc(n.id)}"><span class="dot" style="background:${TYPE_COLOR[n.type]||"#8aa"}"></span>${esc(n.label)}</span>`).join("")
                  : `<span class="empty">全部知识元均已挂到主题</span>`);
  unm.addEventListener("click", e=>{
    const el = e.target.closest("[data-go]");
    if(!el) return;
    const n = byId[el.getAttribute("data-go")];
    selected=n.id; showNode(n); focusNode(n,1.0); draw();
  });

  // 头部
  const s = META;
  document.getElementById("stats").textContent =
    `《${s.book.title}》${s.book.chapters} 章（已蒸馏 ${s.book.distilled}） · ${s.cards} 个知识元 · ${s.topics} 个研究主题 · ${s.formal} 条正式关系 · `+
    `${s.primary} 个主归属 · ${s.aux} 个辅助归属 · 派生 ${s.division} 分工 / ${s.cocite} 共引`;
  document.getElementById("stamp").textContent = "生成于 " + s.generated;
  document.getElementById("lg-formal").textContent = s.formal;

  window.addEventListener("resize", ()=>{ resize(); fit(false); });
  window.__G = {NODES, LINKS, rows, cam:c=>cam, kus, setLayout, physics, wrapText, clip,
                layout:()=>layout, alpha:()=>alpha, pinned, settle, fit};
  resize(); measureLabels(); computeGrid();
  computeNebula(); showDefault(); fit(false); draw();
})();
</script>
</body>
</html>
