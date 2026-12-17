import argparse, json, sys
from .core import analyze, chart_svg, demo_projects
from .server import serve

TEXT = {
    "en": {"title": "ARA 1394 — Possible Futures Atelier (demo, 2026-12-17)",
           "idea": "idea", "prototype": "prototype", "test": "test",
           "high": "high", "medium": "medium", "low": "low",
           "summary": "{count} projects · {hours} h total · average score {avg} · {ready} ready to prototype",
           "materials": "materials",
           "limits": "Honest limits: scenarios are not forecasts; the score is a local heuristic that does not guarantee feasibility or success."},
    "pt": {"title": "ARA 1394 — Ateliê de Futuros Possíveis (demo, 2026-12-17)",
           "idea": "ideia", "prototype": "protótipo", "test": "teste",
           "high": "alta", "medium": "média", "low": "baixa",
           "summary": "{count} projetos · {hours} h no total · score médio {avg} · {ready} prontos p/ prototipar",
           "materials": "materiais",
           "limits": "Limites honestos: cenários não são previsões; o score é uma heurística local que não garante viabilidade nem sucesso."},
    "es": {"title": "ARA 1394 — Atelier de Futuros Posibles (demo, 2026-12-17)",
           "idea": "idea", "prototype": "prototipo", "test": "prueba",
           "high": "alta", "medium": "media", "low": "baja",
           "summary": "{count} proyectos · {hours} h en total · puntuación media {avg} · {ready} listos p/ prototipar",
           "materials": "materiales",
           "limits": "Límites honestos: los escenarios no son predicciones; la puntuación es una heurística local que no garantiza viabilidad ni éxito."},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for p in summary["projects"]:
        print(f"- {p['name']:<28} score {p['score']:>5.1f}  {t[p['band']]:<6}  "
              f"{t[p['phase']]:<10} {p['effort_hours']:>5.0f} h  {p['scenario']}")
    print(t["summary"].format(count=summary["count"], hours=summary["total_hours"],
                               avg=summary["average_score"], ready=summary["ready_to_prototype"]))
    print(t["materials"] + ": " + ", ".join(f"{m['material']} x{m['count']}" for m in summary["materials"]))
    print(t["limits"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1394 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1394")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "atelier", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(demo_projects()), a.lang); return 0
        if a.cmd == "atelier":
            if not a.arg:
                print("usage: ara1394 atelier exemplo/projetos.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(analyze(data["projects"]), a.lang); return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg(demo_projects()))
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, KeyError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 2
