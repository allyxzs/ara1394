"""Core of ARA 1394 Possible Futures Atelier.

Turns projects inspired by possible futures into a prioritized prototype
bench: a local heuristic score, a band, a suggested phase
(idea/prototype/test), a bench plan in translatable step codes and an
aggregated materials list. Scenarios are inspiration, not forecasts.
"""
from collections import Counter
from xml.sax.saxutils import escape

PHASES = ("idea", "prototype", "test")


def _num(project, field):
    try:
        return float(project[field])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"project {project.get('name', '?')}: missing or invalid {field}")


def validate(projects):
    if not projects:
        raise ValueError("no projects")
    if not isinstance(projects, list):
        raise ValueError("projects must be a list")
    for p in projects:
        if not isinstance(p, dict) or not str(p.get("name", "")).strip():
            raise ValueError("project without name")
        for field in ("impact", "feasibility"):
            value = _num(p, field)
            if not 0 <= value <= 10:
                raise ValueError(f"project {p['name']}: {field} must be between 0 and 10")
        if _num(p, "effort_hours") <= 0:
            raise ValueError(f"project {p['name']}: effort_hours must be greater than 0")
        materials = p.get("materials", [])
        if not isinstance(materials, list) or not all(isinstance(m, str) for m in materials):
            raise ValueError(f"project {p['name']}: materials must be a list of strings")


def score_of(project):
    """Heuristic 0-100: impact weighs 60, feasibility 40, effort penalizes
    up to 20 points (0.25 per hour). Local ranking aid, not a guarantee."""
    impact = float(project["impact"])
    feasibility = float(project["feasibility"])
    effort = float(project["effort_hours"])
    raw = 6 * impact + 4 * feasibility - min(20.0, 0.25 * effort)
    return round(max(0.0, min(100.0, raw)), 1)


def band_of(score):
    if score >= 70:
        return "high"
    if score >= 45:
        return "medium"
    return "low"


def phase_of(project):
    feasibility = float(project["feasibility"])
    effort = float(project["effort_hours"])
    if feasibility >= 8 and effort <= 16:
        return "test"
    if feasibility >= 6 and effort <= 40:
        return "prototype"
    return "idea"


def bench_plan(project):
    """Bench steps as translatable codes, shaped by the suggested phase."""
    phase = phase_of(project)
    steps = ["sketch", "materials"]
    if phase in ("prototype", "test"):
        steps.append("build")
    if phase == "test":
        steps.append("test")
    steps += ["record", "refine"]
    return steps


def analyze(projects):
    validate(projects)
    enriched = []
    for p in projects:
        score = score_of(p)
        enriched.append({
            "name": str(p["name"]).strip(),
            "scenario": str(p.get("scenario", "")).strip(),
            "type": str(p.get("type", "prototype")).strip() or "prototype",
            "materials": [m.strip() for m in p.get("materials", []) if m.strip()],
            "effort_hours": float(p["effort_hours"]),
            "impact": float(p["impact"]),
            "feasibility": float(p["feasibility"]),
            "score": score,
            "band": band_of(score),
            "phase": phase_of(p),
            "plan": bench_plan(p),
        })
    enriched.sort(key=lambda p: (-p["score"], p["name"]))
    materials = Counter(m for p in enriched for m in p["materials"])
    materials_agg = [{"material": m, "count": c}
                     for m, c in sorted(materials.items(), key=lambda kv: (-kv[1], kv[0]))]
    by_phase = {phase: sum(1 for p in enriched if p["phase"] == phase) for phase in PHASES}
    return {
        "agent": "ara1394", "date": "2026-12-17",
        "count": len(enriched),
        "total_hours": round(sum(p["effort_hours"] for p in enriched), 1),
        "average_score": round(sum(p["score"] for p in enriched) / len(enriched), 1),
        "ready_to_prototype": sum(1 for p in enriched if p["phase"] in ("prototype", "test")),
        "by_phase": by_phase,
        "materials": materials_agg,
        "projects": enriched,
    }


def demo_projects():
    return [
        {"name": "Shade Sail for Bus Stops", "scenario": "hotter summers in the city",
         "type": "space", "materials": ["recycled fabric", "bamboo", "rope"],
         "effort_hours": 12, "impact": 9, "feasibility": 8},
        {"name": "Rainwater Reading Bench", "scenario": "water scarcity with sudden storms",
         "type": "object", "materials": ["reclaimed wood", "tank", "filter mesh"],
         "effort_hours": 24, "impact": 8, "feasibility": 7},
        {"name": "Night Sky Postcards", "scenario": "cities rediscovering dark skies",
         "type": "ritual", "materials": ["card stock", "glow ink", "rope"],
         "effort_hours": 6, "impact": 6, "feasibility": 9},
        {"name": "Grandparent Story Booth", "scenario": "aging neighborhoods, living memory",
         "type": "service", "materials": ["reclaimed wood", "recorder", "fabric"],
         "effort_hours": 36, "impact": 9, "feasibility": 6},
        {"name": "Micro Forest Kit", "scenario": "streets that cool themselves",
         "type": "kit", "materials": ["seedlings", "soil", "bamboo"],
         "effort_hours": 80, "impact": 10, "feasibility": 4},
        {"name": "Solar Kite Signal", "scenario": "off-grid festivals and blackouts",
         "type": "device", "materials": ["solar film", "kite frame", "LEDs"],
         "effort_hours": 60, "impact": 7, "feasibility": 3},
    ]


def chart_svg(projects):
    summary = analyze(projects)
    rows = summary["projects"]
    height = 120 + 56 * len(rows)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {height}" role="img" aria-label="Prototype score by project">',
           f'<rect width="880" height="{height}" fill="#1a0d12"/>',
           '<text x="40" y="48" font-family="monospace" font-size="24" font-weight="700" fill="#fff1e8">ARA 1394 — Prototype score by project</text>',
           '<text x="40" y="76" font-family="monospace" font-size="14" fill="#ffb59d">heuristic 0-100 · impact 60 · feasibility 40 · effort penalty up to 20</text>']
    colors = {"high": "#ff6b4a", "medium": "#ffb347", "low": "#c08497"}
    for i, p in enumerate(rows):
        y = 104 + 56 * i
        width = p["score"] / 100 * 480
        name = p["name"][:30]
        out.append(f'<text x="40" y="{y + 22}" font-family="monospace" font-size="15" fill="#ffe4d6">{escape(name)}</text>')
        out.append(f'<rect x="330" y="{y}" width="480" height="26" rx="13" fill="#ffffff" opacity="0.10"/>')
        out.append(f'<rect x="330" y="{y}" width="{width:.1f}" height="26" rx="13" fill="{colors[p["band"]]}"/>')
        out.append(f'<text x="822" y="{y + 20}" font-family="monospace" font-size="15" font-weight="700" fill="#fff1e8">{p["score"]:.1f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
