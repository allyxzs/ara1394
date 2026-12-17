"""Trilingual page for ARA 1394 (EN default, PT, ES): dawn-coral prototype bench."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1394 — Possible Futures Atelier</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -12%,#7c2d3e,transparent),radial-gradient(820px 520px at 112% 108%,#8a3b12,transparent),#170a10;color:#fff4ec}
.wrap{max-width:1220px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffd9c9;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ff6b4a,#ffb347);color:#2b0d05}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;background:linear-gradient(90deg,#fff4ec,#ffb59d);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:#f3c4b2;max-width:760px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:20px 0}
.kpi{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:16px;backdrop-filter:blur(14px)}
.kpi b{font-size:34px;display:block}.kpi span{color:#f3c4b2;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.bench{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}@media(max-width:860px){.bench{grid-template-columns:1fr}}
.col{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:26px;padding:16px;backdrop-filter:blur(14px);min-height:180px}
.col h2{margin:2px 0 12px;font-size:18px}.col h2 i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:8px}
.proj{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:20px;padding:14px;margin-bottom:12px;cursor:pointer}
.proj.sel{border-color:#ff6b4a;box-shadow:0 0 0 1px #ff6b4a,0 10px 30px rgba(255,107,74,.25)}
.proj strong{display:block;font-size:16px}.proj small{color:#f3c4b2;line-height:1.45;display:block;margin-top:3px}
.score{display:flex;align-items:center;gap:10px;margin-top:10px}.score b{font-size:26px}
.bar{flex:1;height:10px;border-radius:999px;background:rgba(255,255,255,.14);overflow:hidden}
.bar i{display:block;height:100%;border-radius:999px;background:linear-gradient(90deg,#ff6b4a,#ffb347)}
.tag{display:inline-block;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:700;background:rgba(255,179,71,.18);color:#ffd9a8;margin-top:8px}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.chip{display:inline-block;border:1px solid rgba(255,181,157,.45);color:#ffd9c9;border-radius:999px;padding:5px 12px;margin:0 6px 8px 0;font-size:13px}
ol{line-height:1.9;margin:6px 0;padding-left:22px}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#1d0b12;color:#fff4ec;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#ff6b4a,#ffb347);color:#2b0d05;cursor:pointer;margin-top:12px}
.note{color:#e8b3a0;font-size:14px;line-height:1.6;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1394</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="k_projects"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="k_hours"></span><b id="k-hours">–</b></div>
<div class="kpi"><span data-i18n="k_avg"></span><b id="k-avg">–</b></div>
<div class="kpi"><span data-i18n="k_ready"></span><b id="k-ready">–</b></div></div>
<h2 data-i18n="bench"></h2>
<div class="bench">
<section class="col"><h2><i style="background:#c08497"></i><span data-i18n="col_idea"></span></h2><div id="col-idea"></div></section>
<section class="col"><h2><i style="background:#ffb347"></i><span data-i18n="col_prototype"></span></h2><div id="col-prototype"></div></section>
<section class="col"><h2><i style="background:#ff6b4a"></i><span data-i18n="col_test"></span></h2><div id="col-test"></div></section>
</div>
<div class="grid">
<section class="card"><h2 data-i18n="plan"></h2><p class="note" data-i18n="plan_hint"></p><div id="planbox"></div></section>
<section class="card"><h2 data-i18n="materials"></h2><div id="materials"></div></section>
</div>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Possible Futures Atelier",subtitle:"A dawn-coral prototype bench for projects inspired by possible futures: score, phase and bench plan for each idea, private and offline.",k_projects:"Projects",k_hours:"Total hours",k_avg:"Average score",k_ready:"Ready to prototype",bench:"Prototype bench",col_idea:"Idea",col_prototype:"Prototype",col_test:"Test",plan:"Bench plan",plan_hint:"Click a project card to see its bench plan.",materials:"Materials on the bench",try:"Bring your projects",tryhint:"Paste JSON like the example ({\\"projects\\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: this atelier helps prioritize prototypes inspired by scenarios; scenarios are not forecasts, and the score is a local heuristic that does not guarantee feasibility or success.",score_label:"score",hours_label:"h",impact_label:"impact",feasibility_label:"feasibility",band_high:"high priority",band_medium:"medium priority",band_low:"low priority",empty_col:"Nothing here yet.",ok:"Bench updated.",err:"Invalid JSON or projects.",step_sketch:"Sketch the scenario in one page",step_materials:"Gather and list the materials",step_build:"Build the smallest working miniature",step_test:"Test it with real people and note reactions",step_record:"Record what you learned on the bench card",step_refine:"Refine, shrink or shelve with a clear reason"},
pt:{title:"Ateliê de Futuros Possíveis",subtitle:"Mesa de protótipos em coral amanhecer para projetos inspirados em futuros possíveis: score, fase e plano de bancada de cada ideia, privado e offline.",k_projects:"Projetos",k_hours:"Horas totais",k_avg:"Score médio",k_ready:"Prontos p/ prototipar",bench:"Mesa de protótipos",col_idea:"Ideia",col_prototype:"Protótipo",col_test:"Teste",plan:"Plano de bancada",plan_hint:"Clique num cartão de projeto para ver o plano de bancada.",materials:"Materiais na bancada",try:"Traga seus projetos",tryhint:"Cole JSON como o exemplo ({\\"projects\\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: este ateliê ajuda a priorizar protótipos inspirados em cenários; cenários não são previsões, e o score é uma heurística local que não garante viabilidade nem sucesso.",score_label:"score",hours_label:"h",impact_label:"impacto",feasibility_label:"viabilidade",band_high:"prioridade alta",band_medium:"prioridade média",band_low:"prioridade baixa",empty_col:"Nada aqui ainda.",ok:"Mesa atualizada.",err:"JSON ou projetos inválidos.",step_sketch:"Desenhe o cenário em uma página",step_materials:"Reúna e liste os materiais",step_build:"Construa a menor miniatura que funciona",step_test:"Teste com pessoas reais e anote as reações",step_record:"Registre o aprendizado no cartão da bancada",step_refine:"Refine, encolha ou arquive com motivo claro"},
es:{title:"Atelier de Futuros Posibles",subtitle:"Mesa de prototipos en coral amanecer para proyectos inspirados en futuros posibles: puntuación, fase y plan de banco de cada idea, privado y sin conexión.",k_projects:"Proyectos",k_hours:"Horas totales",k_avg:"Puntuación media",k_ready:"Listos p/ prototipar",bench:"Mesa de prototipos",col_idea:"Idea",col_prototype:"Prototipo",col_test:"Prueba",plan:"Plan de banco",plan_hint:"Haz clic en una ficha de proyecto para ver su plan de banco.",materials:"Materiales en el banco",try:"Trae tus proyectos",tryhint:"Pega JSON como el ejemplo ({\\"projects\\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: este atelier ayuda a priorizar prototipos inspirados en escenarios; los escenarios no son predicciones, y la puntuación es una heurística local que no garantiza viabilidad ni éxito.",score_label:"puntos",hours_label:"h",impact_label:"impacto",feasibility_label:"viabilidad",band_high:"prioridad alta",band_medium:"prioridad media",band_low:"prioridad baja",empty_col:"Nada aquí todavía.",ok:"Mesa actualizada.",err:"JSON o proyectos no válidos.",step_sketch:"Dibuja el escenario en una página",step_materials:"Reúne y lista los materiales",step_build:"Construye la miniatura funcional más pequeña",step_test:"Pruébala con personas reales y anota reacciones",step_record:"Registra lo aprendido en la ficha del banco",step_refine:"Refina, reduce o archiva con un motivo claro"}};
let lang=localStorage.getItem("ara1394-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function card(p,i){const t=I18N[lang];
 return '<article class="proj'+(i===sel?" sel":"")+'" data-i="'+i+'"><strong>'+esc(p.name)+'</strong>'
 +'<small>'+esc(p.scenario)+' · '+esc(p.type)+'</small>'
 +'<div class="score"><b>'+p.score.toFixed(1)+'</b><div class="bar"><i style="width:'+p.score+'%"></i></div></div>'
 +'<small>'+t.impact_label+' '+p.impact+'/10 · '+t.feasibility_label+' '+p.feasibility+'/10 · '+p.effort_hours+t.hours_label+'</small>'
 +'<span class="tag">'+t["band_"+p.band]+'</span></article>';}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-hours").textContent=d.total_hours;
 document.getElementById("k-avg").textContent=d.average_score.toFixed(1);
 document.getElementById("k-ready").textContent=d.ready_to_prototype;
 ["idea","prototype","test"].forEach(ph=>{
   const items=d.projects.map((p,i)=>[p,i]).filter(x=>x[0].phase===ph);
   document.getElementById("col-"+ph).innerHTML=items.length?items.map(x=>card(x[0],x[1])).join(""):'<p class="note">'+t.empty_col+'</p>';});
 const p=d.projects[sel];
 document.getElementById("planbox").innerHTML='<strong>'+esc(p.name)+'</strong><ol>'
   +p.plan.map(s=>'<li>'+t["step_"+s]+'</li>').join("")+'</ol>';
 document.getElementById("materials").innerHTML=d.materials.map(m=>'<span class="chip">'+esc(m.material)+' ×'+m.count+'</span>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1394-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/atelier",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({projects:[{name:"Shade Sail for Bus Stops",scenario:"hotter summers in the city",type:"space",materials:["recycled fabric","bamboo","rope"],effort_hours:12,impact:9,feasibility:8}]},null,2);
apply();
</script></body></html>
"""
